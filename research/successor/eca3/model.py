"""ECA-3: conditional thermal architecture trade; no hardware/control interface."""

from dataclasses import dataclass, replace
import json
import math

SIGMA = 5.670374419e-8


@dataclass(frozen=True)
class Environment:
    emissivity: float = 0.85
    absorbed_flux: float = 100.0  # W/m², already includes absorption
    sink: float = 3.0  # K
    ceiling: float = 320.0  # K

    def validate(self):
        if not all(math.isfinite(v) for v in vars(self).values()):
            raise ValueError("Nonfinite environment")
        if not 0 < self.emissivity <= 1 or self.absorbed_flux < 0:
            raise ValueError("Invalid radiation parameters")
        if not 0 <= self.sink < self.ceiling:
            raise ValueError("Invalid absolute temperature bounds")


def flux(temp, env):
    return env.emissivity * SIGMA * (temp**4 - env.sink**4) - env.absorbed_flux


def inverse_flux(net_flux, env):
    radicand = (net_flux + env.absorbed_flux) / (env.emissivity * SIGMA) + env.sink**4
    if radicand < 0:
        raise ValueError("No nonnegative absolute-temperature solution")
    return radicand**0.25


def root(fun, low, high):
    """Increasing scalar equation, fixed 90-step bisection; no physical margin."""
    fl, fh = fun(low), fun(high)
    if fl > 1e-10 or fh < -1e-10:
        raise ValueError("Root is not bracketed")
    if abs(fl) < 1e-12:
        return low
    if abs(fh) < 1e-12:
        return high
    for _ in range(90):
        mid = (low + high) / 2
        if fun(mid) < 0:
            low = mid
        else:
            high = mid
    return (low + high) / 2


def capacity(total_area, conductance, cold_heat, env):
    env.validate()
    if total_area <= 0 or conductance < 0 or cold_heat < 0:
        raise ValueError("Invalid design")
    area = total_area / 2
    tc = root(lambda t: area * flux(t, env) + conductance * (t - env.ceiling) - cold_heat,
              env.sink, env.ceiling)
    return area * flux(env.ceiling, env) + conductance * (env.ceiling - tc)


def minimum_area(hot_heat, cold_heat, conductance, env):
    env.validate()
    if hot_heat < cold_heat or cold_heat <= 0 or conductance < 0:
        raise ValueError("Require hot >= cold > 0 and nonnegative conductance")
    rejection = flux(env.ceiling, env)
    if rejection <= 0:
        raise ValueError("No positive steady rejection under this ceiling")
    pooled, independent = (hot_heat + cold_heat) / rejection, 2 * hot_heat / rejection
    if math.isinf(conductance):
        return pooled
    if conductance == 0:
        return independent
    return root(lambda a: capacity(a, conductance, cold_heat, env) - hot_heat,
                pooled, independent)


def equilibrium(heats, total_area, conductance, env):
    """Symmetric nodes, solve exchanged heat instead of the two temperatures."""
    qh, ql = sorted(heats, reverse=True)
    area = total_area / 2
    if area <= 0 or conductance < 0 or ql < 0:
        raise ValueError("Invalid equilibrium case")
    if math.isinf(conductance):
        t = inverse_flux((qh + ql) / total_area, env)
        return (t, t)
    h = root(lambda h: h - conductance * (inverse_flux((qh-h)/area, env)
                                            - inverse_flux((ql+h)/area, env)),
             0.0, (qh-ql)/2)
    values = (inverse_flux((qh-h)/area, env), inverse_flux((ql+h)/area, env))
    return values if heats[0] >= heats[1] else tuple(reversed(values))


def local_hold(capacity_jk, entry, idle_heat, off_conductance, ceiling=320.0):
    if capacity_jk <= 0 or idle_heat <= 0 or off_conductance < 0 or entry > ceiling:
        raise ValueError("Invalid hold-bound input")
    gap = ceiling - entry
    if off_conductance == 0:
        return capacity_jk * gap / idle_heat
    return capacity_jk / off_conductance * math.log1p(off_conductance * gap / idle_heat)


@dataclass(frozen=True)
class ThermalSystem:
    areas: tuple
    heats: tuple
    capacities: tuple
    coupling: float = 0.0
    env: Environment = Environment()

    def rhs(self, state):
        rates = [q - a * flux(t, self.env) for q, a, t in zip(self.heats, self.areas, state)]
        if len(state) == 2:
            transfer = self.coupling * (state[1] - state[0])
            rates[0] += transfer
            rates[1] -= transfer
        return tuple(r/c for r, c in zip(rates, self.capacities))


def rk4(system, state, dt):
    def advance(k, scale):
        return tuple(t + scale * v for t, v in zip(state, k))
    k1 = system.rhs(state)
    k2 = system.rhs(advance(k1, dt/2))
    k3 = system.rhs(advance(k2, dt/2))
    k4 = system.rhs(advance(k3, dt))
    return tuple(t+dt*(a+2*b+2*c+d)/6 for t, a, b, c, d in zip(state, k1, k2, k3, k4))


def integrate(system, state, duration, dt=2.0):
    if dt <= 0 or duration < 0:
        raise ValueError("Invalid integration interval")
    state = tuple(state)
    peak = max(state)
    elapsed = 0.0
    while elapsed < duration:
        step = min(dt, duration-elapsed)
        state = rk4(system, state, step)
        elapsed += step
        peak = max(peak, *state)
    return state, peak


