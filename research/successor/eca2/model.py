"""ECA-2: analytic reduced-model utility renewal, no hardware/control interface."""

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
from itertools import product
import json
import math


TOL = 1e-9  # Numerical comparison tolerance only; not engineering margin.


@dataclass(frozen=True)
class Bounds:
    capacity_low: float = 100.0  # J/K
    capacity_high: float = 100.0
    heat_low: float = 2.0  # W
    heat_high: float = 2.0
    initial_low: float = 9.5  # K above a fixed reference sink
    initial_high: float = 9.5
    service_ceiling: float = 10.0
    ready_ceiling: float = 8.0
    old_return: float = 1.0  # W/K, exact in this study
    new_return: float = 1.0
    available_energy: float = 120.0  # J above required retained reserve
    electrical_deficit: float = 1.0  # W, upper bound throughout pause
    free_buffer: float = 80.0  # Arbitrary data units, not bytes or measurements
    arrival_rate: float = 1.0
    exchange_seconds: float = 60.0
    abort_seconds: float = 20.0

    def validate(self):
        vals = asdict(self)
        if any(not math.isfinite(v) or v < 0 for v in vals.values()):
            raise ValueError("Bounds must be finite and nonnegative")
        if not 0 < self.capacity_low <= self.capacity_high:
            raise ValueError("Invalid capacity interval")
        if self.heat_low > self.heat_high or self.initial_low > self.initial_high:
            raise ValueError("Reversed interval")
        if min(self.old_return, self.new_return) <= 0:
            raise ValueError("Old/new utility conductance must be positive")
        if self.initial_high > self.service_ceiling:
            raise ValueError("Initial set already violates the service ceiling")


def flow(theta, heat, conductance, capacity, duration):
    if min(theta, heat, conductance, duration) < 0 or capacity <= 0:
        raise ValueError("Invalid physical reduced-model input")
    if conductance == 0:
        return theta + heat * duration / capacity
    return theta + (heat / conductance - theta) * (-math.expm1(-conductance * duration / capacity))


def upper_flow(theta, bounds, conductance_low, duration):
    # Pointwise scalar comparison bound. The bounding C can differ by mode.
    cap = bounds.capacity_low if bounds.heat_high >= conductance_low * theta else bounds.capacity_high
    return flow(theta, bounds.heat_high, conductance_low, cap, duration)


def cooldown(theta, target, heat, conductance, capacity):
    if theta <= target:
        return 0.0
    equilibrium = heat / conductance
    if equilibrium >= target:
        return math.inf
    return capacity / conductance * math.log((theta - equilibrium) / (target - equilibrium))


def preparation(bounds, conductance_low):
    """Ordinary precooling sufficient for service plus the stipulated abort."""
    b = bounds
    duration = b.exchange_seconds + b.abort_seconds
    target = b.service_ceiling
    if conductance_low == 0:
        target -= b.heat_high * duration / b.capacity_low
    elif b.heat_high / conductance_low > target:
        equilibrium = b.heat_high / conductance_low
        target = equilibrium + (target - equilibrium) * math.exp(conductance_low * duration / b.capacity_low)
    return cooldown(b.initial_high, target, b.heat_high, b.old_return, b.capacity_high)


def resource_limit(reserve, rate):
    return math.inf if rate == 0 else reserve / rate


