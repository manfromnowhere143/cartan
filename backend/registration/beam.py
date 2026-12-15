"""One-axis optical projection of a prismatic cantilever. All inputs are SI."""

from dataclasses import dataclass, replace
from fractions import Fraction as Q
from typing import Callable


def exact_quantity(value: Q, *, positive: bool = False) -> None:
    """Reject implicit rounding, booleans and negative half-widths."""
    if type(value) not in (int, Q):
        raise TypeError("Use an integer or Fraction in SI units")
    if value < 0 or (positive and not value):
        raise ValueError(
            "Expected a positive quantity" if positive else "Negative bound"
        )


@dataclass(frozen=True)
class Projection:
    """Ground intercept change per end force and per independent end couple."""

    force_m_per_N: Q
    moment_m_per_Nm: Q

    def __post_init__(self) -> None:
        for value in (self.force_m_per_N, self.moment_m_per_Nm):
            exact_quantity(value, positive=True)

    def radius(
        self, force_N: Q | None, moment_Nm: Q | None, other_m: Q | None
    ) -> Q | None:
        """Half-width for a rectangular residual set. Missing terms stay unknown."""
        for value in (force_N, moment_Nm, other_m):
            if value is not None:
                exact_quantity(value)
        if force_N is None or moment_Nm is None or other_m is None:
            return None
        return self.force_m_per_N * force_N + self.moment_m_per_Nm * moment_Nm + other_m

    def coupled_radius(self, force_N: Q, signed_arm_m: Q) -> Q:
        """Member-only radius if M = a F is known, including the sign of a."""
        exact_quantity(force_N)
        if type(signed_arm_m) not in (int, Q):
            raise TypeError("A signed arm must be an integer or Fraction")
        return abs(self.force_m_per_N + signed_arm_m * self.moment_m_per_Nm) * force_N

    def crossing_m(self, other: "Projection") -> Q | None:
        """Isolated nonnegative crossing in moment bound / force bound."""
        difference = self.moment_m_per_Nm - other.moment_m_per_Nm
        if not difference:
            return None
        ratio = Q(other.force_m_per_N - self.force_m_per_N, difference)
        return ratio if ratio >= 0 else None


@dataclass(frozen=True)
class Member:
    span_m: Q
    width_m: Q
    wall_m: Q
    modulus_Pa: Q
    density_kg_m3: Q

    def __post_init__(self) -> None:
        for value in (
            self.span_m,
            self.width_m,
            self.wall_m,
            self.modulus_Pa,
            self.density_kg_m3,
        ):
            exact_quantity(value, positive=True)
        if 2 * self.wall_m > self.width_m:
            raise ValueError("Wall exceeds the solid section")

    @property
    def inner_m(self) -> Q:
        return self.width_m - 2 * self.wall_m

    @property
    def mass_kg(self) -> Q:
        return self.density_kg_m3 * self.span_m * (self.width_m**2 - self.inner_m**2)

    @property
    def rigidity_Nm2(self) -> Q:
        return self.modulus_Pa * Q(self.width_m**4 - self.inner_m**4, 12)

    def translation_m(self, force_N: Q) -> Q:
        exact_quantity(force_N)
        return force_N * self.span_m**3 / (3 * self.rigidity_Nm2)

    def project(self, distance_m: Q) -> Projection:
        exact_quantity(distance_m, positive=True)
        length, ei = self.span_m, self.rigidity_Nm2
        return Projection(
            length**2 * (2 * length + 3 * distance_m) / (6 * ei),
            length * (length + 2 * distance_m) / (2 * ei),
        )

    def width_bracket(
        self, upper_m: Q, meets: Callable[["Member"], bool]
    ) -> tuple[Q, Q]:
        """Enclose the least feasible width for a monotone increasing predicate."""
        exact_quantity(upper_m, positive=True)
        low, high = self.width_m, upper_m
        if high < low or not meets(replace(self, width_m=high)):
            raise ValueError("No feasible width in the declared interval")
        if meets(self):
            return low, low
        # The number of divisions is fixed. Only the feasible side is used for design.
        for _ in range(40):
            middle = Q(low + high, 2)
            if meets(replace(self, width_m=middle)):
                high = middle
            else:
                low = middle
        return low, high


@dataclass(frozen=True)
class Shunt:
    """Ideal continuous conducting stack, excluding clamps and voids."""

    conductivity_W_mK: Q
    density_kg_m3: Q
    length_m: Q
    width_m: Q
    max_stack_m: Q

    def __post_init__(self) -> None:
        for value in (
            self.conductivity_W_mK,
            self.density_kg_m3,
            self.length_m,
            self.width_m,
            self.max_stack_m,
        ):
            exact_quantity(value, positive=True)

    def mass_kg(self, heat_W: Q, rise_K: Q, nonbulk_K_W: Q) -> Q:
        exact_quantity(heat_W, positive=True)
        exact_quantity(rise_K, positive=True)
        exact_quantity(nonbulk_K_W)
        headroom = rise_K - heat_W * nonbulk_K_W
        if headroom <= 0:
            raise ValueError("No thermal headroom for a finite conductor")
        area = Q(heat_W * self.length_m, self.conductivity_W_mK * headroom)
        if area > self.width_m * self.max_stack_m:
            raise ValueError("Stack exceeds the allocated envelope")
        return self.density_kg_m3 * self.length_m * area
