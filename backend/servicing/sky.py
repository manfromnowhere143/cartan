"""Propagate the measured catalogue and its five-parameter formal covariance."""

import csv
import io
from dataclasses import dataclass
from itertools import combinations

import numpy as np
from astropy.coordinates import get_body_barycentric
from astropy.time import Time

from backend.exposures.projection import MAS, Catalog
from backend.exposures.sample import pinned, require, scoring

PARAMS = ("ra", "dec", "parallax", "pmra", "pmdec")
CORR = tuple(f"{a}_{b}_corr" for a, b in combinations(PARAMS, 2))


def triad(degrees):
    ra, dec = np.deg2rad(degrees).T
    ca, sa, cd, sd = np.cos(ra), np.sin(ra), np.cos(dec), np.sin(dec)
    return (
        np.column_stack([-sa, ca, np.zeros_like(ra)]),
        np.column_stack([-ca * sd, -sa * sd, cd]),
        np.column_stack([ca * cd, sa * cd, sd]),
    )


def basis(center):
    return np.vstack(triad(np.asarray(center, float).reshape(1, 2)))


def plane(degrees, axes):
    vec = triad(degrees)[2] @ axes.T
    require((vec[:, 2] > 0.99).all(), "direction outside tangent field")
    return vec[:, :2] / (vec[:, 2:] * MAS)


def covariance(errors, corr):
    n = len(errors)
    require(errors.shape == (n, 5) and corr.shape == (n, 10), "bad uncertainty shape")
    require((errors > 0).all() and (np.abs(corr) <= 1).all(), "invalid uncertainty")
    matrix = np.tile(np.eye(5), (n, 1, 1))
    i, j = np.triu_indices(5, 1)
    matrix[:, i, j] = matrix[:, j, i] = corr
    require((np.linalg.eigvalsh(matrix)[:, 0] >= -1e-7).all(), "indefinite correlation")
    return errors[:, :, None] * matrix * errors[:, None, :]


def jacobian(values, axes, epoch, earth):
    """Rows east/north in mas, columns α*, δ, parallax, μα*, μδ.

    The local triad is held fixed for differential motion. The ratio defining
    the gnomonic map cancels the normalization of the propagated vector.
    """
    east, north, radial = triad(values[:, :2])
    dt = (epoch - values[:, 2])[:, None]
    parallactic = (radial @ earth)[:, None] * radial - earth
    v = radial + MAS * (
        dt * (east * values[:, 3:4] + north * values[:, 4:5])
        + parallactic * values[:, 5:]
    )
    ray = v @ axes.T
    denom = ray[:, 2:]
    require((denom > 0.99).all(), "source outside field")
    gradient = (axes[:2] - (ray[:, :2] / denom)[:, :, None] * axes[2]) / denom[
        :, :, None
    ]
    terms = np.stack((east, north, parallactic, dt * east, dt * north), axis=-1)
    return gradient @ terms


@dataclass(frozen=True)
class Field:
    catalog: Catalog
    axes: np.ndarray
    cov: np.ndarray

    @classmethod
    def read(cls, root, name, meta):
        raw = pinned(root / (name + ".csv"), meta["sha256"])
        rows = list(csv.DictReader(io.StringIO(raw.decode("ascii"))))
        ids = np.array([int(r["source_id"]) for r in rows], dtype=np.int64)
        require(
            len(rows) == meta["count"] and (np.diff(ids) > 0).all(),
            "Gaia count or order",
        )

        def table(cols):
            return np.array([[float(r[k] or "nan") for k in cols] for r in rows])

        x = table(("ra", "dec", "ref_epoch", "pmra", "pmdec", "parallax"))
        errors = table(tuple(p + "_error" for p in PARAMS))
        corr = table(CORR)
        valid = np.array([r["duplicated_source"] == "false" for r in rows])
        valid &= np.isfinite(np.column_stack((x, errors, corr))).all(axis=1)
        ids = ids[valid]
        require(
            len(ids) and (x[valid, 2] == 2016.0).all(), "unexpected reference epoch"
        )
        catalog = Catalog(
            ids,
            x[valid],
            np.array([scoring(int(i)) for i in ids]),
            len(rows) - len(ids),
        )
        return cls(
            catalog, basis(meta["center"]), covariance(errors[valid], corr[valid])
        )

    def at(self, mjd):
        t = Time(mjd, format="mjd", scale="utc")
        earth = get_body_barycentric("earth", t, ephemeris="builtin").xyz.to_value("au")
        sky = self.catalog.sky_at(mjd)
        jac = jacobian(self.catalog.astrometry, self.axes, t.tcb.jyear, earth)
        cov = jac @ self.cov @ jac.transpose(0, 2, 1)
        sigma = np.sqrt(cov.diagonal(axis1=1, axis2=2))
        require(
            (sigma > 0).all() and np.isfinite(cov).all(), "invalid propagated errors"
        )
        rho = cov[:, 0, 1] / sigma.prod(axis=1)
        return sky, np.column_stack((sigma, rho))
