"""Deliberate ambiguity, interior extrema, rank loss and corrupted certificates."""

import unittest
from fractions import Fraction as Q
from itertools import product

from backend.reference_loss.bounds import certify, inverse_integer, maximum
from backend.reference_loss.verify import check_witness


class GeometryTests(unittest.TestCase):
    def setUp(self):
        self.grid = tuple(product((Q(1, 8), Q(1, 2), Q(7, 8)), repeat=2))

    def test_known_grid(self):
        records = certify(self.grid, 2)
        self.assertEqual(
            [r["gain"] for r in records], ["23/9", "79/9", "119/9", None, None]
        )
        for k, record in enumerate(records):
            check_witness(self.grid, 2, k, record)
        other = certify(self.grid[::-1], 2)
        self.assertEqual([r["gain"] for r in records], [r["gain"] for r in other])

    def test_affine_shift(self):
        grid = tuple(product((Q(0), Q(1, 2), Q(1)), repeat=2))
        out = certify(grid, 1)
        self.assertEqual(out[0]["gain"], "1")
        self.assertTrue(all(r["status"] == "finite" for r in out))
        check_witness(
            grid, 1, 0, dict(out[0], field=["-1", "0", "0"], target=["0", "0"])
        )

    def test_no_rank_and_bad_inputs(self):
        line = [(Q(i, 8), Q(0)) for i in range(9)]
        for k, r in enumerate(certify(line, 1)):
            self.assertEqual(r["status"], "unbounded")
            check_witness(line, 1, k, r)
        for bad in (
            self.grid[:-1],
            (*self.grid[:8], self.grid[0]),
            (*self.grid[:8], (0.2, 0.3)),
            (*self.grid[:8], (Q(-1), 0)),
        ):
            with self.assertRaises(ValueError):
                certify(bad, 2)

    def test_interior_and_flat_ridge(self):
        cases = [
            ((1, 4, 4, -4, 0, -4), Q(3)),
            ((0, 2, 0, -2, 0, 0), Q(1, 2)),
            ((1, -4, 0, 4, 0, 0), Q(1)),
            ((1, -6, -6, 6, 0, 6), Q(2)),
            ((0, 3, 3, -3, 0, -3), Q(3, 2)),
        ]
        for poly, want in cases:
            num, den, *_ = maximum(poly)
            self.assertEqual(Q(num, den), want)

    def test_pivots(self):
        matrix = [(0, 2, 4), (0, 3, -2), (5, 1, 7)]
        inv, den = inverse_integer(matrix)
        for i, row in enumerate(matrix):
            for j, col in enumerate(zip(*inv)):
                self.assertEqual(
                    sum(x * y for x, y in zip(row, col)), den if i == j else 0
                )
        self.assertIsNone(inverse_integer([(0, 2), (0, 3)]))

    def test_tampering(self):
        results = certify(self.grid, 2)
        for change in (
            dict(rows=[0] * 9),
            dict(gain="0"),
            dict(target=["-1", "0"]),
            dict(field=["1"] + ["0"] * 5),
            dict(k=3),
        ):
            with self.assertRaises(ValueError):
                check_witness(self.grid, 2, 0, dict(results[0], **change))
        with self.assertRaises(ValueError):
            check_witness(self.grid, 2, 3, dict(results[3], field=["0"] * 6))
