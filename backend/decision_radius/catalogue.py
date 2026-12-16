"""One error vector per Gaia source. All appearances share the same epoch state."""

import csv
import gzip
import json
from dataclasses import dataclass, replace
from pathlib import Path
from tempfile import TemporaryDirectory

import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time
from scipy.spatial.distance import pdist, squareform

from backend.exposures.sample import pinned, require
from backend.servicing.records import manifest
from backend.servicing.sample import ROOT, inventory
from backend.servicing.sky import Field, jacobian, triad

STUDY = ROOT.parent / "decision-radius"
TABLES = ROOT / "measurements"
PROTOCOL = "73b7d035da94bd8ff5844dd75ad59ee46c007e8e44a35fc0ab5dcaaa9ca73816"
IMAGES = "d45b0b60409fce6e4ab528d31a9898afde7d7e8b29fd1f1b17d600b7780e2f37"
MANIFEST = "93bc6772ae3bcb278288c3192c2850f9c459035bf1dfd4796e5f2799241f3b23"


def inputs():
    frames, catalogs = inventory()
    pinned(STUDY / "PROTOCOL.md", PROTOCOL)
    expected = json.loads(pinned(TABLES / "manifest.json", MANIFEST))
    require(manifest(TABLES, frames) == expected, "changed measurements")
    images = json.loads(pinned(ROOT / "images.json", IMAGES))
    require([f.name for f in frames] == [i["name"] for i in images], "order")
    return frames, catalogs, images


def kernels(coords, magnitude):
    """Vasiliev & Baumgardt (2021), equations 1 and 2, in mas and years."""
    chord = squareform(pdist(triad(coords)[2]))
    t = np.rad2deg(2 * np.arcsin(chord / 2))
    small = 1 / (1 + t / 0.3)
    g = np.maximum(np.minimum.outer(magnitude, magnitude) - 17, 1)
    par = 1e-6 * (50 * small + 70 * np.exp(-t / 30 - (t / 50) ** 2)) * g
    pm = 1e-6 * (400 * small + 300 * np.exp(-t / 12))
    for block in (par, pm):
        np.linalg.cholesky(block)
    return par, pm, pm


@dataclass
class Population:
    field: Field
    spatial: tuple

    @classmethod
    def load(cls, name, meta):
        # The original reader verifies the uncompressed, byte-pinned TAP result.
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / (name + ".csv")
            with gzip.open(STUDY / "gaia" / (name + ".csv.gz"), "rb") as src:
                path.write_bytes(src.read(1_000_000))
            field = Field.read(Path(tmp), name, meta)
            with path.open() as f:
                g = {
                    int(r["source_id"]): float(r["phot_g_mean_mag"])
                    for r in csv.DictReader(f)
                }
        np.linalg.cholesky(field.cov)
        c = field.catalog
        mag = np.array([g[i] for i in c.ids])
        return cls(field, kernels(c.astrometry[:, :2], mag))

    def indices(self, ids):
        all_ids = self.field.catalog.ids
        ix = np.searchsorted(all_ids, ids)
        require(
            len(np.unique(ids)) == len(ids)
            and np.all(ix < len(all_ids))
            and np.array_equal(all_ids[ix], ids),
            "unknown or repeated ID",
        )
        return ix

    def differential(self, ix, mjd):
        t = Time(mjd, format="mjd", scale="utc")
        earth = get_body_barycentric("earth", t, ephemeris="builtin").xyz.to_value("au")
        return jacobian(
            self.field.catalog.astrometry[ix], self.field.axes, t.tcb.jyear, earth
        )

    def sky_cov(self, ix, j, *, scale=1.0, spatial=True):
        n = len(ix)
        cov = np.zeros((n, 2, n, 2))
        diag = np.arange(n)
        cov[diag, :, diag, :] = scale**2 * (
            j @ self.field.cov[ix] @ j.transpose(0, 2, 1)
        )
        if spatial:
            for k, kernel in enumerate(self.spatial, 2):
                cov += np.einsum(
                    "ia,ij,jb->iajb", j[:, :, k], kernel[np.ix_(ix, ix)], j[:, :, k]
                )
        result = cov.reshape(2 * n, 2 * n)
        return (result + result.T) / 2

    def action(self, direction):
        """K u without building a dense 5N × 5N matrix."""
        step = np.einsum("ijk,ik->ij", self.field.cov, direction)
        for k, kernel in enumerate(self.spatial, 2):
            step[:, k] += kernel @ direction[:, k]
        return step

    def moved(self, offset):
        c = self.field.catalog
        a = c.astrometry.copy()
        require(
            offset.shape == (len(a), 5) and np.isfinite(offset).all(), "epoch offsets"
        )
        a[:, 0] += offset[:, 0] / (3_600_000 * np.cos(np.deg2rad(a[:, 1])))
        a[:, 1] += offset[:, 1] / 3_600_000
        a[:, [5, 3, 4]] += offset[:, 2:]
        return replace(self.field, catalog=replace(c, astrometry=a))
