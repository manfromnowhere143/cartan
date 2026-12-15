"""The shortlist is heuristic. The acceptance guard uses exact fractions."""

import unittest
from fractions import Fraction as Q
from itertools import product

import numpy as np

from backend.reference_loss.evaluate import validate
from backend.reference_loss.study import layouts
from backend.reference_loss.substitute import basis, benefits, proof, screen, select


class SelectorTests(unittest.TestCase):
    def test_weak_dominance_and_strict_k3(self):
        old = ["2", "6", "9", "600"]
        self.assertFalse(benefits(old, old))
        self.assertFalse(benefits(["3", "5", "8", "5"], old))
        self.assertFalse(benefits(["2", "6", "9", None], old))
        self.assertTrue(benefits(["2", "6", "9", "599"], old))
        self.assertTrue(benefits(old, ["2", "6", "9", None]))

    def test_empty_or_exactly_filled(self):
        layout = layouts()["wider"]
        self.assertEqual(select({}, layout)["state"], "vacant")
        pool = dict(enumerate(layout, 1))
        record = select(pool, layout)
        self.assertEqual((record["state"], record["screened"]), ("keep", 0))
        baseline = {"ids": list(pool), "quadratic": proof(layout)}
        validate(record, baseline, pool)
        with self.assertRaises(ValueError):
            validate(dict(record, ids=list(reversed(record["ids"]))), baseline, pool)
        with self.assertRaises(ValueError):
            validate(dict(record, ids=[40] * 9), baseline, pool)

    def test_singular_mesh_and_new_pattern(self):
        pts = layouts()["searched"]
        singular = basis(list(product((0, 1, 2), repeat=2))) * 0
        result = screen(np.stack([singular, basis(pts)]))
        self.assertTrue(np.isinf(result[0]))
        self.assertAlmostEqual(result[1], 108.607553014, places=7)
        self.assertLessEqual(result[1] - 1e-9, float(Q(proof(pts)[3]["gain"])))
