"""Synthetic tests with known distances and adverse solver returns."""

from fractions import Fraction
import unittest
from unittest.mock import patch

import numpy as np

from backend.decision_radius.distance import Rows, certify, outward, weights
from backend.decision_radius.evidence import centered_bound
from backend.exposures.fit import solve
from backend.servicing.compare import plate


def model(b, g, d=1):
    return Rows(np.array(b, object), np.array(g, object), d)


class Geometry(unittest.TestCase):
    def bound(self, rows, truth):
        record = certify(rows)
        self.assertLessEqual(record["lower"], truth)
        self.assertGreaterEqual(record["upper"], truth)
        self.assertLess(record["upper"] - record["lower"], 1e-4)

    def test_nearest_face_need_not_have_worst_residual(self):
        self.bound(model([24, -15], [[1, 0], [0, 20]]), 0.5)

    def test_boundary_is_a_pass_with_zero_distance_to_failure(self):
        for b in (25, -25):
            r = model([b], [[1]])
            self.assertTrue(r.passes)
            self.bound(r, 0)

    def test_singular_mode_cannot_move_a_constant_row(self):
        self.assertEqual(certify(model([25], [[0]]))["state"], "invariant")
        self.bound(model([25, 20], [[0], [2]]), 2.5)

    def test_both_detectors_must_enter_together(self):
        rows = Rows.stack([model([28], [[1, 0]]), model([-58], [[0, 2]], 2)])
        self.bound(rows, 5)

    def test_one_shared_mode_may_never_enter(self):
        self.assertIsNone(certify(model([27, -27], [[1], [1]]))["upper"])

    def test_solver_failure_is_not_a_certificate(self):
        with patch(
            "backend.decision_radius.distance.entry_multipliers",
            return_value=np.array([0], object),
        ):
            trial = certify(model([26], [[1]]))
        self.assertEqual(trial["lower"], 0)
        self.assertIsNone(trial["upper"])

    def test_perfect_square_and_strict_outward_rounding(self):
        self.assertEqual(outward(Fraction(4), True), 2)
        self.assertEqual(outward(Fraction(2), True), 1.41421357)
        self.assertEqual(outward(Fraction(2), False), 1.41421356)

    def test_independent_strip_both_directions(self):
        # At |x| = 2 the smallest |2x+y| in a radius-three ball is 4-sqrt(5).
        for b in (23, 27):
            record = centered_bound(
                model([b], [[1, 0]]), np.array([2 * 10**10, 10**10], object), 0
            )
            self.assertLess(record["safe_below_mas"], 4 - np.sqrt(5))
            self.assertGreater(record["ambiguous_by_mas"], 4 - np.sqrt(5))

    def test_rank_and_condition_are_separate(self):
        p = np.arange(20)
        with self.assertRaises(ValueError):
            weights(np.column_stack([p, p]).astype(object), np.array([[1, 0]], object))
        rank, left = solve(np.column_stack([np.ones(20), p, p + np.sin(p) * 1e-7]))
        self.assertEqual(rank, 3)
        self.assertIsNone(left)

    def test_exact_weights_and_large_origins(self):
        r = np.array([[0, 0], [2, 0], [0, 2]], object) + 10**16
        w, d = weights(r, np.array([[2, 2]], object) + 10**16)
        self.assertEqual(w.tolist(), [[-d, d, d]])

    def test_common_shift_and_linear_drift_cancel(self):
        pos = np.random.default_rng(21).normal(size=(30, 2))
        refs = np.arange(30) < 20
        y = pos**2
        transform = pos @ np.array([[3, -5], [7, 2]]) + [140, -90]
        old = plate(pos, y, refs, ~refs)
        new = plate(pos, y + transform, refs, ~refs)
        np.testing.assert_allclose(old.error, new.error, atol=1e-11, rtol=0)
