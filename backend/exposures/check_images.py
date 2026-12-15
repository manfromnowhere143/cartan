"""Independent forward projection and variable-projection check of image evidence."""

import argparse
import hashlib
import tempfile
from collections import Counter
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.utils import data, iers
from scipy.interpolate import RectBivariateSpline
from scipy.optimize import minimize

from .extract import unpack
from .fit import WIDTH
from .projection import Catalog, angular_mas, candidates, solutions
from .records import read_measurement
from .sample import PSF_HASH, encoded, inventory, pinned, require


def interpolate(hdu, pixel):
    """Bilinear lookup. All inputs here are FITS one-based coordinates."""
    tab = hdu.data.astype(float)
    h = hdu.header

    def axis(i):
        return (
            (pixel[:, i - 1] - h["CRVAL" + str(i)]) / h["CDELT" + str(i)]
            + h["CRPIX" + str(i)]
            - 1
        )

    x, y = np.clip(axis(1), 0, tab.shape[1] - 1), np.clip(axis(2), 0, tab.shape[0] - 1)
    i = np.minimum(x.astype(int), tab.shape[1] - 2)
    j = np.minimum(y.astype(int), tab.shape[0] - 2)
    u, v = x - i, y - j
    return ((1 - u) * tab[j, i] + u * tab[j, i + 1]) * (1 - v) + (
        (1 - u) * tab[j + 1, i] + u * tab[j + 1, i + 1]
    ) * v


def forward(hdus, version, key, xy):
    """Use header values and direct TAN trigonometry, with no WCS library calls."""
    h = hdus["SCI", version].header

    def vec(prefix):
        return np.array([h[prefix + str(i) + key] for i in (1, 2)])

    def warp(prefix, name, pts):
        result = []
        for i in ("1", "2"):
            require(
                h[prefix + i + ".AXIS.1"] == 1 and h[prefix + i + ".AXIS.2"] == 2,
                "table orientation",
            )
            ext = int(h[prefix + i + ".EXTVER"])
            result.append(interpolate(hdus[name, ext], pts))
        return np.column_stack(result)

    pix = xy + 1
    corrected = pix + warp("D2IM", "D2IMARR", pix)
    x, y = (corrected - vec("CRPIX")).T

    def sip(letter):
        degree = h[letter + "_ORDER"]
        return sum(
            h.get(f"{letter}_{i}_{j}", 0.0) * x**i * y**j
            for i in range(degree + 1)
            for j in range(degree - i + 1)
        )

    focal = np.column_stack((x + sip("A"), y + sip("B"))) + warp(
        "DP", "WCSDVARR", corrected
    )
    cd = np.array([[h[f"CD{i}_{j}" + key] for j in (1, 2)] for i in (1, 2)])
    xi, eta = np.deg2rad(cd @ focal.T)
    a, d = np.deg2rad(vec("CRVAL"))
    denominator = np.cos(d) - eta * np.sin(d)
    return np.rad2deg(
        np.column_stack(
            [
                a + np.arctan2(xi, denominator),
                np.arctan2(np.sin(d) + eta * np.cos(d), np.hypot(denominator, xi)),
            ]
        )
    )


def direct_psf(library, chip, x, y):
    """Interpolate raw tabulated intensity first, then fit a fresh bicubic spline."""
    pixels, h = library
    col = np.array([h[f"IPSFX{i:02}"] for i in range(1, 10)])
    row = np.array([h[f"JPSFY{i:02}"] for i in range(1, 11)])
    xc = x + 1
    yc = y + 1 + (2 - chip) * 2048
    i = np.searchsorted(col, xc, side="right") - 1
    j = np.searchsorted(row, yc, side="right") - 1
    require(0 <= i < 8 and j in (0, 1, 2, 3, 5, 6, 7, 8), "PSF boundary")
    u = (xc - col[i]) / (col[i + 1] - col[i])
    v = (yc - row[j]) / (row[j + 1] - row[j])
    at = 9 * j + i
    patch = ((1 - u) * pixels[at] + u * pixels[at + 1]) * (1 - v) + (
        (1 - u) * pixels[at + 9] + u * pixels[at + 10]
    ) * v
    nodes = np.arange(101)
    return RectBivariateSpline(nodes, nodes, patch)


