"""Recover a common offset from reference stars before measuring any check star."""

import numpy as np
from scipy.ndimage import convolve, maximum_filter, minimum_filter

from backend.exposures.photometry import coarse


def peaks(image, predicted, radius=40):
    """Return integer offsets to isolated significant maxima, grouped by prediction."""
    height, width = image.data.shape
    for i, (x, y) in enumerate(np.rint(predicted).astype(int)):
        x0, y0 = max(x - radius - 1, 0), max(y - radius - 1, 0)
        region = np.s_[
            y0 : min(y + radius + 2, height), x0 : min(x + radius + 2, width)
        ]
        sky = image.data[region]
        error = image.error[region]
        valid = (
            (image.dq[region] == 0)
            & (error > 0)
            & np.isfinite(error)
            & np.isfinite(sky)
        )
        if not valid.any():
            continue
        bright = valid & (sky - np.median(sky[valid]) >= 20 * error)
        # A unique maximum in the local pixel neighbourhood. Ties are rejected.
        maxima = (sky == maximum_filter(sky, 3)) & bright
        isolated = maxima & (convolve(maxima.astype(int), np.ones((3, 3), int)) == 1)
        isolated &= minimum_filter(np.isfinite(sky).astype(int), 3) == 1
        rows, cols = np.nonzero(isolated[1:-1, 1:-1])
        if len(rows):
            yield i, np.column_stack((cols + x0 + 1 - x, rows + y0 + 1 - y))


def consensus(predicted, groups, radius=40):
    size = 2 * radius + 1
    hist = np.zeros((size, size), int)
    for _, offsets in groups:
        x, y = (offsets + radius).T
        np.add.at(hist, (y, x), 1)
    counts = convolve(hist, np.ones((3, 3), int), mode="constant", cval=0)
    y, x = np.unravel_index(counts.argmax(), counts.shape)
    mode = np.array([x, y]) - radius
    peak = int(counts[y, x])
    counts[max(y - 5, 0) : y + 6, max(x - 5, 0) : x + 6] = 0
    second = int(counts.max())
    shifts = []
    for i, offsets in groups:
        eligible = offsets[np.abs(offsets - mode).max(axis=1) <= 2]
        if not len(eligible):
            continue
        nearest = eligible[np.argmin(np.sum((eligible - mode) ** 2, axis=1))]
        shifts.append(np.rint(predicted[i]) + nearest - predicted[i])
    n = len(shifts)
    info = {
        "search_px": radius,
        "mode": mode.tolist(),
        "peak": peak,
        "runner_up": second,
        "support": n,
    }
    return (np.median(shifts, axis=0) if n >= 20 and peak >= 2 * second else None), info


def associate(image, predicted, method="original"):
    if method == "broad":
        return consensus(predicted, list(peaks(image, predicted)))
    if method not in ("original", "boundary"):
        raise ValueError("unknown search policy")
    try:
        shift, n = coarse(image, predicted)
        if method == "boundary" and np.abs(shift).max() >= 7:
            return consensus(predicted, list(peaks(image, predicted)))
        return shift, {"search_px": 8, "support": n}
    except ValueError as exc:
        if str(exc) != "fewer than 20 coarse supporters":
            raise
    shift, info = consensus(predicted, list(peaks(image, predicted)))
    if method == "original":
        info["initial_failure"] = "fewer than 20 coarse supporters"
    return shift, info
