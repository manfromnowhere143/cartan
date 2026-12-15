"""Image-only centroid estimation using the chip-specific empirical PSF."""

from collections import Counter
from dataclasses import dataclass

import numpy as np
from astropy.io import fits
from scipy.interpolate import NdBSpline, RectBivariateSpline
from scipy.ndimage import convolve, maximum_filter
from scipy.optimize import least_squares

from .projection import on_chip
from .sample import PSF_HASH, pinned, require

SQUARE = np.arange(-2, 3)
Y_PIXEL, X_PIXEL = (v.ravel() for v in np.meshgrid(SQUARE, SQUARE, indexing="ij"))


class Library:
    def __init__(self, path):
        pinned(path, PSF_HASH)
        data, h = fits.getdata(path, header=True)
        require(
            data.shape == (90, 101, 101) and np.isfinite(data).all(), "bad PSF grid"
        )
        self.x = np.array([h[f"IPSFX{i:02}"] for i in range(1, 10)]) - 1
        y = np.array([h[f"JPSFY{i:02}"] for i in range(1, 11)]) - 1
        self.y = y[:5]
        require(np.array_equal(self.y, y[5:] - 2048), "unexpected detector split")
        require(
            all((np.diff(v) > 0).all() for v in (self.x, self.y)), "invalid PSF nodes"
        )
        # Spline abscissae in detector pixels make derivatives pixel derivatives.
        grid = (np.arange(101) - 50) / 4
        self.planes = [RectBivariateSpline(grid, grid, p) for p in data]

    def weights(self, chip, x, y):
        require(chip in (1, 2), "unknown CCD")

        def interval(nodes, value):
            require(nodes[0] <= value <= nodes[-1], "out of PSF domain")
            i = max(0, int(np.searchsorted(nodes, value)) - 1)
            t = (value - nodes[i]) / (nodes[i + 1] - nodes[i])
            return ((i, 1 - t), (i + 1, t))

        return [
            (45 * (2 - chip) + 9 * j + i, wx * wy)
            for j, wy in interval(self.y, y)
            for i, wx in interval(self.x, x)
            if wx * wy
        ]

    def aperture(self, chip, x, y):
        """Combine the four local splines once, then evaluate one per iteration."""
        local = self.weights(chip, x, y)
        template = self.planes[local[0][0]]
        coef = sum(weight * self.planes[i].get_coeffs() for i, weight in local)
        spline = NdBSpline(
            template.get_knots(),
            coef.reshape(101, 101),
            template.degrees,
            extrapolate=False,
        )

        def evaluate(row, col, *, drow=0, dcol=0):
            return spline(np.column_stack((row, col)), nu=(drow, dcol))

        return evaluate


@dataclass(frozen=True)
class Image:
    data: np.ndarray
    error: np.ndarray
    dq: np.ndarray
    chip: int


@dataclass(frozen=True)
class Core:
    x: int
    y: int
    flux: np.ndarray
    sigma: np.ndarray
    sky: float


