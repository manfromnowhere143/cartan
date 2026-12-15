"""Identifiability and sensitivity of low-order fits, independent of the fields."""

from fractions import Fraction as Q
from itertools import product, combinations

from .fields import Poly, Point, basis, evaluate

GRID = tuple(product((Q(1, 8), Q(1, 2), Q(7, 8)), repeat=2))
LAYOUTS = {
    "full": GRID,
    "corner_lost": GRID[:-1],
    "row_lost": tuple(p for p in GRID if p[1] != Q(7, 8)),
}


def weights(points: tuple[Point, ...], degree: int) -> tuple[Poly, ...] | None:
    """Return the response polynomial for a unit reading at each reference.

    Gauss-Jordan reduction of [DᵀD | Dᵀ] over the rationals. A missing pivot
    means the supplied points do not identify this polynomial family.
    """
    if degree not in (0, 1, 2):
        raise ValueError("Unsupported correction family")
    terms = basis(degree)
    n = len(terms)
    if len(points) < n:
        return None
    cols = [[Q(x) ** i * Q(y) ** j for x, y in points] for i, j in terms]
    matrix = [[sum(a * b for a, b in zip(c, d)) for d in cols] + c for c in cols]
    for j in range(n):
        pivot = next((i for i in range(j, n) if matrix[i][j]), None)
        if pivot is None:
            return None
        matrix[j], matrix[pivot] = matrix[pivot], matrix[j]
        scale = matrix[j][j]
        matrix[j] = [v / scale for v in matrix[j]]
        for i, row in enumerate(matrix):
            if i != j and row[j]:
                matrix[i] = [a - row[j] * b for a, b in zip(row, matrix[j])]
    return tuple(dict(zip(terms, col, strict=True)) for col in list(zip(*matrix))[n:])


def fit(response: tuple[Poly, ...], reports: tuple[Q, ...]) -> Poly:
    if (
        not response
        or len(response) != len(reports)
        or any(type(y) not in (Q, int) for y in reports)
    ):
        raise ValueError("One exact report per reference is required")
    return {k: sum(p[k] * y for p, y in zip(response, reports)) for k in response[0]}


def geometry_counts(degree: int) -> list[int]:
    return [
        sum(weights(group, degree) is not None for group in combinations(GRID, count))
        for count in range(len(GRID) + 1)
    ]


def quadratic_max(p: Poly) -> Q:
    """Largest absolute value, including degenerate stationary sets."""
    if p.keys() - set(basis(2)):
        raise ValueError("Degree exceeds two")
    _, b, c, d, e, f = (Q(p.get(t, 0)) for t in basis(2))
    ends = Q(0), Q(1)
    candidates = set(product(ends, repeat=2))
    for t in ends:
        if d:
            candidates.add((-(b + e * t) / (2 * d), t))
        if f:
            candidates.add((t, -(c + e * t) / (2 * f)))
    det = 4 * d * f - e * e
    if det:
        candidates.add(((e * c - 2 * f * b) / det, (e * b - 2 * d * c) / det))
    return max(
        abs(evaluate(p, (x, y))) for x, y in candidates if 0 <= x <= 1 and 0 <= y <= 1
    )


def amplification(response: tuple[Poly, ...]) -> Q:
    """Exact uniform error gain for a unit box of per-reference perturbations."""
    if not 1 <= len(response) <= len(GRID):
        raise ValueError("Reference count outside the named design")
    # Simultaneous sign reversal does not change the absolute maximum.
    return max(
        quadratic_max(fit(response, (1,) + s))
        for s in product((-1, 1), repeat=len(response) - 1)
    )
