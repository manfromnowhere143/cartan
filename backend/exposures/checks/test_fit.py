"""Checks of the information boundary, geometry and decision thresholds."""

from fractions import Fraction
from itertools import product
import unittest

import numpy as np

from backend.calibration.fields import evaluate as exact
from backend.calibration.fields import fields
from backend.exposures.fit import (
    Stars,
    choose,
    compare,
    control,
    design,
    estimate,
    fits,
    metrics,
    solve,
)
from backend.exposures.replay import check, qr
from backend.exposures.report import direction
from backend.exposures.sample import scoring


def sample():
    grid = np.array(list(product((1 / 8, 1 / 2, 7 / 8), repeat=2)))
    targets = np.array(
        list(product(np.linspace(0.01, 0.99, 8), np.linspace(0.05, 0.95, 6)))
    )
    uv = np.vstack([grid, targets])
    reference = [i for i in range(1, 500) if not scoring(i)][:9]
    score = [i for i in range(1, 500) if scoring(i)][: len(targets)]
    response = np.column_stack(
        [uv[:, 0] ** 2 + uv[:, 1] - 0.25, 2 * uv[:, 0] * uv[:, 1] + 1]
    )
    return Stars(np.array(reference + score), uv, response, np.zeros_like(response))


class FitTests(unittest.TestCase):
    def test_control_against_exact_rationals(self):
        model, _ = fields()
        uv = np.array([[0.0, 0.0], [0.9375, 0.03125], [0.5, 0.75], [1.0, 1.0]])
        for chip in (1, 2):
            values = control(chip, uv)
            for i, p in enumerate(uv):
                for k, suffix in enumerate("XY"):
                    want = exact(model[str(chip) + suffix], tuple(map(Fraction, p)))
                    self.assertAlmostEqual(values[i, k], float(want), places=12)

    def test_known_quadratic_and_repeat(self):
        stars = sample()
        cell, first = compare(stars, 1)
        self.assertFalse(cell["incomplete"])
        for name in ("original_quadratic", "wider_quadratic", "all_quadratic"):
            self.assertLess(cell["scores"]["measured"][name]["maximum"], 1e-12)
        shifted = Stars(
            stars.ids, stars.uv, stars.offset + [3.0, -2.0], stars.delivered
        )
        second, _ = compare(shifted, 1, first)
        self.assertAlmostEqual(
            second["carried"]["measured"]["wider_quadratic"]["maximum"], 3.0
        )
        self.assertLess(
            second["scores"]["measured"]["wider_quadratic"]["maximum"], 1e-12
        )

    def test_hiding_identity_is_enforced_for_all_fits(self):
        stars = sample()
        before, _ = fits(stars, stars.offset)
        changed = stars.offset.copy()
        changed[stars.held] += 1e6
        after, _ = fits(stars, changed)
        for name in before:
            np.testing.assert_array_equal(before[name].terms, after[name].terms)
        out = compare(stars, 1)[0]
        check(compare(stars, 1, solver=qr)[0], out)

    def test_missing_corner_and_rank_loss(self):
        stars = sample()
        keep = np.arange(len(stars.ids)) != 0
        damaged = Stars(
            *(a[keep] for a in (stars.ids, stars.uv, stars.offset, stars.delivered))
        )
        self.assertEqual(choose(damaged, 1 / 8)[0], -1)
        values, layout = fits(damaged, damaged.offset)
        self.assertEqual(layout["original"]["quadratic_rank"], 6)
        self.assertIsNone(values["original_quadratic"])
        a = design(stars.uv[:6])
        self.assertEqual(solve(a), (5, None))
        self.assertEqual(qr(a), (5, None))
        self.assertEqual(solve(a[:0]), (0, None))
        self.assertEqual(solve(np.diag([1.0, 1e-7])), (2, None))

    def test_duplicates_and_out_of_domain(self):
        stars = sample()
        stars.ids[0] = stars.ids[1]
        with self.assertRaisesRegex(ValueError, "duplicate"):
            Stars(stars.ids, stars.uv, stars.offset, stars.delivered)
        with self.assertRaisesRegex(ValueError, "outside"):
            Stars(
                np.array([1]), np.array([[1.2, 0]]), np.zeros((1, 2)), np.zeros((1, 2))
            )

    def test_nearest_ties_and_edge_exclusion(self):
        xy = np.array([[0.01, 0.01], [0.125, 0.09375], [0.125, 0.15625]])
        ids = np.array([i for i in range(1, 50) if not scoring(i)][:3])[::-1]
        stars = Stars(ids, xy, np.zeros_like(xy), np.zeros_like(xy))
        self.assertEqual(choose(stars, 1 / 8)[0], 2)
        self.assertNotIn(0, choose(stars, 1 / 16))

    def test_outliers_and_common_bias(self):
        stars = sample()
        values = np.full_like(stars.offset, 3.0)
        x = design(stars.uv)
        values[4, 0] += 1000
        kwargs = dict(a=x, y=values, rows=stars.pool, ncol=3, targets=x[stars.held])
        _, ordinary = estimate(**kwargs)
        _, robust = estimate(**kwargs, robust=True)
        self.assertLess(robust.terms[0, 0], ordinary.terms[0, 0])
        self.assertAlmostEqual(robust.terms[0, 1], 3.0)
        self.assertGreaterEqual(ordinary.gain, 1.0)

    def test_finite_population_and_ties(self):
        result = metrics(
            np.array([1, 2]),
            np.array([[-3.0, 4.0], [-2.0, 0.0]]),
            np.array([False, False]),
        )
        self.assertIsNone(result["edge_maximum"])
        self.assertEqual(result["peak_id"], 1)
        self.assertEqual(result["maximum"], 4.0)
        self.assertAlmostEqual(result["p90"], 3.8)
        self.assertEqual(direction(1e-6), "tie")
        self.assertEqual(direction(-1e-6), "tie")
        self.assertEqual(direction(-1.1e-6), "wider")
        self.assertEqual(direction(None), "missing")
        with self.assertRaises(ValueError):
            check({"ids": [1]}, {"ids": [1, 2]})
