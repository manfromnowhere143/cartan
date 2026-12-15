"""Equal-bulk envelope for two width-limited families of square sections."""

from dataclasses import dataclass
from fractions import Fraction as Q
from math import sqrt

from .beam import Member, exact_quantity


@dataclass(frozen=True)
class Family:
    """The widest admissible member, parameterized by metal area."""

    max_member: Member

    def inertia(self, area: Q) -> Q:
        exact_quantity(area, positive=True)
        square = self.max_member.width_m**2
        if not 0 < area < square:
            raise ValueError("The equal-mass interval requires a hollow section")
        return Q(area * (2 * square - area), 12)

    def log_slope(self, area: Q) -> Q:
        self.inertia(area)
        return Q(1, area) - Q(1, 2 * self.max_member.width_m**2 - area)

    def wall_mm(self, area: Q) -> float:
        b = self.max_member.width_m
        self.inertia(area)
        return round(500 * float(area) / (float(b) + sqrt(b**2 - area)), 12)

    def scale(self, area: Q) -> Q:
        beam = self.max_member
        return beam.rigidity_Nm2 / (beam.modulus_Pa * self.inertia(area))


def equal_bulk(
    shared: Member,
    local: Member,
    bays: int,
    shunt_kg: Q,
    load_N: Q,
    tip_limit_m: Q,
    distance_m: Q,
) -> dict:
    """Certify the interval, with the reference shared section defining its top."""
    if (shared.modulus_Pa, shared.density_kg_m3) != (
        local.modulus_Pa,
        local.density_kg_m3,
    ):
        raise ValueError("The section comparison requires the same material")
    for value in (shunt_kg, load_N, tip_limit_m, distance_m):
        exact_quantity(value, positive=True)
    if type(bays) is not int or bays < 1:
        raise ValueError(
            "Positive mass, bay count, load and displacement limit required"
        )
    if local.span_m >= shared.span_m:
        raise ValueError("Expected the local member to be shorter")
    s, d = Family(shared), Family(local)
    alpha = Q(shared.span_m, bays * local.span_m)
    beta = Q((bays - 1) * shunt_kg, bays * shared.density_kg_m3 * local.span_m)
    maximum = shared.width_m**2 - shared.inner_m**2
    minimum_I = Q(load_N * shared.span_m**3, 3 * shared.modulus_Pa * tip_limit_m)
    if s.inertia(maximum) < minimum_I:
        raise ValueError("Shared member already fails handling at top of interval")
    low, high = Q(0), maximum
    for _ in range(44):
        mid = (low + high) / 2
        if s.inertia(mid) >= minimum_I:
            high = mid
        else:
            low = mid
    # low is just outside the handling interval, making this a conservative bound.
    lower_derivative = alpha * d.log_slope(alpha * maximum - beta) - s.log_slope(low)
    if lower_derivative <= 0:
        raise ValueError("Cannot establish monotonicity over the mass interval")

    def boundary(area: Q) -> dict:
        per_bay = alpha * area - beta
        s_factor, d_factor = s.scale(area), d.scale(per_bay)
        if local.translation_m(load_N) * d_factor > tip_limit_m:
            raise ValueError("Equal-mass local comparator fails handling")
        sp, dp = shared.project(distance_m), local.project(distance_m)
        force_gain = sp.force_m_per_N * s_factor - dp.force_m_per_N * d_factor
        couple_cost = dp.moment_m_per_Nm * d_factor - sp.moment_m_per_Nm * s_factor
        if min(force_gain, couple_cost) <= 0:
            raise ValueError("The assumed positive crossover does not exist")
        return {
            "bulk_kg": area * shared.span_m * shared.density_kg_m3 + shunt_kg,
            "shared_area_mm2": area * 10**6,
            "local_area_mm2": per_bay * 10**6,
            "shared_wall_mm": s.wall_mm(area),
            "local_wall_mm": d.wall_mm(per_bay),
            "local_handling_mm": local.translation_m(load_N) * d_factor * 1000,
            "crossing_mm": 1000 * force_gain / couple_cost,
        }

    outside, first, last = boundary(low), boundary(high), boundary(maximum)
    return {
        "log_ratio_derivative_lower_bound_per_m2": lower_derivative,
        "lower_crossing_bracket_mm": [outside["crossing_mm"], first["crossing_mm"]],
        "lightest_shared_feasible_side": first,
        "original_shared_mass": last,
    }
