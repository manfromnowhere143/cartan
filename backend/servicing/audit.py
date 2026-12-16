"""Optional cross-checks against the raw Gaia queries and the two CRDS files."""

import argparse
import json
from pathlib import Path

import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.io import fits
from astropy.time import Time
from astropy.utils import data, iers
from astropy.wcs import WCS

from backend.calibration.extract import SOURCES
from backend.exposures.projection import propagate
from backend.exposures.sample import encoded, pinned, require

from .compare import static_maps
from .records import read
from .sample import ROOT, inventory
from .sky import Field, jacobian


def raw_maps(crds):
    models = {}
    for name in ("pre", "post"):
        file, expected = SOURCES[name]
        with fits.HDUList.fromstring(pinned(crds / file, expected)) as hdus:
            for chip in (1, 2):
                r = hdus[1].data[441 + chip]
                require(
                    (r["DETCHIP"], r["FILTER1"], r["FILTER2"], r["DIRECTION"])
                    == (chip, "F606W", "CLEAR2L", "FORWARD"),
                    "wrong CRDS row",
                )
                coeff = np.zeros((2, 6, 6))
                for channel, axis in enumerate("XY"):
                    for n in range(1, 6):
                        for k in range(n + 1):
                            coeff[channel, k, n - k] = r[f"C{axis}{n}{k}"] / r["SCALE"]
                models[name, chip] = (coeff, np.array([r["XREF"], r["YREF"]]))
    return models


def check_catalogue(field, center, mjd):
    """Differentiate the full direction calculation, including rotation of the basis."""
    t = Time(mjd, format="mjd", scale="utc")
    epoch = t.tcb.jyear
    earth = get_body_barycentric("earth", t, ephemeris="builtin").xyz.to_value("au")
    wcs = WCS(naxis=2)
    wcs.wcs.crpix = [1, 1]
    wcs.wcs.crval = np.asarray(center, dtype=float)
    wcs.wcs.ctype = ["RA---TAN", "DEC--TAN"]
    wcs.wcs.cdelt = [1 / 3600000, 1 / 3600000]

    def at(values):
        return wcs.wcs_world2pix(propagate(values, epoch, earth), 0)

    x = field.catalog.astrometry
    delta = []
    for j in (0, 1, 5, 3, 4):
        step = np.zeros_like(x)
        step[:, j] = 1
        if j < 2:
            step[:, j] /= 3600000
        if j == 0:
            step[:, j] /= np.cos(np.deg2rad(x[:, 1]))
        delta.append((at(x + step) - at(x - step)) / 2)
    numerical = np.stack(delta, axis=2)
    mismatch = np.abs(numerical - jacobian(x, field.axes, epoch, earth))
    cov = numerical @ field.cov @ numerical.transpose(0, 2, 1)
    return at(x), np.sqrt(cov.diagonal(axis1=1, axis2=2)), mismatch.max(axis=(0, 1))


def predictions(position, sky, refs, checks):
    # Independent centred two-column solution with the intercept eliminated.
    x = position - position[refs].mean(axis=0)
    mean = sky[refs].mean(axis=0)
    fit = np.linalg.lstsq(x[refs], sky[refs] - mean, rcond=None)
    require(fit[2] == 2, "independent affine rank")
    return float(np.abs(x[checks] @ fit[0] + mean - sky[checks]).max())


def verify(raw, crds, study):
    models = raw_maps(crds)
    frames, catalogs = inventory()
    images = json.loads((study / "images.json").read_bytes())
    count = {"frames": 0, "positions": 0, "fits": 0, "reversals": 0}
    maxima = {
        "plane_mas": 0.0,
        "sigma_mas": 0.0,
        "polynomial_px": 0.0,
        "score_mas": 0.0,
        "witness_mas": 0.0,
    }
    derivatives = np.zeros(5)
    for frame, image in zip(frames, images, strict=True):
        require(image["name"] == frame.name, "score order")
        catalog = catalogs[frame.field]
        receipt, cells = read(study / "measurements", frame, catalog)
        if receipt is None:
            require(image["state"] == "missing", "missing raw data")
            continue
        count["frames"] += 1
        field = Field.read(raw, frame.field, catalog)
        h = receipt["headers"]
        sky, sigma, diff = check_catalogue(
            field, catalog["center"], (h["EXPSTART"] + h["EXPEND"]) / 2
        )
        derivatives = np.maximum(derivatives, diff)
        for chip, z in cells.items():
            if not len(z.ids):
                continue
            count["positions"] += len(z.ids)
            ids = field.catalog.ids
            source = np.searchsorted(ids, z.ids)
            require(np.array_equal(ids[source], z.ids), "catalogue identity")
            maxima["plane_mas"] = max(
                maxima["plane_mas"], float(np.abs(sky[source] - z.sky).max())
            )
            maxima["sigma_mas"] = max(
                maxima["sigma_mas"], float(np.abs(sigma[source] - z.sigma).max())
            )
            report = image["chips"][str(chip)]
            for era, pos in static_maps(chip, z.pixel).items():
                coeff, origin = models[era, chip]
                dx, dy = (z.pixel + 1 - origin).T
                alternate = np.column_stack(
                    [np.polynomial.polynomial.polyval2d(dx, dy, c) for c in coeff]
                )
                maxima["polynomial_px"] = max(
                    maxima["polynomial_px"], float(np.abs(alternate - pos).max())
                )
                if "scores_mas" not in report:
                    continue
                count["fits"] += 1
                refs, checks = z.references, z.checks
                baseline = predictions(alternate, z.sky, refs, checks)
                error = abs(baseline - report["scores_mas"][era]["max"])
                maxima["score_mas"] = max(maxima["score_mas"], error)
                r = report["catalogue"]
                if r["state"] == "reversed":
                    if era == "pre":
                        count["reversals"] += 1
                    q = np.array(r["scaled_perturbation"])
                    require(float(np.max(np.abs(q))) <= 1, "invalid perturbation")
                    values = z.sky.copy()
                    values[refs] += z.sigma[refs] * q[: refs.sum()]
                    values[checks] += z.sigma[checks] * q[refs.sum() :]
                    e = abs(
                        predictions(alternate, values, refs, checks)
                        - r["refit_mas"][era]
                    )
                    maxima["witness_mas"] = max(maxima["witness_mas"], e)
    return {
        "checks": count,
        "maximum_absolute_differences": maxima,
        "jacobian_columns_mas_per_unit": derivatives.tolist(),
    }


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("raw", type=Path)
    p.add_argument("crds", type=Path)
    p.add_argument("--study", type=Path, default=ROOT)
    args = p.parse_args()
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        print(encoded(verify(args.raw, args.crds, args.study)).decode("ascii"), end="")
