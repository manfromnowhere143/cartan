"""Static maps, ordinary plate fits and repeatability on withheld identities."""

import json
from functools import lru_cache

import numpy as np

from backend.calibration.fields import PACKET, SOURCE_HASH, checked
from backend.exposures.fit import WIDTH, control, solve
from backend.exposures.sample import require

from .stress import Affine, TOL, compare

OPTIONS = (
    "raw_affine",
    "pre",
    "post",
    "pre_quadratic",
    "post_quadratic",
    "idc",
    "idc_affine",
    "idc_robust",
    "idc_quadratic",
    "delivered",
)


@lru_cache(maxsize=1)
def coefficients():
    return json.loads(checked(PACKET / "coefficients.json", SOURCE_HASH))


def static_maps(chip, pixel):
    require(chip in (1, 2), "unknown chip")
    x, y = (pixel - [2047, 1023]).T
    result = {}
    for era in ("pre", "post"):
        rows = coefficients()[era]["coefficients"]
        values = []
        for axis in "XY":
            r = rows[str(chip) + axis]
            values.append(
                20
                * sum(
                    float.fromhex(r[f"C{axis}{d}{k}"]) * x**k * y ** (d - k)
                    for d in range(1, 6)
                    for k in range(d + 1)
                )
            )
        result[era] = np.column_stack(values)
    # ADR-016 expands the difference in an independent rational power basis.
    require(
        np.allclose(
            result["post"] - result["pre"],
            control(chip, pixel / WIDTH),
            rtol=0,
            atol=1e-10,
        ),
        "distortion expansion disagreement",
    )
    return result


def design(position, refs, degree):
    require(degree in (1, 2), "unsupported plate degree")
    scale = position[refs].std(axis=0)
    if np.any(scale == 0):
        return None
    x, y = ((position - position[refs].mean(axis=0)) / scale).T
    terms = [np.ones_like(x), x, y]
    if degree == 2:
        terms.extend([x * x, x * y, y * y])
    return np.column_stack(terms)


def plate(position, sky, refs, checks, *, degree=1, robust=False):
    require(not np.any(refs & checks), "check star leaked into fit")
    x = design(position, refs, degree)
    if x is None:
        return None
    a = x[refs]
    target = sky[refs]
    weight = np.ones((len(a), 1))
    for iteration in range(4 if robust else 1):
        matrix = a * weight
        _, left = solve(matrix)
        if left is None:
            return None
        params = left @ (target * weight)
        q, r = np.linalg.qr(matrix, mode="reduced")
        alternative = np.linalg.solve(r, q.T @ (target * weight))
        require(
            np.allclose(x[checks] @ params, x[checks] @ alternative, rtol=0, atol=1e-6),
            "QR and spectral predictions disagree",
        )
        if robust and iteration < 3:
            residual = np.linalg.norm(target - a @ params, axis=1)
            cap = max(0.5, 1.5 * float(np.median(residual)))
            weight = np.sqrt(cap / np.maximum(cap, residual))[:, None]
    return Affine(x[checks] @ params - sky[checks], (x[checks] @ left) * weight.T)


def summary(error, edge):
    maximum = np.abs(error).max(axis=1)
    return {
        "max": float(maximum.max()),
        "median": float(np.median(maximum)),
        "p90": float(np.quantile(maximum, 0.9)),
        "outer": float(maximum[edge].max()) if edge.any() else None,
    }


def enough(refs, checks):
    return np.count_nonzero(refs) >= 12 and np.count_nonzero(checks) >= 8


def stress_test(maps, stars, fits):
    refs, checks = stars.references, stars.checks
    idx = np.r_[np.flatnonzero(refs), np.flatnonzero(checks)]
    sigma = stars.sigma[idx]
    stress = compare(fits["pre"], fits["post"], sigma)
    if stress["state"] == "reversed":
        q = np.array(stress["scaled_perturbation"])
        require(np.isfinite(q).all() and np.max(np.abs(q)) <= 1, "witness outside box")
        changed = stars.sky.copy()
        changed[idx] += sigma * q
        errors = {
            k: float(np.max(np.abs(plate(m, changed, refs, checks).error)))
            for k, m in maps.items()
        }
        sign = 1 if stress["nominal_winner"] == "pre" else -1
        achieved = sign * (errors["pre"] - errors["post"])
        require(
            achieved > TOL and abs(achieved - stress["lower_mas"]) < 1e-7,
            "reversal did not replay",
        )
        stress["refit_mas"] = errors
    return stress


def evaluate(stars, chip):
    refs, checks = stars.references, stars.checks
    edge = stars.edge[checks]
    right, top = (stars.pixel[checks] >= WIDTH / 2).T
    quadrant = np.bincount(right.astype(int) + 2 * top, minlength=4)
    info = {
        "references": int(refs.sum()),
        "check_stars": int(checks.sum()),
        "outer_checks": int(edge.sum()),
        "quadrants": quadrant.tolist(),
    }
    if not enough(refs, checks):
        return {**info, "state": "insufficient"}
    maps = static_maps(chip, stars.pixel)
    fits = {}
    for name, pos in (
        ("raw_affine", stars.pixel),
        *maps.items(),
        ("idc_affine", stars.idc),
    ):
        fits[name] = plate(pos, stars.sky, refs, checks)
    for name, pos in (*maps.items(), ("idc", stars.idc)):
        fits[name + "_quadratic"] = plate(pos, stars.sky, refs, checks, degree=2)
    fits["idc_robust"] = plate(stars.idc, stars.sky, refs, checks, robust=True)
    if any(fit is None for fit in fits.values()):
        return {
            **info,
            "state": "unidentified",
            "missing": [k for k, v in fits.items() if v is None],
        }
    errors = {k: v.error for k, v in fits.items()}
    errors.update(
        idc=(stars.idc - stars.sky)[checks],
        delivered=(stars.delivered - stars.sky)[checks],
    )
    require(set(errors) == set(OPTIONS), "comparison missing")
    scores = {k: summary(values, edge) for k, values in errors.items()}
    effects = {
        k: (None if value is None else value - scores["pre"][k])
        for k, value in scores["post"].items()
    }
    return {
        **info,
        "state": "covered" if quadrant.min() > 0 and edge.sum() >= 2 else "partial",
        "scores_mas": scores,
        "post_minus_pre_mas": effects,
        "catalogue": stress_test(maps, stars, fits),
    }


def repeat(early, late, chip):
    if early is None or late is None:
        return {"state": "unavailable"}
    _, i, j = np.intersect1d(
        early.ids, late.ids, assume_unique=True, return_indices=True
    )
    require(np.array_equal(early.checks[i], late.checks[j]), "changed roles")
    refs = early.references[i] & late.references[j]
    checks = early.checks[i]
    counts = {"references": int(refs.sum()), "check_stars": int(checks.sum())}
    if not enough(refs, checks):
        return {**counts, "state": "insufficient"}
    target, current = (
        static_maps(chip, early.pixel[i]),
        static_maps(chip, late.pixel[j]),
    )
    scores = {}
    for key in ("pre", "post"):
        fit = plate(current[key], target[key], refs, checks)
        if fit is None:
            return {**counts, "state": "unidentified"}
        scores[key] = summary(fit.error, early.edge[i][checks])
    return {**counts, "state": "compared", "scores_rectified_px": scores}
