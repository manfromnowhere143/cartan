"""Algebraic controls, evidence boundaries and replay of the public comparison."""

import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase

from . import challenge, study
from .enclosure import MAX_SPLITS, TOLERANCE, enclose, bernstein, split_rows
from .fields import PACKET, SOURCE_HASH, checked, fields, basis, evaluate
from .geometry import GRID, LAYOUTS, weights, fit, amplification, quadratic_max
from .verify import verify_fit, verify_file, number


class ContinuousBounds(TestCase):
    def test_exact_constant_and_zero(self):
        for c in (-7, 0, Q(2, 5)):
            bound = enclose({(0, 0): c})
            self.assertEqual(
                (bound.lower, bound.upper, bound.splits), (abs(c), abs(c), 0)
            )

    def test_missed_interior_maximum_and_split_limit(self):
        # 1 - (x-1/3)² - (y-2/5)² peaks off every dyadic grid.
        p = {
            (0, 0): 1 - Q(1, 9) - Q(4, 25),
            (1, 0): Q(2, 3),
            (0, 1): Q(4, 5),
            (2, 0): -1,
            (0, 2): -1,
        }
        initial = enclose(p, 0)
        self.assertFalse(initial.resolved)
        self.assertLess(initial.lower, 1)
        self.assertGreater(initial.upper, 1)
        r = enclose(p)
        self.assertLessEqual(r.lower, 1)
        self.assertGreaterEqual(r.upper, 1)
        self.assertLessEqual(r.upper - r.lower, TOLERANCE)
        self.assertEqual(r.lower, evaluate(p, r.witness))
        self.assertEqual(quadratic_max(p), 1)

    def test_all_basis_terms_and_four_children(self):
        for i, j in product(range(6), repeat=2):
            p = {(i, j): Q(-11, 7)}
            net, den = bernstein(p)
            for v, half in enumerate(split_rows(net)):
                for u, child in enumerate(split_rows(half)):
                    for a, b in product((0, 1), repeat=2):
                        point = (Q(u + a, 2), Q(v + b, 2))
                        self.assertEqual(
                            Q(child[5 * a][5 * b], den * 1024), evaluate(p, point)
                        )

    def test_invalid_range_request(self):
        for cap in (True, -1, MAX_SPLITS + 1):
            self.assertRaises(ValueError, enclose, {}, cap)
        self.assertRaises(ValueError, enclose, {(6, 0): 1})
        self.assertRaises(ValueError, enclose, {(1, 0): 0.3})
        self.assertRaises(ValueError, quadratic_max, {(0, 3): 1})

    def test_stationary_line_and_edge(self):
        # 1 - (x-y)² and 1 - (x-1/3)² - y/4.
        self.assertEqual(
            quadratic_max({(0, 0): 1, (2, 0): -1, (1, 1): 2, (0, 2): -1}), 1
        )
        self.assertEqual(
            quadratic_max(
                {(0, 0): Q(8, 9), (1, 0): Q(2, 3), (2, 0): -1, (0, 1): Q(-1, 4)}
            ),
            1,
        )


class Witnesses(TestCase):
    def test_known_best_affine_approximation(self):
        # x² - (x - 1/8) alternates between +/- 1/8.
        proposal = {
            "polynomial": ["-1/8", "1", "0"],
            "atoms": [["0", "0", "1"], ["1/2", "0", "-2"], ["1", "0", "1"]],
        }
        proof = verify_fit({(2, 0): Q(1)}, 1, proposal)
        self.assertEqual(proof.universal_lower, Q(1, 8))
        self.assertEqual(proof.candidate.upper, Q(1, 8))
        self.assertTrue(proof.resolved)
        proposal["polynomial"][0] = "0"
        self.assertFalse(verify_fit({(2, 0): Q(1)}, 1, proposal).resolved)

    def test_reject_bad_moments_support_and_domain(self):
        for atoms in (
            [["0", "0", "1"], ["0", "0", "-1"]],
            [["0", "0", "1"], ["1", "0", "-1"]],
            [["0", "0", "1"], ["0", "1", "-1"]],
            [["0", "0", "1"], ["2", "0", "-1"]],
            [["0", "0", "1"]],
            [[]],
            [],
        ):
            self.assertRaises(
                ValueError,
                verify_fit,
                {(2, 0): 1},
                1,
                {"polynomial": ["0"] * 3, "atoms": atoms},
            )
        for value in (1, True, "1e9", "inf", "1/0", "9" * 101, "-2/3.4"):
            self.assertRaises(ValueError, number, value)

    def test_certificate_cannot_drop_a_family_or_swap_inputs(self):
        with TemporaryDirectory() as folder:
            p = Path(folder) / "proof.json"
            p.write_text('{"source":1,"source":2}')
            self.assertRaises(ValueError, verify_file, p, {})
            for key in ("source", "protocol", "fits"):
                obj = json.loads((PACKET / "witnesses.json").read_bytes())
                if key == "fits":
                    del obj[key]["2Y"]["2"]
                else:
                    obj[key] = "changed"
                p.write_text(json.dumps(obj))
                self.assertRaises(ValueError, verify_file, p, {})
            p.write_bytes((PACKET / "coefficients.json").read_bytes() + b" ")
            self.assertRaises(ValueError, checked, p, SOURCE_HASH)


