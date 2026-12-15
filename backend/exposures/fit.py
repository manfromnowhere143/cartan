"""Finite, matched-position comparisons. Image IO and associations are upstream."""

from dataclasses import dataclass
from functools import lru_cache
from itertools import product

import numpy as np

from backend.calibration.fields import fields
from .sample import require, scoring

GRIDS = {"original": 1 / 8, "wider": 1 / 16}
TERMS = {"shift": 1, "affine": 3, "quadratic": 6}
WIDTH = np.array([4095.0, 2047.0])
TIE = 1e-6


def design(uv):
    x, y = (2 * uv - 1).T
    return np.column_stack((np.ones_like(x), x, y, x * x, x * y, y * y))


@lru_cache(maxsize=2)
def coefficients(chip):
    require(chip in (1, 2), "unknown chip")
    model = fields()[0]
    values = np.zeros((2, 6, 6))
    for axis, name in enumerate("XY"):
        for (i, j), value in model[str(chip) + name].items():
            values[axis, i, j] = float(value)
    return values


def control(chip, uv):
    return np.column_stack(
        [np.polynomial.polynomial.polyval2d(*uv.T, poly) for poly in coefficients(chip)]
    )


@dataclass(frozen=True)
class Stars:
    ids: np.ndarray
    uv: np.ndarray
    offset: np.ndarray
    delivered: np.ndarray

    def __post_init__(self):
        n = len(self.ids)
        require(
            self.ids.shape == (n,) and self.ids.dtype.kind in "iu", "inexact source ID"
        )
        require(len(np.unique(self.ids)) == n, "duplicate source")
        for a in (self.uv, self.offset, self.delivered):
            require(
                a.shape == (n, 2) and np.isfinite(a).all(),
                "missing or invalid position",
            )
        require(((self.uv >= 0) & (self.uv <= 1)).all(), "outside chip")

    @property
    def held(self):
        return np.array([scoring(int(i)) for i in self.ids], dtype=bool)

    @property
    def edge(self):
        return np.min(np.minimum(self.uv, 1.0 - self.uv), axis=1) < 1 / 32

    @property
    def pool(self):
        return np.flatnonzero(~self.held & ~self.edge)


def choose(stars, margin):
    """One nearest reference per disk. -1 is an explicit, never indexed vacancy."""
    pool = stars.pool
    anchors = (margin, 0.5, 1 - margin)
    chosen = []
    for v, u in product(anchors, repeat=2):
        r2 = np.sum((stars.uv[pool] - (u, v)) ** 2, axis=1)
        near = np.flatnonzero(r2 <= 0.14**2)
        if len(near):
            order = np.lexsort((stars.ids[pool[near]], r2[near]))
            chosen.append(int(pool[near[order[0]]]))
        else:
            chosen.append(-1)
    available = [i for i in chosen if i != -1]
    require(len(set(available)) == len(available), "reused reference within a grid")
    return chosen


def solve(matrix):
    """Left inverse only on an identified, well-conditioned design."""
    u, s, vt = np.linalg.svd(matrix, full_matrices=False)
    rank = int((s > s[0] * 1e-12).sum()) if len(s) else 0
    if rank < matrix.shape[1] or s[0] / s[-1] > 1e6:
        return rank, None
    return rank, (vt.T / s) @ u.T


@dataclass(frozen=True)
class Correction:
    terms: np.ndarray
    reference_count: int
    gain: float | None

    def predict(self, x):
        return x[:, : len(self.terms)] @ self.terms


def estimate(a, y, rows, ncol, targets, *, robust=False, solver=solve):
    x = a[rows, :ncol]
    values = y[rows]
    rank, inverse = solver(x)
    if inverse is None:
        return rank, None
    beta = inverse @ values
    if robust:
        for _ in range(3):
            residual = np.linalg.norm(values - x @ beta, axis=1)
            cap = max(0.01, 1.5 * float(np.median(residual)))
            root = np.sqrt(cap / np.maximum(residual, cap))[:, None]
            rank, weighted = solver(x * root)
            if weighted is None:
                return rank, None
            beta = weighted @ (values * root)
    gain = None
    if len(rows) == 9 and not robust and len(targets):
        weights = targets[:, :ncol] @ inverse
        gain = float(np.abs(weights).sum(axis=1).max())
    return rank, Correction(beta, len(rows), gain)


