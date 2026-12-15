"""Enclose the absolute maximum of a bivariate polynomial on [0,1]²."""

from dataclasses import dataclass
from fractions import Fraction as Q
from heapq import heappush, heappop
from math import comb, lcm

from .fields import Point, Poly, evaluate

DEGREE = 5
INDICES = range(DEGREE + 1)
TOLERANCE = Q(1, 10_000_000)
MAX_SPLITS = 4096

# Each patch uses a common positive denominator. Subdivision needs only
# integer additions and bit shifts, with no floating-point enclosure error.
Patch = tuple[tuple[int, ...], ...]


@dataclass(frozen=True)
class Enclosure:
    lower: Q
    upper: Q
    witness: Point
    splits: int

    @property
    def resolved(self) -> bool:
        return self.upper - self.lower <= TOLERANCE


def bernstein(p: Poly) -> tuple[Patch, int]:
    if any(
        i not in INDICES or j not in INDICES or type(a) not in (int, Q)
        for (i, j), a in p.items()
    ):
        raise ValueError("Expected exact polynomial of tensor degree at most (5,5)")
    scaled = {
        (i, j): Q(a, comb(DEGREE, i) * comb(DEGREE, j)) for (i, j), a in p.items()
    }
    denominator = lcm(*(a.denominator for a in scaled.values()))
    terms = [(i, j, int(a * denominator)) for (i, j), a in scaled.items()]
    patch = tuple(
        tuple(
            sum(
                c * comb(k, i) * comb(col, j)
                for i, j, c in terms
                if i <= k and j <= col
            )
            for col in INDICES
        )
        for k in INDICES
    )
    return patch, denominator


def split_rows(patch: Patch) -> tuple[Patch, Patch]:
    """Bisect each row and transpose. Each new denominator is 2^5 times larger."""
    left, right = [], []
    for row in patch:
        start, end = [], []
        for shift in reversed(INDICES):
            start.append(row[0] << shift)
            end.append(row[-1] << shift)
            row = tuple(a + b for a, b in zip(row, row[1:]))
        left.append(start)
        right.append(end[::-1])
    return tuple(zip(*left)), tuple(zip(*right))


def enclose(p: Poly, max_splits: int = MAX_SPLITS) -> Enclosure:
    if type(max_splits) is not int or not 0 <= max_splits <= MAX_SPLITS:
        raise ValueError("Subdivision budget out of range")
    patch, den = bernstein(p)
    pending = []
    lower = Q(0)
    witness = (Q(0), Q(0))
    splits = 0

    def visit(net, denominator, x, y, side):
        nonlocal lower, witness
        for i in (0, 1):
            for j in (0, 1):
                value = Q(abs(net[-i][-j]), denominator)
                if value > lower:
                    lower, witness = value, (x + i * side, y + j * side)
        upper = Q(max(abs(v) for column in net for v in column), denominator)
        if upper > lower:
            heappush(pending, (-upper, x, y, side, denominator, net))

    visit(patch, den, Q(0), Q(0), Q(1))
    while pending and -pending[0][0] > lower + TOLERANCE and splits < max_splits:
        _, x, y, side, den, patch = heappop(pending)
        half = side / 2
        for j, y_half in enumerate(split_rows(patch)):
            for i, child in enumerate(split_rows(y_half)):
                visit(child, den << (2 * DEGREE), x + i * half, y + j * half, half)
        splits += 1
    upper = max(lower, -pending[0][0]) if pending else lower
    if abs(evaluate(p, witness)) != lower:
        raise ArithmeticError("Corner and power-basis evaluations disagree")
    return Enclosure(lower, upper, witness, splits)