def coarse(image, predicted):
    """Match shifts are estimated before any score identities enter the search."""
    points = np.rint(predicted).astype(int)
    offsets = np.arange(-8, 9)
    windows = image.data[
        points[:, 1, None, None] + offsets[None, :, None],
        points[:, 0, None, None] + offsets[None, None, :],
    ].reshape(len(points), 289)
    k = windows.argmax(axis=1)
    excess = windows[np.arange(len(points)), k] - np.median(windows, axis=1)
    delta = np.column_stack([k % 17, k // 17]) - 8
    x, y = (points + delta).T
    err = image.error[y, x]
    good = (
        (image.dq[y, x] == 0)
        & np.isfinite(err)
        & (err > 0)
        & np.isfinite(excess)
        & (excess >= 20 * err)
    )
    hist = np.zeros((17, 17), dtype=int)
    np.add.at(hist, (delta[good, 1] + 8, delta[good, 0] + 8), 1)
    density = convolve(hist, np.ones((3, 3), dtype=int), mode="constant", cval=0)
    mode = np.array(np.unravel_index(density.argmax(), hist.shape))[::-1] - 8
    support = good & (np.max(np.abs(delta - mode), axis=1) <= 2)
    n = int(support.sum())
    require(n >= 20, "fewer than 20 coarse supporters")
    return np.median(points[support] + delta[support] - predicted[support], axis=0), n


def peak_core(image, xy):
    """Return a reason or a checked 5×5 core. Positions are always in (x,y) order."""
    col, row = np.rint(xy).astype(int)
    height, width = image.data.shape
    if not (6 <= row < height - 6 and 6 <= col < width - 6):
        return "outside"
    window = image.data[row - 3 : row + 4, col - 3 : col + 4]
    k = window.argmax()
    y, x = row + k // 7 - 3, col + k % 7 - 3
    if np.hypot(x - xy[0], y - xy[1]) > 3:
        return "distance"
    sky = float(np.median(window))
    patch = np.s_[y - 2 : y + 3, x - 2 : x + 3]
    if image.dq[patch].any():
        return "flagged"
    data = image.data[patch].astype(float).ravel()
    err = image.error[patch].astype(float).ravel()
    if not (
        np.isfinite(data).all()
        and np.isfinite(err).all()
        and np.isfinite(sky)
        and (err > 0).all()
    ):
        return "invalid"
    center = data[12]
    excess = center - sky
    if excess < 20 * err[12]:
        return "faint"
    if np.count_nonzero(data.reshape(5, 5)[1:4, 1:4] >= center) != 1:
        return "plateau"
    large = image.data[y - 4 : y + 5, x - 4 : x + 5]
    if large.shape != (9, 9) or not np.isfinite(large).all():
        return "outside"
    maxima = (maximum_filter(large, size=3) == large) & (large > sky + excess / 4)
    if np.count_nonzero(maxima[1:8, 1:8]) != 1:
        return "competing"
    return Core(
        int(x), int(y), data, np.hypot(err, 0.01 * np.maximum(data - sky, 0)), sky
    )


def fit_core(core, psf):
    """Weighted local fit with analytic derivatives. No sky prediction is passed in."""

    def residual(z):
        dx, dy, scale, sky = z
        model = psf(Y_PIXEL - dy, X_PIXEL - dx)
        return (scale * model + sky - core.flux) / core.sigma

    def jacobian(z):
        dx, dy, scale, _ = z
        rows, cols = Y_PIXEL - dy, X_PIXEL - dx
        return (
            np.column_stack(
                [
                    -scale * psf(rows, cols, dcol=1),
                    -scale * psf(rows, cols, drow=1),
                    psf(rows, cols),
                    np.ones(25),
                ]
            )
            / core.sigma[:, None]
        )

    flux = np.maximum(core.flux - core.sky, 0).sum() / psf(Y_PIXEL, X_PIXEL).sum()
    start = [0.0, 0.0, flux, core.sky]
    result = least_squares(
        residual,
        start,
        jac=jacobian,
        x_scale="jac",
        max_nfev=40,
        ftol=1e-11,
        xtol=1e-11,
        gtol=1e-11,
        bounds=([-1.0, -1.0, 0.0, -np.inf], [1.0, 1.0, np.inf, np.inf]),
    )
    dx, dy, flux, sky = result.x
    if not result.success or flux <= 0 or max(abs(dx), abs(dy)) >= 0.95:
        return "fit"
    total = flux * psf(Y_PIXEL - dy, X_PIXEL - dx).sum()
    q = np.abs(result.fun * core.sigma).sum() / total
    if not (total > 0 and 0 <= q <= 0.12):
        return "shape"
    return core.x + dx, core.y + dy, q


def measure(image, library, positions, shift, held, *, displaced=False):
    """The displaced trace takes no part in either fitting or scoring."""
    counts = {"score": Counter(), "reference": Counter()}
    accepted = []
    for i, point in enumerate(positions):
        if displaced and not held[i]:
            continue
        pool = counts["score" if held[i] else "reference"]
        if displaced:
            point = point + (25.0, 0.0)
            if not on_chip(point):
                pool["outside_shift"] += 1
                continue
        core = peak_core(image, point + shift)
        if isinstance(core, str):
            pool[core] += 1
            continue
        fit = fit_core(core, library.aperture(image.chip, core.x, core.y))
        if isinstance(fit, str):
            pool[fit] += 1
            continue
        pool["accepted"] += 1
        accepted.append((i, *fit))
    return accepted, counts