def fits(stars, values, solver=solve):
    """Neither the grid selector nor fit weights see held-out offsets."""
    a = design(stars.uv)
    targets = a[stars.held]
    corrections = {"unchanged": Correction(np.zeros((1, 2)), 0, None)}
    layouts = {}
    for grid, margin in GRIDS.items():
        indices = choose(stars, margin)
        rows = np.array([i for i in indices if i != -1], dtype=int)
        layout = {"ids": [int(stars.ids[i]) if i != -1 else None for i in indices]}
        for label, ncol in TERMS.items():
            rank, fit = estimate(a, values, rows, ncol, targets, solver=solver)
            layout[label + "_rank"] = rank
            corrections[grid + "_" + label] = fit if len(rows) == 9 else None
        layouts[grid] = layout
    for label, size in (("affine", 3), ("quadratic", 6), ("robust_affine", 3)):
        _, corrections["all_" + label] = estimate(
            a,
            values,
            stars.pool,
            size,
            targets,
            robust=label == "robust_affine",
            solver=solver,
        )
    return corrections, layouts


def metrics(ids, residual, edge):
    require(len(ids) > 0 and np.isfinite(residual).all(), "empty or nonfinite score")
    error = np.max(np.abs(residual), axis=1)
    # Retain the full maximum. Resolve numerical ties only for the diagnostic ID.
    maximum = float(error.max())
    peak_id = int(ids[error >= maximum - 1e-12].min())
    mid, tail = np.quantile(error, [0.5, 0.9], method="linear")
    return {
        "maximum": maximum,
        "peak_id": peak_id,
        "median": float(mid),
        "p90": float(tail),
        "edge_maximum": float(error[edge].max()) if edge.any() else None,
        "edge_p90": float(np.quantile(error[edge], 0.9, method="linear"))
        if edge.any()
        else None,
    }


def evaluate(stars, values, models):
    held = stars.held
    ids = stars.ids[held]
    edge = stars.edge[held]
    x = design(stars.uv[held])
    scores = {}
    for name, fit in models.items():
        if fit is None or not len(ids):
            scores[name] = None
            continue
        scores[name] = metrics(ids, values[held] - fit.predict(x), edge)
        scores[name]["references"] = fit.reference_count
        scores[name]["gain"] = fit.gain
    return scores


def compare(stars, chip, previous=None, solver=solve):
    held = stars.held
    n = int(held.sum())
    nedge = int((held & stars.edge).sum())
    cell = {"targets": n, "outer": nedge, "pool": len(stars.pool), "scores": {}}
    trained = {}
    for channel, values in (
        ("measured", stars.offset),
        ("model", control(chip, stars.uv)),
    ):
        trained[channel], layouts = fits(stars, values, solver)
        cell["layouts"] = layouts
        scores = evaluate(stars, values, trained[channel])
        if channel == "measured":
            scores["delivered"] = (
                metrics(stars.ids[held], stars.delivered[held], stars.edge[held])
                if n
                else None
            )
        cell["scores"][channel] = scores
        if previous:
            cell.setdefault("carried", {})[channel] = evaluate(
                stars, values, previous[channel]
            )
    reasons = []
    if n < 30:
        reasons.append("fewer than 30 targets")
    if nedge < 5:
        reasons.append("fewer than five outer targets")
    for grid in GRIDS:
        if None in cell["layouts"][grid]["ids"]:
            reasons.append(grid + " incomplete")
    if any(fit is None for models in trained.values() for fit in models.values()):
        reasons.append("fit unavailable")
    cell["incomplete"] = reasons
    return cell, trained
