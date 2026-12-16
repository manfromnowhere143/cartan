"""Can shared catalogue changes reverse two maximum-error scores?

The fitted models use identical reference and check rows. Do not perturb
the results of the fits independently. All coordinates are in mas.
"""

from dataclasses import dataclass
from warnings import catch_warnings, filterwarnings

import numpy as np
from scipy.optimize import OptimizeWarning, linprog

from backend.exposures.sample import require

TOL = 1e-6


@dataclass(frozen=True)
class Affine:
    error: np.ndarray  # fitted minus catalogue for withheld stars
    weights: np.ndarray  # predicted positions = weights @ reference positions


def signed_rows(fit, sigma):
    """Stack both signs and axes. Columns are interleaved east/north by star."""
    checks, refs = fit.weights.shape
    require(checks > 0 and refs > 0 and fit.error.shape == (checks, 2), "empty fit")
    require(sigma.shape == (refs + checks, 2), "catalogue row order")
    require(np.isfinite(sigma).all() and (sigma >= 0).all(), "invalid formal errors")
    require(
        np.isfinite(fit.error).all() and np.isfinite(fit.weights).all(), "invalid fit"
    )
    base = fit.error.ravel()
    jac = np.kron(np.column_stack((fit.weights, -np.eye(checks))), np.eye(2))
    jac *= sigma.ravel()
    return np.r_[base, -base], np.vstack((jac, -jac))


def dual_upper(value, row, b, other, multipliers):
    """Any convex combination gives an upper bound, even a suboptimal one."""
    p = np.maximum(multipliers, 0.0)
    require(np.isfinite(p).all() and p.sum() > 0, "missing dual weights")
    p /= p.sum()
    return float(value - p @ b + np.abs(row - p @ other).sum())


def optimize_row(value, row, b, other, matrix):
    # Epigraph t >= b + other q. Objective minimizes t - row q.
    with catch_warnings():
        filterwarnings(
            "ignore",
            message="Unrecognized options.*threads.*",
            category=OptimizeWarning,
        )
        opt = linprog(
            np.r_[-row, 1.0],
            A_ub=matrix,
            b_ub=-b,
            bounds=[(-1.0, 1.0)] * len(row) + [(None, None)],
            method="highs-ds",
            options={
                "threads": 1,
                "primal_feasibility_tolerance": 1e-9,
                "dual_feasibility_tolerance": 1e-9,
                "time_limit": 5,
            },
        )
    if not opt.success:
        return None
    q = np.clip(opt.x[:-1], -1.0, 1.0)
    lower = float(value + row @ q - (b + other @ q).max())
    upper = dual_upper(value, row, b, other, -opt.ineqlin.marginals)
    require(
        np.isfinite([lower, upper]).all() and lower <= upper + 1e-7,
        "inconsistent LP witnesses",
    )
    return q, upper


def compare(pre, post, sigma):
    """Return sufficient evidence for a sign, a concrete reversal or abstention."""
    require(pre.weights.shape == post.weights.shape, "unpaired reference sets")
    a, left = signed_rows(pre, sigma)
    b, right = signed_rows(post, sigma)
    span = float((np.abs(a - b) + np.abs(left - right).sum(axis=1)).max())
    nominal = float(b.max() - a.max())
    if abs(nominal) <= TOL:
        return {"state": "tie", "effect_interval_mas": [-span, span]}
    winner = "pre" if nominal > 0 else "post"
    if winner == "post":
        a, b, left, right = b, a, right, left
    # A single opposing row is already a valid convex combination. Prune
    # before solving, retaining an upper bound even when a witness suffices.
    k = int(b.argmax())
    bounds = a - b[k] + np.abs(left - right[k]).sum(axis=1)
    best = float(a.max() - b.max())
    best_q = np.zeros(left.shape[1])
    matrix = np.column_stack((right, -np.ones(len(b))))
    solved = failures = 0
    for i in np.argsort(-bounds, kind="stable"):
        if bounds[i] < -TOL or best > TOL:
            break
        result = optimize_row(a[i], left[i], b, right, matrix)
        if result is None:
            failures += 1
            continue
        q, upper = result
        solved += 1
        bounds[i] = min(upper, bounds[i])
        achieved = float((a + left @ q).max() - (b + right @ q).max())
        if achieved > best:
            best, best_q = achieved, q
    top = float(bounds.max())
    require(best <= top + 1e-7, "witness contradicts upper bound")
    state = "reversed" if best > TOL else "stable" if top < -TOL else "unresolved"
    result = {
        "state": state,
        "nominal_winner": winner,
        "lower_mas": best,
        "upper_mas": top,
        "solved": solved,
        "failed": failures,
        "rows": len(a),
    }
    high = min(span, top)
    result["effect_interval_mas"] = [-span, high] if winner == "post" else [-high, span]
    if state == "reversed":
        result["scaled_perturbation"] = best_q.reshape(-1, 2).tolist()
    return result