def cool_to_ready(system, state, dt=2.0, ready=300.0, limit=7200.0):
    peak = max(state)
    elapsed = 0.0
    while state[0] > ready and elapsed < limit:
        step = min(dt, limit-elapsed)
        nxt = rk4(system, state, step)
        if nxt[0] <= ready:
            lo, hi = 0.0, step
            for _ in range(40):
                mid = (lo+hi)/2
                if rk4(system, state, mid)[0] > ready:
                    lo = mid
                else:
                    hi = mid
            state = rk4(system, state, hi)
            elapsed += hi
            return elapsed, state, max(peak, *state)
        state = nxt
        elapsed += step
        peak = max(peak, *state)
    return (elapsed if state[0] <= ready else None), state, peak


def renewal(kind, total_area, bypass_area=0.0, off_conductance=0.02, dt=2.0):
    if kind == "shared":
        withdrawn = ThermalSystem((bypass_area,), (90.0,), (4000.0,))
        restored = replace(withdrawn, areas=(total_area,))
        initial = (300.0,)
    elif kind == "domains":
        withdrawn = ThermalSystem((0.0,total_area/2), (10.0,80.0),
                                  (2000.0,2000.0), off_conductance)
        restored = replace(withdrawn, areas=(total_area/2,total_area/2))
        initial = (300.0,300.0)
    else:
        raise ValueError("Unknown renewal topology")
    endpoint, p0 = integrate(withdrawn, initial, 1000.0, dt)
    commissioning, final, p1 = cool_to_ready(restored, endpoint, dt)
    abort_endpoint, p2 = integrate(withdrawn, endpoint, 200.0, dt)
    recovery, recovered, p3 = cool_to_ready(restored, abort_endpoint, dt)
    peak = max(p0, p1, p2, p3)
    return {
        "kind":kind, "area_m2":total_area, "bypass_area_m2":bypass_area,
        "off_conductance_W_K":off_conductance if kind == "domains" else None,
        "withdrawal_end_K":endpoint, "commissioned_K":final, "recovered_K":recovered,
        "completion_from_withdrawal_s":None if commissioning is None else 1000+commissioning,
        "recovery_from_withdrawal_s":None if recovery is None else 1200+recovery,
        "peak_including_abort_K":peak,
        "thermal_only_assessment": "violated" if peak > 320.02 else
            ("unresolved" if peak >= 319.98 or commissioning is None or recovery is None
             else "within_constructed_model_limits"),
        "physical_readiness":"unestablished",
    }


def nondominated(rows):
    # Partial objectives: emitting area and required on-conductance, both minimized.
    return [r for r in rows if not any(
        q["area_m2"] <= r["area_m2"] and q["on_W_K"] <= r["on_W_K"]
        and (q["area_m2"] < r["area_m2"] or q["on_W_K"] < r["on_W_K"])
        for q in rows)]


def study():
    env = Environment()
    rows=[]
    for k in (0.0,1.0,2.0,5.0,10.0):
        a=minimum_area(160.0,80.0,k,env)
        rows.append({"on_W_K":k,"area_m2":a,
                     "area_saved_vs_independent_m2":minimum_area(160,80,0,env)-a,
                     "equilibrium_K":equilibrium((160,80),a,k,env)})
    sensitivities=[]
    for eps in (0.75,0.85,0.95):
        for b in (60.0,100.0,140.0):
            e=replace(env,emissivity=eps,absorbed_flux=b)
            sensitivities.append({"emissivity":eps,"absorbed_W_m2":b,
                "pooled_first_area_m2":minimum_area(160,80,math.inf,e),
                "independent_first_area_m2":minimum_area(160,80,0,e),
                "coupled_5_first_area_m2":minimum_area(160,80,5,e),
                "second_upgrade_area_floor_m2":320/flux(320,e)})
    sequences=[]
    for a in (0.6,0.8):
        for k in (0.0,5.0,math.inf):
            states=[]
            for loads in ((80,80),(160,80),(80,160),(160,160)):
                temps=equilibrium(loads,a,k,env)
                states.append({"loads_W":loads,"equilibrium_K":temps,
                               "thermal_endpoint_within_ceiling":max(temps)<=320+1e-9})
            sequences.append({"area_m2":a,"coupling": "ideal_pool" if math.isinf(k) else k,
                              "endpoints_only":states})
    holds=[{"off_W_K":k,"nominal_bound_s":local_hold(2000,300,10,k),
            "uncertain_bound_s":local_hold(1600,305,12,k)} for k in (0.0,0.02,0.2,2.0)]
    return {
        "study":"ECA-3", "evidence":"constructed thermal model and conditional analysis",
        "rejection_at_ceiling_W_m2":flux(320,env),
        "partial_area_conductance_frontier":nondominated(rows),
        "pooled_first_area_lower_bound_m2":minimum_area(160,80,math.inf,env),
        "all_architectures_second_upgrade_area_floor_m2":320/flux(320,env),
        "sensitivity":sensitivities,"endpoint_comparisons":sequences,
        "local_renewal_hold_bounds":holds,
        "shared_unbridged_exact_hold_s":4000*20/90,
        "renewal_cases":[renewal("shared",a,b) for a in (0.6,0.8) for b in (0.0,0.15,0.3)]
                         +[renewal("domains",a) for a in (0.6,0.8)],
        "fractionated_thermal_area_floor":[{"link_heat_per_unit_W":q,
            "area_m2":2*(160+q)/flux(320,env)} for q in (0,5,20)],
        "mass_economic_ranking":"unresolved: overheads, prices, geometry and mission value unmeasured",
        "model_validation":"no physical data; none claimed",
    }


if __name__ == "__main__":
    print(json.dumps(study(),indent=2,sort_keys=True,allow_nan=False))