class ReferenceGeometry(TestCase):
    def test_reproduces_every_included_monomial(self):
        for d in range(3):
            for group in (*LAYOUTS.values(), challenge.WIDE):
                h = weights(group, d)
                if group == LAYOUTS["row_lost"] and d == 2:
                    self.assertIsNone(h)
                    continue
                for term in basis(d):
                    reports = tuple(evaluate({term: 1}, p) for p in group)
                    self.assertEqual(
                        fit(h, reports), {t: int(t == term) for t in basis(d)}
                    )

    def test_same_count_different_rank(self):
        self.assertIsNone(weights(GRID[:3], 1))
        self.assertIsNotNone(weights((GRID[0], GRID[1], GRID[3]), 1))
        self.assertIsNone(weights(LAYOUTS["row_lost"], 2))
        self.assertIsNotNone(weights(tuple(GRID[i] for i in (0, 1, 2, 3, 4, 6)), 2))
        self.assertIsNone(weights((GRID[0],) * 9, 1))
        self.assertRaises(ValueError, fit, weights(GRID, 1), (1, 2))

    def test_common_bias_and_adverse_signs(self):
        for degree in (1, 2):
            response = weights(GRID, degree)
            self.assertEqual(fit(response, (17,) * 9)[0, 0], 17)
            p = (Q(0), Q(1))
            signs = tuple(1 if evaluate(h, p) >= 0 else -1 for h in response)
            self.assertEqual(evaluate(fit(response, signs), p), amplification(response))

    def test_crossover_requires_coincident_maxima(self):
        a = {"sharp": False}
        self.assertIsNone(challenge.crossing(a, a))
        b = {"sharp": True, "witness_px": "1", "gain": "2"}
        self.assertIsNone(challenge.crossing(b, b))


class RetainedStudy(TestCase):
    @classmethod
    def setUpClass(cls):
        cls.main = study.report()
        cls.follow = challenge.report()

    def test_both_reports_replay_exactly(self):
        for name, out in (("results", self.main), ("challenge", self.follow)):
            encoded = json.dumps(out, indent=2, sort_keys=True, allow_nan=False) + "\n"
            self.assertEqual(encoded, (PACKET / (name + ".json")).read_text())

    def test_null_control_and_unmeasured_physics(self):
        changes, control = fields()
        self.assertTrue(all(any(p.values()) for p in changes.values()))
        self.assertTrue(all(not any(p.values()) for p in control.values()))
        self.assertTrue(all(q is None for q in self.main["physical"].values()))
        self.assertIsNone(self.follow["observed_reference_error_px"])

    def test_unresolved_search_is_preserved(self):
        fits = self.main["fit_families"]
        unresolved = [
            (family, k)
            for family, r in fits.items()
            for k, a in r["full_information"]["axes"].items()
            if not a["resolved"]
        ]
        self.assertEqual(unresolved, [("quadratic", "2Y")])
        original = fits["quadratic"]["full_information"]["axes"]["2Y"]["best_px"]
        new = self.follow["exchange"]
        self.assertTrue(new["resolved"])
        self.assertLess(Q(original[0]), Q(new["best_px"][0]))
        self.assertGreater(Q(original[1]), Q(new["best_px"][1]))

    def test_exact_noise_reversal(self):
        rows = self.follow["original_grid"]
        e = Q(rows["equal_error_per_reference_px"])
        self.assertGreater(e, 0)

        def cost(family, error):
            r = rows[family]
            self.assertTrue(r["sharp"])
            return Q(r["witness_px"]) + error * Q(r["gain"])

        self.assertEqual(cost("quadratic", e), cost("affine", e))
        self.assertLess(cost("quadratic", e / 2), cost("affine", e / 2))
        self.assertGreater(cost("quadratic", 2 * e), cost("affine", 2 * e))

    def test_wider_layout_changes_the_exclusion(self):
        fits = self.main["fit_families"]
        lo, hi = map(Q, fits["affine"]["full_information"]["best_component_max_px"])
        original = fits["quadratic"]["finite_references"]["full"]
        wider = self.follow["wider_grid"]["full"]["quadratic"]
        self.assertGreater(Q(original["component_max_px"][0]), hi)
        self.assertLess(Q(wider["component_max_px"][1]), lo)
        self.assertLess(Q(wider["gain"]), Q(original["gain"]))
