import unittest
from unittest.mock import patch

import numpy as np

from backend.servicing.stress import Affine, compare, dual_upper, signed_rows


def single(nominal, weights=(1.0,)):
    return Affine(np.array([[nominal, 0.0]]), np.array([weights]))


class SharedPerturbations(unittest.TestCase):
    def test_common_reference_and_target_cancel(self):
        # A one-mas gap does not close under the same 1.5 mas shift in
        # both predictions. Independent perturbations would falsely flip it.
        result = compare(single(10), single(11), np.array([[1.5, 0], [0, 0]]))
        self.assertEqual(result["state"], "stable")
        self.assertEqual(result["nominal_winner"], "pre")
        np.testing.assert_allclose(result["effect_interval_mas"], [1, 1])

    def test_opposing_predictions_can_cross(self):
        s = np.array([[0, 0], [1.0, 0]])
        r = compare(single(-2), single(1), s)
        self.assertEqual(r["state"], "reversed")
        self.assertEqual(r["nominal_winner"], "post")
        q = np.array(r["scaled_perturbation"])
        self.assertTrue((np.abs(q) <= 1).all())
        e = (q * s)[1, 0]
        self.assertGreater(abs(1 - e), abs(-2 - e))
        self.assertAlmostEqual(r["lower_mas"], 1.0, places=7)

    def test_reference_change_alone_can_reverse(self):
        s = np.array([[2.0, 0], [2, 0], [0, 0]])
        r = compare(single(0.8, (1.0, 0.0)), single(1.1, (0.0, 1.0)), s)
        self.assertEqual(r["state"], "reversed")

    def test_new_largest_star_can_take_over(self):
        # Running only the nominal maximum through the uncertainty test
        # would overlook the switch to the second check star.
        pre = Affine(np.array([[4.0, 0], [-3.0, 0]]), np.ones((2, 1)))
        post = Affine(np.array([[5.0, 0], [1.0, 0]]), np.ones((2, 1)))
        sigma = np.array([[0.0, 0], [0, 0], [3, 0]])
        result = compare(pre, post, sigma)
        self.assertEqual(result["state"], "reversed")
        self.assertAlmostEqual(result["lower_mas"], 1.0)

    def test_zero_radius_and_ties(self):
        s = np.zeros((2, 2))
        self.assertEqual(compare(single(1), single(-1), s)["state"], "tie")
        self.assertEqual(compare(single(1), single(1 + 0.5e-6), s)["state"], "tie")
        r = compare(single(2), single(4), s)
        self.assertEqual(r["solved"], 0)
        self.assertAlmostEqual(r["upper_mas"], -2)

    def test_exact_contact_and_no_solver_are_unresolved(self):
        s = np.array([[0.0, 0], [0.5, 0]])
        self.assertEqual(compare(single(-2), single(1), s)["state"], "unresolved")
        with patch("backend.servicing.stress.optimize_row", return_value=None):
            r = compare(single(-2), single(1), s * 3)
        self.assertEqual(r["state"], "unresolved")
        self.assertGreater(r["failed"], 0)

    def test_coordinates_not_interchanged(self):
        f = Affine(
            np.array([[3.0, -2.0], [7.0, 5.0]]), np.array([[0.3, 0.7], [-0.2, 1.2]])
        )
        sigma = np.arange(1, 9).reshape(4, 2)
        q = np.arange(-4, 4).reshape(4, 2) / 4
        y, m = signed_rows(f, sigma)
        delta = q * sigma
        shifted = f.error + f.weights @ delta[:2] - delta[2:]
        np.testing.assert_allclose(
            y + m @ q.ravel(), np.r_[shifted.ravel(), -shifted.ravel()]
        )

    def test_convex_upper_with_imperfect_multipliers(self):
        b = np.array([1.0, 3.0])
        rows = np.array([[5.0, 0.0], [-1.0, 2.0]])
        upper = dual_upper(4.0, np.array([1.0, 0.0]), b, rows, np.array([2.0, 4.0]))
        for x in np.linspace(-1, 1, 21):
            for y in (-1.0, 0.0, 1.0):
                self.assertLessEqual(4 + x - max(b + rows @ [x, y]), upper + 1e-12)
        with self.assertRaises(ValueError):
            dual_upper(4.0, np.ones(2), b, rows, np.array([-1.0, 0.0]))

    def test_exact_one_dimensional_breakpoints(self):
        # The maximum of a difference of piecewise-linear maxima on a
        # line occurs at an endpoint or a crossing within either envelope.
        rng = np.random.default_rng(19)
        for _ in range(30):
            models = [
                Affine(rng.normal(size=(3, 2)), rng.normal(size=(3, 2)))
                for _ in range(2)
            ]
            sigma = np.zeros((5, 2))
            sigma[0, 0] = 1.0
            groups = [
                (m.error[:, 0], m.weights[:, 0], abs(m.error[:, 1]).max())
                for m in models
            ]
            points = [-1.0, 1.0]
            for a, x, c in groups:
                intercept = np.r_[a, -a, c]
                slope = np.r_[x, -x, 0.0]
                for i in range(len(slope)):
                    for j in range(i):
                        if slope[i] != slope[j]:
                            t = (intercept[i] - intercept[j]) / (slope[j] - slope[i])
                            if -1 < t < 1:
                                points.append(t)

            def score(q):
                p, r = (max(np.abs(a + x * q).max(), c) for a, x, c in groups)
                return r - p

            r = compare(*models, sigma)
            low, high = r["effect_interval_mas"]
            values = [score(p) for p in points]
            self.assertGreaterEqual(min(values), low - 1e-8)
            self.assertLessEqual(max(values), high + 1e-8)
            optimum = max(values) if score(0) < 0 else -min(values)
            self.assertLessEqual(r["lower_mas"], optimum + 1e-8)
            self.assertGreaterEqual(r["upper_mas"], optimum - 1e-8)
            self.assertEqual(
                r["state"],
                "reversed"
                if optimum > 1e-6
                else "stable"
                if optimum < -1e-6
                else "unresolved",
            )

    def test_reject_invalid_pairs(self):
        with self.assertRaises(ValueError):
            compare(single(1), single(2, (0.0, 1.0)), np.ones((2, 2)))
        for bad in (np.nan, -1.0, np.inf):
            with self.assertRaises(ValueError):
                compare(single(1), single(2), np.array([[0.0, bad], [1.0, 1.0]]))
