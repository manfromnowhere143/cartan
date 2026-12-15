"""Pointwise recovery for exact scalar reports, with a conditional gross-error budget."""

from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm

from backend.exposures.sample import require
from .bounds import dot, inverse_integer, row


@dataclass(frozen=True)
class Result:
    state: str
    low: Q | None = None
    high: Q | None = None

    @property
    def estimate(self):
        return None if self.low is None else (self.low + self.high) / 2

    @property
    def radius(self):
        return None if self.low is None else (self.high - self.low) / 2


def recover(points, reports, target, *, degree, epsilon, unreliable):
    """Compute the outer interval of feasible target values, without imputing a report.

    A disconnected feasible set may omit the midpoint. The midpoint minimizes
    worst absolute error over the set. A missing precision bound differs from zero.
    """
    require(
        len(points) == len(reports) == 9 and len(set(points)) == 9,
        "nine distinct sites required",
    )
    require(type(degree) is int and degree in (1, 2), "invalid polynomial family")
    require(type(unreliable) is int and unreliable in (0, 1), "invalid fault count")
    require(
        all(
            len(p) == 2 and all(type(v) in (Q, int) and 0 <= v <= 1 for v in p)
            for p in (*points, target)
        ),
        "invalid coordinates",
    )
    present = tuple(i for i, r in enumerate(reports) if r is not None)
    require(len(present) >= 8, "at most one known absence")
    require(all(type(reports[i]) in (Q, int) for i in present), "inexact observation")
    if epsilon is None:
        return Result("precision unknown")
    require(type(epsilon) in (Q, int) and epsilon >= 0, "invalid ordinary error")
    d = {1: 3, 2: 6}[degree]
    nx, ny = (lcm(*(p[i].denominator for p in points)) for i in (0, 1))
    a = [row(int(x * nx), int(y * ny), d) for x, y in points]
    site = row(Q(target[0]) * nx, Q(target[1]) * ny, d)
    units = lcm(epsilon.denominator, *(reports[i].denominator for i in present))
    error = int(epsilon * units)
    readings = {i: int(reports[i] * units) for i in present}
    bases = []
    low = high = None
    for indices in combinations(present, d):
        result = inverse_integer([a[i] for i in indices])
        if result is None:
            continue
        inv, den = result
        bases.append(frozenset(indices))
        rest = [i for i in present if i not in indices]
        # A vertex on d independent active slabs belongs to at least one
        # possible survivor set iff at most the allowed number of slabs fail.
        for signs in product((-error, error) if error else (0,), repeat=d):
            rhs = [readings[i] + s for i, s in zip(indices, signs, strict=True)]
            coef = [dot(line, rhs) for line in inv]
            failed = sum(
                abs(dot(a[i], coef) - den * readings[i]) > error * den for i in rest
            )
            if failed <= unreliable:
                value = dot(site, coef) / (den * units)
                low = value if low is None else min(low, value)
                high = value if high is None else max(high, value)
    for remaining in combinations(present, len(present) - unreliable):
        if not any(b.issubset(remaining) for b in bases):
            return Result("geometry unqualified")
    if low is None:
        return Result("inconsistent")
    return Result("bounded", low, high)
