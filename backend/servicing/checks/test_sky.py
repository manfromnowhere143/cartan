import unittest

import numpy as np

from backend.exposures.photometry import Image
from backend.exposures.projection import propagate
from backend.servicing.association import associate, consensus
from backend.servicing.sky import basis, covariance, jacobian, plane


class Astrometry(unittest.TestCase):
    def test_tangent_plane_wrap_and_rotation(self):
        axes = basis([0, -82])
        y = plane(
            np.array([[359.99999, -82], [0.00001, -82], [0.0, -82.0 + 1 / 3600]]), axes
        )
        self.assertAlmostEqual(y[2, 1], 1000.0, places=5)
        self.assertAlmostEqual(y[0, 0], -36 * np.cos(np.deg2rad(82)), places=6)
        self.assertAlmostEqual(y[0, 0], -y[1, 0], places=6)
        with self.assertRaises(ValueError):
            plane(np.array([[180, 82]]), axes)

    def test_covariance_order(self):
        corr = np.zeros((1, 10))
        corr[0, 2] = 0.4
        corr[0, 9] = -0.5
        cov = covariance(np.array([[1.0, 2.0, 3.0, 4.0, 5.0]]), corr)[0]
        self.assertAlmostEqual(cov[0, 3], 1.6)
        self.assertEqual(cov[3, 4], -10.0)
        self.assertTrue(np.array_equal(cov, cov.T))
        corr[0, :3] = 1
        with self.assertRaises(ValueError):
            covariance(np.ones((1, 5)), corr)

    def test_linearization_at_high_declination_and_negative_parallax(self):
        values = np.array([[224.89, -82.2, 2016.0, 5.0, -8.0, -0.7]])
        earth = np.array([0.3, -0.5, 0.6])
        axes = basis([225, -82.21])
        jac = jacobian(values, axes, 2009.2, earth)
        for axis, col in enumerate((0, 1, 5, 3, 4)):
            delta = np.zeros_like(values)
            delta[0, col] = 1.0
            if col < 2:
                delta[0, col] /= 3600000
            if col == 0:
                delta[0, col] /= np.cos(np.deg2rad(values[0, 1]))

            def position(sign):
                return plane(propagate(values + sign * delta, 2009.2, earth), axes)

            np.testing.assert_allclose(
                (position(1) - position(-1)) / 2, jac[:, :, axis], atol=4e-6, rtol=0
            )

    def test_motion_sign_and_year(self):
        values = np.array([[0.0, 0.0, 2016.0, 0.0, 0.0, 0.0]])
        jac = jacobian(values, basis([0.0, 0.0]), 2009.0, np.array([0.0, 1.0, 0.0]))
        np.testing.assert_allclose(
            jac[0], [[1.0, 0.0, -1.0, -7.0, 0.0], [0.0, 1.0, 0.0, 0.0, -7.0]]
        )


class Associations(unittest.TestCase):
    def test_support_is_per_star(self):
        rows = np.zeros((19, 2))
        candidates = [(i, np.array([[25, 25], [25, 27]])) for i in range(19)]
        shift, info = consensus(rows, candidates)
        self.assertIsNone(shift)
        self.assertEqual(info["support"], 19)

    def test_competing_modes(self):
        rows = np.zeros((32, 2))
        candidates = [(i, np.array([[25, -15], [-10, -10]])) for i in range(len(rows))]
        shift, info = consensus(rows, candidates)
        self.assertIsNone(shift)
        self.assertEqual(info["runner_up"], 32)

    def test_initial_and_wide_recovery(self):
        x, y = np.meshgrid(50 + np.arange(6) * 90, 50 + np.arange(4) * 90)
        points = np.column_stack((x.ravel(), y.ravel()))
        for dx, dy, search in ((2, 1, 8), (-15, 20, 40)):
            data = np.zeros((400, 600))
            data[y + dy, x + dx] = 100.0
            dq = np.zeros_like(data, dtype=int)
            image = Image(data, np.ones_like(data), dq, 1)
            shift, info = associate(image, points + 0.125)
            self.assertEqual(info["search_px"], search)
            np.testing.assert_allclose(shift, [dx - 0.125, dy - 0.125])
            dq[:] = 1
            self.assertIsNone(associate(image, points)[0])

    def test_uninformative_zero_image(self):
        zero = np.zeros((200, 200))
        shift, info = associate(
            Image(zero, zero, zero, 1), np.array([[20, 23], [183, 183]])
        )
        self.assertIsNone(shift)
        self.assertEqual(info["support"], 0)
