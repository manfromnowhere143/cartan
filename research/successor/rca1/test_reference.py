"""Independent forward constraints and boundary/counterexample checks for RCA-1."""

from fractions import Fraction as F
from pathlib import Path
import json
import tempfile
import unittest

from reference import (Interval, InertiaSet, calculate_case, drift_allocation,
                       equivalence_examples, inertia_set, load_manifest, number,
                       upper_limit_decision)


def forward_feasible(j, a0, a1, delta, ratio):
    """Independent original-equation check; no inverse endpoint calculation."""
    if j <= 0:
        return False
    predicted_low = ratio.low * a0.low * j / (j + delta.high)
    predicted_high = ratio.high * a0.high * j / (j + delta.low)
    return predicted_low <= a1.high and predicted_high >= a1.low


class ReferenceChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.manifest, _ = load_manifest(Path(__file__).with_name("cases.json"))

    def test_exact_reference_and_boundary_decision(self):
        result = calculate_case(self.manifest["cases"][0])
        self.assertEqual(result["feasible"], {"kind":"bounded", "lower":"1", "upper":"1"})
        self.assertEqual(result["decision"], "supported")
        self.assertEqual(upper_limit_decision(InertiaSet("bounded", F(1), F(1)), F(999,1000)), "contradicted")

    def test_forward_relation_agrees_for_every_supported_case(self):
        checks = 0
        for case in self.manifest["cases"]:
            try:
                a0, a1, delta = [Interval.read(case[k]) for k in ("a0", "a1", "delta")]
                ratio = None if case["gain_ratio"] is None else Interval.read(case["gain_ratio"])
            except ValueError:
                continue
            if ratio is None:
                continue
            result = inertia_set(a0, a1, delta, ratio)
            probes = {F(i, 10) for i in range(1, 101)} | {F(100), F(1000)}
            if result.low is not None:
                probes |= {result.low, result.low * F(999,1000), result.low * F(1001,1000)}
            if result.high is not None:
                probes |= {result.high, result.high * F(999,1000), result.high * F(1001,1000)}
            for j in probes:
                inverse_member = result.kind != "inconsistent" and j >= result.low and (result.high is None or j <= result.high)
                self.assertEqual(inverse_member, forward_feasible(j, a0, a1, delta, ratio), (case["id"], j))
                checks += 1
        self.assertGreater(checks, 900)

    def test_gain_drift_confounds_same_observations(self):
        for j,k0,k1 in [(F(1),F(2),F(2)), (F(2),F(4),F(3))]:
            self.assertEqual(k0/j, 2)
            self.assertEqual(k1/(j+1), 1)
        result = calculate_case(self.manifest["cases"][5])
        self.assertEqual(result["feasible"]["lower"], "1")
        self.assertEqual(result["feasible"]["upper"], "2")
        self.assertEqual(result["decision"], "unresolved")

    def test_motion_equivalence_does_not_imply_load_equivalence(self):
        examples = equivalence_examples()
        self.assertEqual(examples[0]["a"], examples[1]["a"])
        self.assertTrue(all(x["motion_alpha_2_at_command_cap_1"] for x in examples))
        self.assertEqual([x["torque_at_most_3"] for x in examples], [True,False])
        self.assertEqual([x["disturbed_alpha_at_least_3_over_2"] for x in examples], [False,True])

    def test_general_coefficient_scaling_preserves_normalized_dynamics(self):
        coefficients = [F(3),F(5),F(2),F(1,3),F(-1,7)]
        for scale in [F(1,100),F(2),F(100)]:
            scaled = [x*scale for x in coefficients]
            self.assertEqual([x/coefficients[0] for x in coefficients[1:]],
                             [x/scaled[0] for x in scaled[1:]])

    def test_singular_case_has_no_finite_upper_bound(self):
        result = calculate_case(self.manifest["cases"][6])
        self.assertEqual(result["feasible"]["kind"], "unbounded_above")
        self.assertIsNone(result["feasible"]["upper"])
        self.assertEqual(result["decision"], "unresolved")

    def test_empty_set_is_not_vacuous_success(self):
        result = calculate_case(self.manifest["cases"][8])
        self.assertEqual(result["feasible"]["kind"], "inconsistent")
        self.assertEqual(result["decision"], "invalid")

    def test_missing_relation_and_zero_are_distinct(self):
        missing = calculate_case(self.manifest["cases"][9])
        zero = calculate_case(self.manifest["cases"][10])
        self.assertEqual(missing["decision"], "unresolved")
        self.assertEqual(missing["feasible"]["kind"], "missing_gain_relation")
        self.assertEqual(zero["decision"], "invalid")

    def test_drift_target_is_a_sharp_conditional_boundary(self):
        case = self.manifest["cases"][1]
        a0,a1,delta = [Interval.read(case[k]) for k in ("a0","a1","delta")]
        cap = number(case["inertia_cap"])
        rho = drift_allocation(a0,a1,delta,cap)
        at = inertia_set(a0,a1,delta,Interval(1-rho,1+rho))
        self.assertEqual(at.high,cap)
        too_wide = inertia_set(a0,a1,delta,Interval(1-rho-F(1,10000),1+rho+F(1,10000)))
        self.assertGreater(too_wide.high,cap)

    def test_systematic_drift_accumulates(self):
        self.assertLess(F(98,100)**3, F(98,100))
        self.assertGreater(F(102,100)**3, F(102,100))

    def test_invalid_numeric_input_rejected(self):
        for value in [0.1, True, None, "NaN", "Infinity", "1/0", "1"*100]:
            with self.subTest(value=value), self.assertRaises(ValueError):
                number(value)
        self.assertEqual(calculate_case(self.manifest["cases"][11])["decision"], "invalid")

    def test_fixture_cannot_be_relabeled_as_physical(self):
        with tempfile.TemporaryDirectory() as temp:
            path = Path(temp)/"fixture.json"
            data = dict(self.manifest, evidence_class="physical_test")
            path.write_text(json.dumps(data))
            with self.assertRaises(ValueError):
                load_manifest(path)
            path.write_text('{"schema":"a","schema":"b"}')
            with self.assertRaises(ValueError):
                load_manifest(path)


if __name__ == "__main__":
    unittest.main()
