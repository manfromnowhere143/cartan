"""Explore the exact reference interval with constructed fields, never flight data."""

from dataclasses import replace
from fractions import Fraction as Q
from itertools import permutations, product
from unittest import TestCase

from .reference import InconsistentMeasurement, Interval, Reference, target_interval
from .study import DISTANCE, LIMIT, MM, inputs, member


def reconstruct(a, b, bias, noise_a, noise_b, second):
    """Solve f(x) = intercept + slope*x + quadratic*x² at the two true values."""
    quadratic = Q(second, 2)
    ya = a.reading_m - bias - noise_a - quadratic * a.position_m**2
    yb = b.reading_m - bias - noise_b - quadratic * b.position_m**2
    slope = Q(yb - ya, b.position_m - a.position_m)
    return ya - slope * a.position_m


class ReferenceCheck(TestCase):
    def test_every_signed_field_corner(self):
        for x, y in permutations((-5, -2, -1, 1, 2, 5), 2):
            a, b = Reference(x, 8, 2), Reference(y, -1, 3)
            shifts = [
                reconstruct(a, b, bias, na, nb, second)
                for bias, na, nb, second in product((-4, 4), (-2, 2), (-3, 3), (-1, 1))
            ]
            bounds = target_interval(
                (a, b), prior_m=None, common_bias_m=4, curvature_per_m=1
            )
            self.assertEqual(bounds, Interval(min(shifts), max(shifts)))
            self.assertEqual(bounds.correction_m - bounds.radius_m, min(shifts))
            self.assertEqual(bounds.correction_m + bounds.radius_m, max(shifts))

    def test_extrapolation_magnifies_individual_errors_but_not_common_bias(self):
        near = Reference(1, 0, 1)
        for other, expected in ((-1, 3), (2, 6)):
            pair = (near, Reference(other, 0, 1))
            for prior in (0, 1, expected, 100):
                result = target_interval(
                    pair, prior_m=prior, common_bias_m=1, curvature_per_m=2
                )
                self.assertEqual(result.radius_m, min(prior, expected))
                self.assertEqual(result.correction_m, 0)

    def test_condition_on_the_received_values(self):
        def infer(reading):
            return target_interval(
                (Reference(-1, reading, 1), Reference(1, reading, 1)),
                prior_m=3,
                common_bias_m=0,
                curvature_per_m=0,
            )

        self.assertEqual(infer(3), Interval(2, 3))
        self.assertEqual(infer(-3).correction_m, Q(-5, 2))
        self.assertEqual(infer(4), Interval(3, 3))
        self.assertRaises(InconsistentMeasurement, infer, 5)

    def test_missing_and_zero_information(self):
        a, b = Reference(1, 1, 0), Reference(2, 2, 0)
        for refs, bias, curvature in (
            ((), 0, 0),
            ((a,), 0, 0),
            ((a, b), None, 0),
            ((a, b), 0, None),
        ):
            for prior in (None, 0, 3):
                result = target_interval(
                    refs, prior_m=prior, common_bias_m=bias, curvature_per_m=curvature
                )
                self.assertEqual(
                    result, None if prior is None else Interval(-prior, prior)
                )
        self.assertEqual(
            target_interval((a, b), prior_m=None, common_bias_m=0, curvature_per_m=0),
            Interval(0, 0),
        )

    def test_ordinary_correction_can_remove_the_service_difference(self):
        data = inputs()
        # Ideal members only. Split the product budget equally between the
        # two-point fit and a separate final residual to test equality exactly.
        allowance = LIMIT / 2
        refs = (Reference(-1, 0, allowance), Reference(1, 0, allowance))
        for beam in (
            member(data, "shared"),
            replace(member(data, "local"), width_m=22 * MM),
        ):
            prior = beam.project(DISTANCE).radius(Q(63, 10), 0, 0)
            self.assertGreater(prior, allowance)
            fit = target_interval(
                refs, prior_m=prior, common_bias_m=0, curvature_per_m=0
            )
            self.assertEqual(fit.radius_m + allowance, LIMIT)
            lost = target_interval(
                refs[:1], prior_m=prior, common_bias_m=0, curvature_per_m=0
            )
            self.assertGreater(lost.radius_m + allowance, LIMIT)

    def test_no_target_leak_or_degenerate_geometry(self):
        a = Reference(2, 0, 0)
        self.assertRaises(ValueError, Reference, 0, 0, 0)
        self.assertRaises(ValueError, Reference, 2, 0, -1)
        self.assertRaises(TypeError, Reference, True, 1, 0)
        self.assertRaises(TypeError, Reference, 2, 0.1, 0)
        for refs in ((a, a), (a, a, a), (None,)):
            self.assertRaises(
                ValueError,
                target_interval,
                refs,
                prior_m=1,
                common_bias_m=None,
                curvature_per_m=None,
            )
        self.assertRaises(
            ValueError,
            target_interval,
            (),
            prior_m=None,
            common_bias_m=None,
            curvature_per_m=-1,
        )
