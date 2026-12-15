"""Synthetic geometry, photometry and corruption checks. No archive required."""

import gzip
import io
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import numpy as np
from astropy import units as u
from astropy.coordinates import SkyCoord
from astropy.time import Time
from scipy.interpolate import RectBivariateSpline

from backend.exposures.extract import unpack
from backend.exposures.photometry import (
    Core,
    Image,
    Library,
    coarse,
    fit_core,
    measure,
    peak_core,
)
from backend.exposures.projection import angular_mas, propagate
from backend.exposures.sample import Frame


def gaussian(row, col, *, drow=0, dcol=0):
    r = np.exp(-0.5 * ((row / 0.82) ** 2 + (col / 1.01) ** 2)) / 5.21
    if drow:
        return -row * r / 0.82**2
    if dcol:
        return -col * r / 1.01**2
    return r


class ProjectionTests(unittest.TestCase):
    def test_motion_against_space_motion(self):
        ra, dec, pmra, pmdec = 5.81, -72.2, 19.0, -23.0
        predicted = propagate(
            np.array([[ra, dec, 2016, pmra, pmdec, 0.0]]), 2025, np.zeros(3)
        )
        source = SkyCoord(
            ra=ra * u.deg,
            dec=dec * u.deg,
            pm_ra_cosdec=pmra * u.mas / u.yr,
            pm_dec=pmdec * u.mas / u.yr,
            distance=100 * u.pc,
            radial_velocity=0 * u.km / u.s,
            obstime=Time(2016, format="jyear", scale="tcb"),
        )
        other = source.apply_space_motion(
            new_obstime=Time(2025, format="jyear", scale="tcb")
        )
        self.assertLess(
            angular_mas(predicted, np.array([[other.ra.deg, other.dec.deg]]))[0], 1e-4
        )

    def test_parallax_sign_and_wraparound(self):
        values = np.array([[0.0, 0.0, 2016.0, 0.0, 0.0, k] for k in (10.0, -10.0)])
        sky = propagate(values, 2016, np.array([0.0, 1.0, 0.0]))
        self.assertGreater(sky[0, 0], 359.99)
        self.assertLess(sky[1, 0], 0.01)
        self.assertAlmostEqual(angular_mas(sky[:1], sky[1:])[0], 20.0, places=5)

    def test_incomplete_expansion(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "a.gz"
            path.write_bytes(gzip.compress(b"sample"))
            for length in (5, 7):
                with self.assertRaisesRegex(ValueError, "(oversized|truncated) FITS"):
                    unpack(Frame("a", "t", 0, length, "b", True), path, io.BytesIO())


class PhotometryTests(unittest.TestCase):
    def setUp(self):
        yy, xx = np.mgrid[:80, :90]
        image = 40.0 + 4200 * gaussian(yy - 40.34, xx - 52.22)
        self.image = Image(image, np.sqrt(image), np.zeros_like(image, dtype=int), 1)

    def test_subpixel_recovery_and_no_pull_to_prediction(self):
        for prediction in ((52.3, 40.2), (51.0, 42.0), (53.0, 39.0)):
            core = peak_core(self.image, prediction)
            self.assertIsInstance(core, Core)
            x, y, q = fit_core(core, gaussian)
            np.testing.assert_allclose([x, y], [52.22, 40.34], rtol=0, atol=1e-8)
            self.assertLess(q, 1e-9)

    def test_invalid_core_and_blend(self):
        xy = (52.0, 40.0)
        self.image.dq[41, 54] = 16
        self.assertEqual(peak_core(self.image, xy), "flagged")
        self.image.dq[:] = 0
        self.image.error[41, 54] = 0
        self.assertEqual(peak_core(self.image, xy), "invalid")
        self.image.error[41, 54] = 10
        self.image.data[40, 55] = 500
        self.assertEqual(peak_core(self.image, xy), "competing")

    def test_distorted_shape(self):
        core = peak_core(self.image, (52.0, 40.0))
        core.flux[4] += 3000.0
        self.assertIn(fit_core(core, gaussian), ("shape", "fit"))

    def test_association_support(self):
        yy, xx = np.mgrid[:6, :6]
        pos = np.column_stack((xx.ravel(), yy.ravel())) * 20 + 15
        image = np.full((130, 130), 15.0, dtype=float)
        x, y = pos.T
        image[y - 4, x + 1] = 3000.0
        view = Image(image, np.sqrt(image), np.zeros_like(image), 1)
        shift, n = coarse(view, pos + (0.2, 0.1))
        np.testing.assert_allclose(shift, [0.8, -4.1])
        self.assertEqual(n, 36)
        with self.assertRaisesRegex(ValueError, "20 coarse"):
            coarse(view, pos[:19])

    def test_displaced_uses_score_identities_only(self):
        with patch(
            "backend.exposures.photometry.Library.aperture", return_value=gaussian
        ):
            library = Library.__new__(Library)
            result, tally = measure(
                self.image,
                library,
                np.array([[27.0, 40.0], [27.0, 40.0], [52.0, 40.0]]),
                np.zeros(2),
                np.array([True, False, True]),
                displaced=True,
            )
            self.assertEqual([r[0] for r in result], [0])
            self.assertEqual(sum(tally["score"].values()), 2)
            self.assertEqual(tally["reference"], {})

    def test_chip_boundary_and_interpolation_axes(self):
        lib = Library.__new__(Library)
        lib.x = np.linspace(-1, 4095, 9)
        lib.y = np.linspace(-1, 2047, 5)
        nodes = np.linspace(-12.5, 12.5, 101)
        lib.planes = [
            RectBivariateSpline(
                nodes, nodes, i + nodes[:, None] * 2 + nodes[None, :] * 3
            )
            for i in range(90)
        ]
        self.assertEqual(lib.weights(2, -1, -1), [(0, 1)])
        self.assertEqual(lib.weights(1, 4095, 2047), [(89, 1)])
        with self.assertRaises(ValueError):
            lib.weights(3, 0, 0)
        psf = lib.aperture(1, 255, 255)
        self.assertAlmostEqual(psf([0.2], [0.3])[0], 45 + 5 + 0.4 + 0.9)
        self.assertAlmostEqual(psf([0.2], [0.3], dcol=1)[0], 3.0)
        self.assertAlmostEqual(psf([0.2], [0.3], drow=1)[0], 2.0)
