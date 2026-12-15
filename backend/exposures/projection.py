"""Propagate the fixed Gaia sample and recover the pre-alignment detector coordinates."""

import csv
import io
import string
from dataclasses import dataclass

import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from astropy.wcs import WCS, NoConvergence
from scipy.spatial import cKDTree

from .sample import GAIA_HASH, pinned, require, scoring

LIMITS = np.array([4095, 2047])
MAS = np.deg2rad(1 / 3_600_000)


@dataclass(frozen=True)
class Catalog:
    ids: np.ndarray
    astrometry: np.ndarray
    held: np.ndarray
    excluded: int

    @classmethod
    def read(cls, path):
        rows = list(
            csv.DictReader(io.StringIO(pinned(path, GAIA_HASH).decode("ascii")))
        )
        ids = np.array([int(r["source_id"]) for r in rows], dtype=np.int64)
        require(len(ids) == len(np.unique(ids)) == 15246, "incomplete Gaia sample")
        cols = ("ra", "dec", "ref_epoch", "pmra", "pmdec", "parallax")
        values = np.array([[float(r[k] or "nan") for k in cols] for r in rows])
        valid = np.array([r["duplicated_source"] == "false" for r in rows])
        valid &= np.isfinite(values).all(axis=1)
        ids = ids[valid]
        return cls(
            ids,
            values[valid],
            np.array([scoring(int(i)) for i in ids]),
            len(rows) - len(ids),
        )

    def sky_at(self, mjd):
        time = Time(mjd, format="mjd", scale="utc")
        earth = get_body_barycentric("earth", time, ephemeris="builtin").xyz.to_value(
            "au"
        )
        return propagate(self.astrometry, time.tcb.jyear, earth)


def propagate(astrometry, epoch, earth):
    ra, dec, ref, east, north, parallax = astrometry.T
    a, d = np.deg2rad([ra, dec])
    ca, sa, cd, sd = np.cos(a), np.sin(a), np.cos(d), np.sin(d)
    n = np.column_stack([ca * cd, sa * cd, sd])
    e = np.column_stack([-sa, ca, np.zeros_like(a)])
    b = np.column_stack([-ca * sd, -sa * sd, cd])
    tangent = east[:, None] * e + north[:, None] * b
    projected = earth - (n @ earth)[:, None] * n
    observed = n + MAS * (
        (epoch - ref)[:, None] * tangent - parallax[:, None] * projected
    )
    observed /= np.linalg.norm(observed, axis=1)[:, None]
    x, y, z = observed.T
    return np.rad2deg(
        np.column_stack([np.arctan2(y, x) % (2 * np.pi), np.arctan2(z, np.hypot(x, y))])
    )


def solutions(hdus, version):
    header = hdus["SCI", version].header
    stem = hdus[0].header["IDCTAB"].split("$")[-1].removesuffix("_idc.fits")
    name = "IDC_" + stem
    keys = [
        k for k in ("", *string.ascii_uppercase) if header.get("WCSNAME" + k) == name
    ]
    require(len(keys) == 1, "missing or ambiguous unaligned WCS")
    key = keys[0]

    def read(suffix):
        w = WCS(header, hdus, key=suffix or " ", relax=True, fix=False)
        require(w.wcs.name == header["WCSNAME" + suffix], "wrong solution selected")
        require(
            list(w.wcs.ctype) == ["RA---TAN-SIP", "DEC--TAN-SIP"], "unexpected axes"
        )
        require(
            all(
                x is not None for x in (w.sip, w.det2im1, w.det2im2, w.cpdis1, w.cpdis2)
            ),
            "distortion terms missing",
        )
        require(np.array_equal(w.sip.crpix, w.wcs.crpix), "SIP reference mismatch")
        return w

    return read(key), read(""), key


def angular_mas(a, b):
    """Great-circle distance in mas for nearby sky positions, including wraparound."""
    dra, ddec = np.deg2rad(a - b).T
    c = np.cos(np.deg2rad(a[:, 1])) * np.cos(np.deg2rad(b[:, 1]))
    h = np.sin(ddec / 2) ** 2 + c * np.sin(dra / 2) ** 2
    return 2 * np.arcsin(np.sqrt(np.clip(h, 0, 1))) / MAS


def project(wcs, sky):
    if not len(sky):
        return np.empty((0, 2)), np.empty(0)
    try:
        pos = wcs.all_world2pix(
            sky, 0, tolerance=1e-7, maxiter=50, detect_divergence=True
        )
    except NoConvergence as exc:
        pos = exc.best_solution.copy()
        require(
            exc.divergent is not None or exc.slow_conv is not None,
            "unlocalized inverse failure",
        )
        for bad in (exc.divergent, exc.slow_conv):
            if bad is not None:
                pos[bad] = np.nan
    error = np.full(len(sky), np.inf)
    good = np.isfinite(pos).all(axis=1)
    if good.any():
        error[good] = angular_mas(wcs.all_pix2world(pos[good], 0), sky[good])
    return pos, error


def on_chip(points, margin=14):
    return ((points >= margin) & (points <= LIMITS - margin)).all(axis=-1)


def candidates(catalog, sky, wcs):
    guard = on_chip(wcs.wcs_world2pix(sky, 0), -400)
    index = np.flatnonzero(guard)
    pos, error = project(wcs, sky[index])
    good = error <= 0.01
    index, pos = index[good], pos[good]
    distances = cKDTree(pos).query(pos, k=2, workers=1)[0][:, 1]
    inside = on_chip(pos)
    keep = inside & (distances >= 10)
    counts = {
        "catalog_excluded": catalog.excluded,
        "outside_linear_guard": int((~guard).sum()),
        "failed_inverse_or_round_trip": int((~good).sum()),
        "outside_margin": int((~inside).sum()),
        "not_isolated": int((inside & ~keep).sum()),
        "eligible": int(keep.sum()),
    }
    require(
        sum(counts.values()) == len(catalog.ids) + catalog.excluded,
        "candidate accounting",
    )
    require(keep.any(), "no eligible sources")
    counts["max_round_trip_mas"] = float(error[good][keep].max())
    return index[keep], pos[keep], counts