def assess(bounds, service_conductance, abort_return_available=True):
    bounds.validate()
    if not math.isfinite(service_conductance) or service_conductance < 0:
        raise ValueError("Invalid conductance")
    if not abort_return_available:
        return {"assessment": "unresolved", "reason": "Abort return availability is not established"}
    b = bounds
    pre = preparation(b, service_conductance)
    if not math.isfinite(pre):
        return {"assessment": "unresolved", "reason": "This preparation cannot establish the service/abort envelope"}
    entry = upper_flow(b.initial_high, b, b.old_return, pre)
    end = upper_flow(entry, b, service_conductance, b.exchange_seconds)
    aborted = upper_flow(entry, b, service_conductance, b.exchange_seconds + b.abort_seconds)
    cool = cooldown(end, b.ready_ceiling, b.heat_high, b.new_return, b.capacity_high)
    if not math.isfinite(cool):
        return {"assessment": "unresolved", "reason": "Idle cooldown cannot reach the commissioning threshold"}
    complete_time = pre + b.exchange_seconds + cool
    abort_time = pre + b.exchange_seconds + b.abort_seconds
    worst_time = max(complete_time, abort_time)
    thermal_peak = max(b.initial_high, entry, end, aborted)
    limits = {"thermal": thermal_peak <= b.service_ceiling + TOL,
              "energy": worst_time * b.electrical_deficit <= b.available_energy + TOL,
              "buffer": worst_time * b.arrival_rate <= b.free_buffer + TOL}
    return {"assessment": "supported" if all(limits.values()) else "unresolved",
            "meaning": "Conditional enclosure established to numerical tolerance; otherwise not established, not proof all physical worlds fail",
            "limits": limits, "service_conductance_lower_W_per_K": service_conductance,
            "preparation_seconds": pre, "cooldown_seconds": cool,
            "completion_seconds": complete_time, "abort_seconds_total": abort_time,
            "worst_paused_seconds": worst_time, "temperature_upper_K": {
                "service_entry": entry, "exchange_end": end, "abort_end": aborted, "peak": thermal_peak},
            "energy_consumed_upper_J": worst_time * b.electrical_deficit,
            "buffer_occupancy_upper_units": worst_time * b.arrival_rate,
            "pause_limit_seconds": min(resource_limit(b.available_energy, b.electrical_deficit),
                                       resource_limit(b.free_buffer, b.arrival_rate))}


def source_consistency_check():
    # Insulated uniform-heater limit of the printed equation, not author code.
    t, dt, q, cap = Fraction(300), Fraction(1), Fraction(2), Fraction(100)
    exact = t + dt * q / cap
    printed = (Fraction(1, 2) * t + dt * q / cap) / Fraction(1, 2)
    return {"source": "arXiv:2610.07294v1, printed Eq. 15 with M_cond=I, q_rad=0",
            "energy_balance_T_next_K": str(exact), "printed_update_T_next_K": str(printed),
            "interpretation": "Printed-equation discrepancy; author implementation/results not reproduced"}


def report():
    nominal = Bounds()
    uncertain = replace(nominal, capacity_low=80, capacity_high=120, heat_low=1.5, heat_high=2.5,
                        initial_low=9.2, initial_high=9.8)
    alternatives = (("break_reconnect", 0.0), ("bridge_0.2", 0.2), ("bridge_0.4", 0.4),
                    ("bridge_0.8", 0.8), ("overlap_old_return", 1.0))
    rows = []
    for name, g in alternatives:
        lower = g if name == "overlap_old_return" else 0.8 * g
        rows.append({"architecture": name, "nominal": assess(nominal, g),
                     "uncertainty_enclosure": assess(uncertain, lower),
                     "energy_limited": assess(replace(nominal, available_energy=20), g)})
    grid = []
    for (name, g), buffer, duration in product(alternatives, (60, 80, 100, 140), (20, 40, 60, 80)):
        b = replace(nominal, free_buffer=buffer, exchange_seconds=duration)
        result = assess(b, g)
        grid.append({"architecture": name, "buffer_units": buffer, "exchange_seconds": duration,
                     "assessment": result["assessment"], "worst_pause": result.get("worst_paused_seconds")})
    return {"study": "ECA-2", "evidence_class": "analytic reduced-model research, constructed inputs",
            "nominal_inputs": asdict(nominal), "uncertain_inputs": asdict(uncertain),
            "numerical_tolerance": TOL, "alternatives": rows, "sensitivity": grid,
            "printed_source_control": source_consistency_check(),
            "assumptions": ["Fixed reference sink and lumped linear heat path",
                            "All paused phases share the declared heat, electrical deficit and data ingress",
                            "Abort return physically available within declared allowance; unverified in hardware",
                            "Old/new connected paths are exactly 1 W/K in this comparison",
                            "No post-activation mission performance modeled"],
            "limits": ["No physical calibration, orbital environment or hardware economics",
                       "No interval-certified transcendental arithmetic; numerical margins required for later use",
                       "Conservative enclosure can reject viable parameter combinations",
                       "No global optimality claim for preparation or hardware trade"]}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True, allow_nan=False))