def refit(sci, err, library, chip, at, measurement):
    """Profile out flux and sky analytically. Optimize the two remaining variables."""
    i, j = np.rint(at).astype(int)
    sky = np.median(sci[j - 3 : j + 4, i - 3 : i + 4])
    mx, my = np.rint(measurement).astype(int)
    r, c = np.unravel_index(sci[my - 1 : my + 2, mx - 1 : mx + 2].argmax(), (3, 3))
    x, y = mx + c - 1, my + r - 1
    patch = np.s_[y - 2 : y + 3, x - 2 : x + 3]
    z = sci[patch].astype(float).ravel()
    weight = 1 / (
        err[patch].astype(float).ravel() ** 2
        + 1e-4 * np.maximum(z - float(sky), 0) ** 2
    )
    psf = direct_psf(library, chip, x, y)
    offset = np.arange(-2, 3)
    z -= np.average(z, weights=weight)

    def objective(q):
        column = psf(50 + 4 * (offset - q[1]), 50 + 4 * (offset - q[0])).ravel()
        column -= np.average(column, weights=weight)
        flux = np.dot(weight * column, z) / np.dot(weight * column, column)
        return np.sum(weight * (z - flux * column) ** 2)

    opt = minimize(
        objective,
        [0.0, 0.0],
        method="Nelder-Mead",
        options={
            "initial_simplex": np.array([[0.0, 0.0], [0.2, 0.0], [0.0, 0.2]]),
            "maxiter": 250,
            "xatol": 1e-8,
            "fatol": 1e-10,
        },
    )
    require(opt.success and (np.abs(opt.x) < 1).all(), "profiled centroid failed")
    return float(np.abs(np.array([x, y]) + opt.x - measurement).max())


def flags(hdus, detail, catalog, sky):
    """Explain rejections without changing the acceptance mask. Bits may overlap."""
    v = detail["version"]
    _, pos, _ = candidates(catalog, sky, solutions(hdus, v)[0])
    sci = hdus["SCI", v].data
    dq = hdus["DQ", v].data
    bits = Counter()
    flagged = 0
    for xy in pos + detail["coarse_shift"]:
        i, j = np.rint(xy).astype(int)
        k = sci[j - 3 : j + 4, i - 3 : i + 4].argmax()
        x, y = i + k % 7 - 3, j + k // 7 - 3
        if np.hypot(x - xy[0], y - xy[1]) > 3:
            continue
        mask = int(
            np.bitwise_or.reduce(
                dq[y - 2 : y + 3, x - 2 : x + 3].astype(np.uint16).ravel()
            )
        )
        if mask:
            flagged += 1
            bits.update(str(1 << i) for i in range(16) if mask & (1 << i))
    require(
        flagged == sum(v.get("flagged", 0) for v in detail["matches"].values()),
        "DQ mismatch",
    )
    return dict(bits)


def verify_frame(hdus, receipt, cells, catalog, library):
    sky = catalog.sky_at((hdus[0].header["EXPSTART"] + hdus[0].header["EXPEND"]) / 2)
    output = {}
    for info in receipt["chips"]:
        chip = info["chip"]
        if chip not in cells:
            continue
        stars = cells[chip]
        v = info["version"]
        indices = np.searchsorted(catalog.ids, stars.ids)
        require(np.array_equal(catalog.ids[indices], stars.ids), "unknown Gaia ID")
        base = stars.uv * WIDTH
        image_xy = base + stars.offset
        delivered = image_xy - stars.delivered
        errors = []
        for key, p in ((info["unaligned_key"], base), ("", delivered)):
            projected = forward(hdus, v, key, p)
            errors.append(float(np.max(angular_mas(projected, sky[indices]))))
        refits = {}
        for pool in (~stars.held, stars.held):
            selected = np.flatnonzero(pool)
            if not len(selected):
                continue
            for i in np.unique(selected[[0, len(selected) // 2, -1]]):
                refits[str(stars.ids[i])] = refit(
                    hdus["SCI", v].data,
                    hdus["ERR", v].data,
                    library,
                    chip,
                    base[i] + info["coarse_shift"],
                    image_xy[i],
                )
        output[str(chip)] = {
            "stars": len(indices),
            "unaligned_max_mas": errors[0],
            "delivered_max_mas": errors[1],
            "refit_difference_px": refits,
            "flagged_cores_by_bit": flags(hdus, info, catalog, sky),
        }
        require(
            max(errors) < 0.01 and max(refits.values()) < 1e-4,
            "image check outside tolerance",
        )
    return output


def run(inputs, tables, engineering):
    pinned(inputs / "psf-primary.fits", PSF_HASH)
    pixels, h = fits.getdata(inputs / "psf-primary.fits", header=True)
    library = pixels.astype(float), h
    catalog = Catalog.read(inputs / "gaia.csv")
    result = {}
    for frame in inventory():
        if frame.engineering != engineering:
            continue
        receipt, cells = read_measurement(tables, frame)
        if not cells:
            result[frame.name] = {}
            continue
        with tempfile.NamedTemporaryFile(dir=inputs, suffix=".fits") as tmp:
            hashes = unpack(frame, inputs / "public" / frame.filename, tmp)
            require(all(receipt[k] == v for k, v in hashes.items()), "raw file drift")
            with fits.open(tmp.name, mode="readonly", memmap=True) as hdus:
                result[frame.name] = verify_frame(
                    hdus, receipt, cells, catalog, library
                )
    return result


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    cli.add_argument("tables", type=Path)
    cli.add_argument("phase", choices=("engineering", "later"))
    cli.add_argument("out", type=Path)
    args = cli.parse_args()
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        output = encoded(run(args.inputs, args.tables, args.phase == "engineering"))
    with args.out.open("xb") as stream:
        stream.write(output)
    print(args.phase, hashlib.sha256(output).hexdigest())


if __name__ == "__main__":
    main()
