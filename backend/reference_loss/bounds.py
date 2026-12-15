"""Integer vertex enumeration and exact maxima on a continuous unit square."""

from fractions import Fraction as Q
from itertools import combinations, product
from math import lcm

from backend.exposures.sample import require

LOSSES = range(5)


def row(x, y, dimension):
    return (1, x, y, x * x, x * y, y * y)[:dimension]


def inverse_integer(matrix):
    """Fraction-free Gauss-Jordan elimination. Return a common denominator or None."""
    n = len(matrix)
    a = [list(line) + [int(i == j) for j in range(n)] for i, line in enumerate(matrix)]
    previous = 1
    for k in range(n):
        choice = next((i for i in range(k, n) if a[i][k]), None)
        if choice is None:
            return None
        a[k], a[choice] = a[choice], a[k]
        pivot = a[k][k]
        for i in range(n):
            if i != k:
                factor = a[i][k]
                a[i] = [
                    (pivot * v - factor * w) // previous
                    for v, w in zip(a[i], a[k], strict=True)
                ]
        previous = pivot
    numerators = tuple(tuple(line[n:]) for line in a)
    if previous < 0:
        numerators = tuple(tuple(-v for v in line) for line in numerators)
    return numerators, abs(previous)


def invisible(matrix, dimension):
    """Return a nonzero integer vector in a deficient matrix's right kernel."""
    rows = [list(map(Q, r)) for r in matrix]
    pivots = []
    for j in range(dimension):
        k = len(pivots)
        choice = next((i for i in range(k, len(rows)) if rows[i][j]), None)
        if choice is None:
            continue
        rows[k], rows[choice] = rows[choice], rows[k]
        rows[k] = [v / rows[k][j] for v in rows[k]]
        for i, r in enumerate(rows):
            if i != k and r[j]:
                rows[i] = [u - r[j] * v for u, v in zip(r, rows[k], strict=True)]
        pivots.append(j)
    require(len(pivots) < dimension, "expected a free direction")
    free = next(j for j in range(dimension) if j not in pivots)
    v = [Q(0)] * dimension
    v[free] = Q(1)
    for i, j in enumerate(pivots):
        v[j] = -rows[i][free]
    den = lcm(*(q.denominator for q in v))
    return tuple(int(q * den) for q in v)


def maximum(coefficients):
    """Return |peak| as a ratio and its location. The coefficients are integers."""
    a, b, c, d, e, f = (*coefficients, *([0] * (6 - len(coefficients))))
    best = (abs(a), 1, 0, 1, 0, 1)

    def offer(num, den, x, xd, y, yd):
        nonlocal best
        if abs(num) * best[1] > best[0] * abs(den):
            best = (abs(num), abs(den), x, xd, y, yd)

    offer(a + b + d, 1, 1, 1, 0, 1)
    offer(a + c + f, 1, 0, 1, 1, 1)
    offer(a + b + c + d + e + f, 1, 1, 1, 1, 1)
    for t in (0, 1):
        # At the stationary point of P + q u + r u², the value is P - q²/(4r).
        q = b + e * t
        if d and 0 < -q * (2 * d) < (2 * d) ** 2:
            offer(4 * d * (a + (c + f) * t) - q * q, 4 * d, -q, 2 * d, t, 1)
        q = c + e * t
        if f and 0 < -q * (2 * f) < (2 * f) ** 2:
            offer(4 * f * (a + (b + d) * t) - q * q, 4 * f, t, 1, -q, 2 * f)
    det = 4 * d * f - e * e
    x, y = e * c - 2 * f * b, e * b - 2 * d * c
    if det and 0 < x * det < det * det and 0 < y * det < det * det:
        offer(2 * a * det + b * x + c * y, 2 * det, x, det, y, det)
    return best


def dot(left, right):
    return sum(a * b for a, b in zip(left, right, strict=True))


def certify(points, degree):
    """Worst loss sets for nine rational coordinates. No precision threshold or grid."""
    require(len(points) == 9 and len(set(points)) == 9, "need nine different points")
    require(degree in (1, 2), "unsupported degree")
    require(
        all(type(v) in (Q, int) and 0 <= v <= 1 for p in points for v in p),
        "exact coordinates required",
    )
    dim = {1: 3, 2: 6}[degree]
    hx, hy = (lcm(*(p[axis].denominator for p in points)) for axis in (0, 1))
    matrix = [row(int(x * hx), int(y * hy), dim) for x, y in points]
    scale = row(hx, hy, dim)
    indices = tuple(range(9))
    bases = []
    winners = [None] * len(LOSSES)
    signs = list(product((-1, 1), repeat=dim - 1))
    for active in combinations(indices, dim):
        result = inverse_integer([matrix[i] for i in active])
        if result is None:
            continue
        inv, den = result
        bases.append(frozenset(active))
        others = [i for i in indices if i not in active]
        for tail in signs:
            coef = tuple(dot(line, (1, *tail)) for line in inv)
            extra = tuple(i for i in others if abs(dot(matrix[i], coef)) <= den)
            loss = len(others) - len(extra)
            if loss >= len(winners):
                continue
            poly = tuple(a * b for a, b in zip(coef, scale, strict=True))
            peak, div, *point = maximum(poly)
            div *= den
            best = winners[loss]
            if best is None or peak * best[1] > best[0] * div:
                winners[loss] = (peak, div, point, poly, den, active + extra)

    records = []
    best = None
    for k in LOSSES:
        bad = next(
            (
                s
                for s in combinations(indices, 9 - k)
                if not any(b.issubset(s) for b in bases)
            ),
            None,
        )
        if bad is not None:
            null = invisible([matrix[i] for i in bad], dim)
            poly = tuple(a * b for a, b in zip(null, scale, strict=True))
            peak, _, *point = maximum(poly)
            require(peak > 0, "zero ambiguity")
            status, gain, den, common = "unbounded", None, 1, bad
        else:
            v = winners[k]
            if v and (best is None or v[0] * best[1] > best[0] * v[1]):
                best = v
            require(best is not None, "bounded polytope missing its vertices")
            peak, div, point, poly, den, common = best
            status, gain = "finite", str(Q(peak, div))
        x, xd, y, yd = point
        records.append(
            {
                "k": k,
                "status": status,
                "gain": gain,
                "rows": sorted(common[: 9 - k]),
                "field": [str(Q(a, den)) for a in poly],
                "target": [str(Q(x, xd)), str(Q(y, yd))],
            }
        )
    return records
