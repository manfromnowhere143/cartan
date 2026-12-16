"""Exact integer checks for a finite fixed-association affine model."""

from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt, lcm

import numpy as np
from scipy.optimize import minimize

from backend.exposures.sample import require

SKY = 10**7
FACTOR = 10**10
MULT = 10**12
GRID = 10**8
LIMIT = 25


def integers(values, scale):
    require(
        np.isfinite(values).all() and np.max(np.abs(values)) * scale < 2**52,
        "unsafe decimal conversion",
    )
    return np.rint(values * scale).astype(np.int64).astype(object)


def weights(refs, checks):
    """Rational intercept fit. Eliminate the mean before inverting a 2×2 matrix."""
    n = len(refs)
    x, y = n * refs - refs.sum(axis=0), n * checks - refs.sum(axis=0)
    (a, b), (_, d) = x.T @ x
    det = a * d - b * b
    require(n >= 3 and det > 0, "unidentified affine design")
    h = det + n * y @ np.array([[d, -b], [-b, a]], object) @ x.T
    den = n * det
    common = gcd(den, *h.flat)
    return h // common, den // common


@dataclass
class Rows:
    # Signed component errors are (b + g q) / d. Test both signs.
    b: np.ndarray
    g: np.ndarray
    d: int

    @property
    def passes(self):
        return max(abs(self.b)) <= LIMIT * self.d

    @classmethod
    def stack(cls, groups):
        den = lcm(*(r.d for r in groups))
        return cls(
            *(
                np.concatenate([getattr(r, k) * (den // r.d) for r in groups])
                for k in ("b", "g")
            ),
            den,
        )


def make_rows(stars, sky7, factor10, start):
    fit, test = np.flatnonzero(stars.references), np.flatnonzero(stars.checks)
    xy = integers(stars.idc, SKY)
    h, d = weights(xy[fit], xy[test])
    w = np.zeros((len(test), len(sky7)), object)
    w[:, start + fit] = h
    w[np.arange(len(test)), start + test] = -d
    require((w.sum(axis=1) == 0).all(), "translation did not cancel")
    b = (w @ sky7).ravel() * (FACTOR // SKY)
    used = np.flatnonzero(np.any(w != 0, axis=0))
    g = np.stack([w[:, used] @ factor10[2 * used + j] for j in range(2)], axis=1)
    return Rows(b, g.reshape(len(b), -1), d * FACTOR), np.asarray(w / d, float)


def outward(square, upper):
    """Floor or ceil of an exact nonnegative square root on an eight-place grid."""
    n, d = square.numerator * GRID**2, square.denominator
    k = isqrt(n // d)
    return (k + int(upper and k * k * d < n)) / GRID


def entry_multipliers(b, g):
    """Untrusted nonnegative dual search. Its status cannot certify a bound."""
    a = np.vstack([g, -g])
    v = np.r_[b, -b] - LIMIT + 1e-6
    gram = a @ a.T

    def objective(t):
        gt = gram @ t
        return t @ (gt / 2 - v), gt - v

    sol = minimize(
        objective,
        np.zeros(len(a)),
        jac=True,
        method="L-BFGS-B",
        bounds=[(0, None)] * len(a),
        options={"ftol": 1e-15, "gtol": 1e-11, "maxiter": 5000},
    )
    plus, minus = np.split(np.maximum(sol.x, 0), 2)
    # An infeasible primal can send dual iterates to infinity. Scaling a
    # finite ray preserves its separation bound. It need not give entry.
    ray = minus - plus
    if not np.isfinite(ray).all():
        return np.zeros(len(b), object)
    return integers(ray / max(1.0, np.max(abs(ray)) / 1000), MULT)


def certify(rows):
    """Return outward bounds and coefficients k for q = Gᵀ k / 10¹²."""
    b, g, d = rows.b, rows.g, rows.d
    lengths = (g * g).sum(axis=1)
    if rows.passes:
        candidates = [
            (Fraction((LIMIT * d - abs(y)) ** 2, s), i)
            for i, (y, s) in enumerate(zip(b, lengths))
            if s
        ]
        if not candidates:
            return {
                "state": "invariant",
                "lower": None,
                "upper": None,
                "multipliers": [],
            }
        lower, i = min(candidates)
        k = np.zeros(len(b), object)
        # Step strictly through the closest face. Equality still passes.
        step = (LIMIT * d - abs(b[i])) * 10**7 + d
        k[i] = (1 if b[i] >= 0 else -1) * (step * d * MULT // (lengths[i] * 10**7) + 1)
    else:
        k = entry_multipliers(np.asarray(b / d, float), np.asarray(g / d, float))
        sep = -k @ b - LIMIT * d * sum(abs(k))
        normal = k @ g
        lower = (
            Fraction(max(0, sep) ** 2, normal @ normal)
            if normal @ normal
            else Fraction(0)
        )
    normal = k @ g
    qden = MULT * d
    after = b * qden + g @ normal
    flips = (max(abs(after)) <= LIMIT * d * qden) != rows.passes
    upper = Fraction(normal @ normal, qden * qden) if flips else None
    require(upper is None or lower <= upper, "inconsistent certificate")
    return {
        "state": "exit" if rows.passes else "entry",
        "lower": outward(lower, False),
        "upper": outward(upper, True) if flips else None,
        "multipliers": [[i, t] for i, t in enumerate(k) if t],
    }


def coefficients(record, size):
    k = np.zeros(size)
    for i, t in record["multipliers"]:
        k[i] = t / MULT
    return k
