"""One-dimensional correction of a product using two qualified reference features."""

from dataclasses import dataclass
from fractions import Fraction as Q

from .beam import exact_quantity


class InconsistentMeasurement(ValueError):
    """The target bound and the measurements admit no common displacement."""


def _signed(value: Q) -> None:
    if type(value) not in (int, Q):
        raise TypeError("Signed quantities must be integers or Fractions")


@dataclass(frozen=True)
class Reference:
    position_m: Q
    reading_m: Q
    error_bound_m: Q

    def __post_init__(self) -> None:
        _signed(self.position_m)
        _signed(self.reading_m)
        exact_quantity(self.error_bound_m)
        if self.position_m == 0:
            raise ValueError("Keep the scored feature out of the fit")


@dataclass(frozen=True)
class Interval:
    low_m: Q
    high_m: Q

    def __post_init__(self) -> None:
        _signed(self.low_m)
        _signed(self.high_m)
        if self.low_m > self.high_m:
            raise InconsistentMeasurement("Disjoint displacement intervals")

    @property
    def correction_m(self) -> Q:
        return Q(self.low_m + self.high_m, 2)

    @property
    def radius_m(self) -> Q:
        return Q(self.high_m - self.low_m, 2)


def target_interval(
    references: tuple[Reference, ...],
    *,
    prior_m: Q | None,
    common_bias_m: Q | None,
    curvature_per_m: Q | None,
) -> Interval | None:
    """Return the feasible target shift, or None if neither path bounds it.

    References must already be matched, valid and available by the product
    deadline. The prior covers the entire target shift before this correction.
    A final error unrelated to the fit is outside the returned interval.
    """
    for value in (prior_m, common_bias_m, curvature_per_m):
        if value is not None:
            exact_quantity(value)
    if len(references) > 2 or any(not isinstance(r, Reference) for r in references):
        raise ValueError("Supply at most two qualified references")
    prior = None if prior_m is None else Interval(-prior_m, prior_m)
    if len(references) < 2:
        return prior
    a, b = references
    gap = b.position_m - a.position_m
    if not gap:
        raise ValueError("Reference positions must be distinct")
    if common_bias_m is None or curvature_per_m is None:
        return prior
    wa, wb = Q(b.position_m, gap), Q(-a.position_m, gap)
    center = wa * a.reading_m + wb * b.reading_m
    radius = (
        common_bias_m
        + abs(wa) * a.error_bound_m
        + abs(wb) * b.error_bound_m
        + Q(curvature_per_m * abs(a.position_m * b.position_m), 2)
    )
    low, high = center - radius, center + radius
    if prior is None:
        return Interval(low, high)
    return Interval(max(low, prior.low_m), min(high, prior.high_m))
