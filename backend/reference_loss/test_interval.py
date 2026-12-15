"""The center is reported only with qualified geometry and a specified precision."""

import unittest
from fractions import Fraction as Q
from itertools import product

from backend.reference_loss.interval import recover


class IntervalTests(unittest.TestCase):
    def setUp(self):
        self.points = tuple(product((Q(0), Q(1, 2), Q(1)), repeat=2))
        self.at = (Q(1, 4), Q(1, 2))

    def result(self, reports, epsilon=0, bad=1, degree=2):
        return recover(
            self.points,
            reports,
            self.at,
            degree=degree,
            epsilon=epsilon,
            unreliable=bad,
        )

    def test_one_unknown_gross_error(self):
        values = [3 + 2 * x * y + y * y for x, y in self.points]
        values[2] += 100_000
        solved = self.result(values)
        self.assertEqual(solved.radius, 0)
        self.assertEqual(solved.estimate, Q(7, 2))
        self.assertEqual(self.result(values, bad=0).state, "inconsistent")

    def test_lost_and_unreliable(self):
        data = [None] + [9] * 7 + [1]
        self.assertEqual((self.result(data).low, self.result(data).high), (9, 12))
        for m in (1, 8, 1000000):
            data[-1] = 9 - m
            self.assertEqual(self.result(data).radius, Q(3 * m, 16))
        self.assertEqual(self.result(data, degree=1).estimate, 9)

    def test_line(self):
        self.points = tuple((Q(i, 8), 0) for i in range(9))
        self.assertEqual(self.result([1] * 9).state, "geometry unqualified")

    def test_bias_and_unknown(self):
        result = self.result([4] * 9, epsilon=1, bad=0, degree=1)
        self.assertEqual((result.low, result.high), (3, 5))
        self.assertEqual(self.result([4] * 9, epsilon=None).state, "precision unknown")
        self.assertIsNone(self.result([4] * 9, epsilon=None).radius)
        with self.assertRaises(ValueError):
            self.result([4] * 9, epsilon=-1)
        with self.assertRaises(ValueError):
            self.result([4.0] * 9)
        with self.assertRaises(ValueError):
            self.result([None, None] + [4] * 7)

    def test_opposite_corners(self):
        values = [0] * 9
        values[0] = 1
        self.assertEqual(self.result(values, epsilon=0).estimate, 0)
        values[-1] = 1
        self.assertEqual(self.result(values, epsilon=0).estimate, Q(-3, 8))
        values[-1] = 2
        self.assertEqual(self.result(values, epsilon=0).state, "inconsistent")
