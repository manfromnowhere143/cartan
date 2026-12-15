"""Checks against stiffness equilibrium, corner states and the earlier study."""

from dataclasses import replace
from fractions import Fraction as Q
from itertools import product
from math import isclose
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from .beam import Projection, Shunt
from .envelope import Family, equal_bulk
from .study import (
    DIGEST,
    DISTANCE,
    INPUT,
    LIMIT,
    MM,
    checked_bytes,
    inputs,
    member,
    report,
    strap_mass,
)


def intercept(span, rigidity, force, couple):
    """Solve the clamped beam's free-end stiffness system by elimination."""
    k11 = 12 * rigidity / span**3
    k12 = -6 * rigidity / span**2
    k22 = 4 * rigidity / span
    angle = (couple - k12 * force / k11) / (k22 - k12**2 / k11)
    tip = (force - k12 * angle) / k11
    return tip + DISTANCE * angle


def stiffness_at_area(width, area, modulus):
    """Recover the hollow square by removing its inner square."""
    inner_squared = width**2 - area
    return modulus * (width**4 - inner_squared**2) / 12


class Mechanics(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inputs()
        cls.beams = [member(cls.data, name) for name in cls.data["members"]]

    def test_matches_prior_displacements_and_masses(self):
        for beam, row in zip(self.beams, self.data["members"].values()):
            self.assertAlmostEqual(
                float(beam.translation_m(400) / MM), float(row["tip_deflection_mm"]), 12
            )
            self.assertAlmostEqual(float(beam.mass_kg), float(row["mass_kg"]), 12)
            self.assertAlmostEqual(
                float(beam.modulus_Pa), float(row["elastic_modulus_Pa"]), 4
            )

    def test_all_signed_corners_against_stiffness_solution(self):
        for beam in self.beams:
            p = beam.project(DISTANCE)
            for u, v, w in product(
                (0, LIMIT / p.force_m_per_N), (0, LIMIT / p.moment_m_per_Nm), (0, LIMIT)
            ):
                values = [
                    intercept(beam.span_m, beam.rigidity_Nm2, i * u, j * v) + k * w
                    for i, j, k in product((-1, 1), repeat=3)
                ]
                self.assertEqual(max(values), p.radius(u, v, w))
                self.assertEqual(min(values), -max(values))

    def test_each_limit_cannot_be_claimed_twice(self):
        for beam in self.beams:
            p = beam.project(DISTANCE)
            u, v = LIMIT / p.force_m_per_N, LIMIT / p.moment_m_per_Nm
            self.assertEqual(p.radius(u, 0, 0), LIMIT)
            self.assertEqual(p.radius(0, v, 0), LIMIT)
            self.assertEqual(p.radius(u, v, 0), 2 * LIMIT)
            self.assertEqual(p.radius(u / 2, v / 2, 0), LIMIT)

    def test_correlated_moment_can_cancel_instead_of_adding(self):
        for beam in self.beams:
            p = beam.project(DISTANCE)
            arm = p.force_m_per_N / p.moment_m_per_Nm
            self.assertEqual(p.coupled_radius(1, -arm), 0)
            self.assertEqual(p.coupled_radius(1, arm), p.radius(1, arm, 0))
            self.assertGreater(p.radius(1, arm, 0), 0)

    def test_missing_is_not_zero(self):
        p = Projection(1, 1)
        for i in range(3):
            values = [0, 0, 0]
            values[i] = None
            self.assertIsNone(p.radius(*values))
        self.assertEqual(p.radius(0, 0, 0), 0)
        self.assertRaises(ValueError, p.radius, None, -1, None)

    def test_invalid_parameters_and_no_feasible_width(self):
        b = self.beams[0]
        for x in (False, 1.0, float("nan"), "1"):
            self.assertRaises(TypeError, replace, b, span_m=x)
        for x in (0, -1, b.width_m):
            self.assertRaises(ValueError, replace, b, wall_m=x)
        self.assertRaises(ValueError, b.project, 0)
        self.assertRaises(ValueError, b.width_bracket, b.width_m, lambda _: False)
        self.assertRaises(ValueError, Family(b).inertia, b.width_m**2)
        self.assertRaises(TypeError, Family(b).inertia, 0.1)
        self.assertEqual(
            b.width_bracket(b.width_m, lambda _: True), (b.width_m, b.width_m)
        )

    def test_no_isolated_crossing(self):
        p = Projection(1, 2)
        for other in (p, Projection(2, 2), Projection(2, 3)):
            self.assertIsNone(p.crossing_m(other))
        self.assertEqual(p.crossing_m(Projection(1, 1)), 0)

    def test_thermal_limits(self):
        stack = Shunt(1600, 1900, 100 * MM, 150 * MM, 10 * MM)
        # 0.1 K/W consumes all headroom. The stack stops fitting earlier.
        for rc in (Q(-1), Q(3, 50), Q(1, 10), Q(1, 5)):
            self.assertRaises(ValueError, stack.mass_kg, 100, 10, rc)
        self.assertEqual(
            stack.mass_kg(100, 10, Q(7, 120)), 1900 * 100 * 150 * 10 * MM**3
        )
        for label, key in [("PGS-25um", "pgs_25um"), ("PGS-10um", "pgs_10um")]:
            (prior,) = [
                r
                for r in self.data["comparisons"]
                if r["material"] == label and r["contact_budget_K_W"] == Q(1, 50)
            ]
            shared = member(self.data, "shared").mass_kg + strap_mass(self.data, key)
            local = 4 * (
                member(self.data, "local").mass_kg + strap_mass(self.data, key)
            )
            self.assertAlmostEqual(
                float(shared), float(prior["shared_short_bulk_kg"]), 12
            )
            self.assertAlmostEqual(float(local), float(prior["fixed_bulk_kg"]), 12)

    def test_reject_edited_source_before_calculation(self):
        with TemporaryDirectory() as folder:
            altered = Path(folder) / "input.json"
            altered.write_bytes(INPUT.read_bytes() + b" ")
            self.assertRaises(ValueError, checked_bytes, altered, DIGEST)


class DesignTrade(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = inputs()
        cls.record = report()
        cls.local = member(cls.data, "local")
        cls.shared = member(cls.data, "shared")

    def test_force_sizing_and_handling_brackets(self):
        low, high = self.record["handling_minimum_shared_width_bracket_mm"]
        self.assertGreater(
            replace(self.shared, width_m=low * MM).translation_m(400), MM
        )
        self.assertLessEqual(
            replace(self.shared, width_m=high * MM).translation_m(400), MM
        )
        for case in ("retained_shared", "reduced_shared"):
            row = self.record[case]
            left, right = row["matching_local_width_bracket_mm"]
            self.assertLess(right - left, Q(1, 10**9))
            target = row["shared"]["projected_m_per_N"]

            def compliance(width):
                return (
                    replace(self.local, width_m=width * MM)
                    .project(DISTANCE)
                    .force_m_per_N
                )

            self.assertGreater(compliance(left), target)
            self.assertLessEqual(compliance(right), target)
            self.assertGreater(compliance(21), target)
            self.assertLess(compliance(22), target)
            self.assertEqual(row["rounded_local"]["width_mm"], 22)

    def test_fixed_width_and_equal_bulk_reversals(self):
        for case in ("retained_shared", "reduced_shared"):
            row = self.record[case]
            shared = replace(self.shared, width_m=row["shared"]["width_mm"] * MM)
            pairs = [(22, row["rounded_crossing_mm"])]
            for values in row["mass_screens"].values():
                width = values["mass_parity_width_mm"]
                local = replace(self.local, width_m=width * MM)
                self.assertEqual(
                    4 * (local.mass_kg + values["one_strap_kg"]),
                    values["shared_bulk_kg"],
                )
                pairs.append((width, values["cap_crossing_mm"]))
            for width, crossing in pairs:
                local = replace(self.local, width_m=width * MM)

                def gap(e):
                    return intercept(
                        local.span_m, local.rigidity_Nm2, 1, e
                    ) - intercept(shared.span_m, shared.rigidity_Nm2, 1, e)

                if crossing is None:
                    self.assertGreater(gap(0), 0)
                    self.assertGreater(gap(1), gap(0))
                else:
                    self.assertEqual(gap(crossing * MM), 0)
                    self.assertLess(gap(crossing * MM / 2), 0)
                    self.assertGreater(gap(2 * crossing * MM), 0)

    def test_a_ranking_change_can_reverse_service_feasibility(self):
        # Constructed residual boxes for the two fixed 2 mm sections.
        d = replace(self.local, width_m=22 * MM).project(DISTANCE)
        s = self.shared.project(DISTANCE)
        self.assertLess(d.radius(Q(63, 10), 0, 0), LIMIT)
        self.assertGreater(s.radius(Q(63, 10), 0, 0), LIMIT)
        u, v = Q(11, 2), Q(11, 200)
        self.assertGreater(d.radius(u, v, 0), LIMIT)
        self.assertLess(s.radius(u, v, 0), LIMIT)
        # Losing the remaining margin to other errors changes the conclusion.
        self.assertGreater(s.radius(u, v, 3), LIMIT)
        self.assertIsNone(s.radius(u, v, None))

    def test_no_solid_envelope_supports_full_unobserved_load(self):
        for beam in (
            self.local,
            self.shared,
            member(self.data, "initial_40mm_comparator"),
        ):
            rigidity = beam.modulus_Pa * beam.width_m**4 / 12
            self.assertGreater(intercept(beam.span_m, rigidity, 400, 0), LIMIT)

    def test_equal_mass_range_with_direct_inversion(self):
        wide = member(self.data, "initial_40mm_comparator")
        for material, record in self.record["variable_wall_equal_bulk"].items():
            strap = strap_mass(self.data, material)
            first = record["lightest_shared_feasible_side"]
            last = record["original_shared_mass"]
            self.assertGreater(record["log_ratio_derivative_lower_bound_per_m2"], 0)
            self.assertLess(
                abs(
                    record["lower_crossing_bracket_mm"][1]
                    - record["lower_crossing_bracket_mm"][0]
                ),
                Q(1, 10**8),
            )
            previous = 0
            for i in range(101):
                mass = first["bulk_kg"] + (last["bulk_kg"] - first["bulk_kg"]) * i / 100
                coeff = []
                for b, n in ((self.shared, 1), (wide, 4)):
                    area = (mass / n - strap) / (b.density_kg_m3 * b.span_m)
                    ei = stiffness_at_area(b.width_m, area, b.modulus_Pa)
                    self.assertLessEqual(400 * b.span_m**3 / (3 * ei), MM)
                    coeff.append(
                        [intercept(b.span_m, ei, 1, 0), intercept(b.span_m, ei, 0, 1)]
                    )
                (a, b), (c, d) = coeff
                cross = (a - c) / (d - b)
                self.assertGreater(cross, previous)
                self.assertEqual(a + b * cross, c + d * cross)
                self.assertGreater(a, c)
                self.assertLess(b, d)
                previous = cross
                if i in (0, 100):
                    end = first if i == 0 else last
                    self.assertEqual(cross / MM, end["crossing_mm"])
                    for beam, key in ((self.shared, "shared"), (wide, "local")):
                        wall = end[key + "_wall_mm"]
                        self.assertTrue(
                            isclose(
                                4 * wall * (float(beam.width_m / MM) - wall),
                                float(end[key + "_area_mm2"]),
                                rel_tol=1e-10,
                            )
                        )

    def test_infeasible_or_mismatched_families_fail_closed(self):
        wide = member(self.data, "initial_40mm_comparator")
        for b, n, g, load in (
            (wide, 0, 1, 400),
            (wide, 4, 1, 400),
            (wide, 4, Q(1, 10), 800),
            (self.shared, 4, 1, 400),
            (replace(wide, modulus_Pa=1), 4, 1, 400),
        ):
            self.assertRaises(
                ValueError, equal_bulk, self.shared, b, n, g, load, MM, DISTANCE
            )

    def test_evidence_scope(self):
        state = self.record["physical_assessment"]
        self.assertEqual(state["status"], "unresolved")
        self.assertEqual(state["calibrated_output"], "unmeasured")
        self.assertIsNone(state["residual_force_N"])
        self.assertIsNone(state["net_other_mass_kg"])
