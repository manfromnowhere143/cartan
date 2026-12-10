"""Independent heat-balance and adversarial semantic checks for ECA-1."""

from fractions import Fraction as F
from itertools import product
import unittest
import model as m


def balance_reference(w, q):
    """Solve three-node conductance balance, without calling closed-form model."""
    a, b, s = F(1), 1 / w.contact_b, 1 / w.shared
    matrix = [[a, F(0), -a, q], [F(0), b, -b, F(2)],
              [-a, -b, a + b + s, s * w.sink]]
    for i in range(3):
        divisor = matrix[i][i]
        matrix[i] = [x / divisor for x in matrix[i]]
        for j in range(3):
            if i != j:
                factor = matrix[j][i]
                matrix[j] = [x - factor * y for x, y in zip(matrix[j], matrix[i])]
    return matrix[0][-1], matrix[1][-1]


def reference_compliant(w, q):
    a, b = balance_reference(w, q)
    return a <= F(10) and b <= F(11, 2)


class StudyChecks(unittest.TestCase):
    def test_72_balance_equations(self):
        for r, b, s, q in product((F(1, 4), F(3, 4)), (F(1), F(2), F(3)),
                                  (F(0), F(1)), map(F, (0, 1, 2, 4, 6, 14))):
            w = m.World(r, b, s)
            self.assertEqual(m.temperatures(w, q), balance_reference(w, q))

    def test_45_decisions_against_reference(self):
        for worlds in m.subsets(m.CATALOGUE):
            for q in map(F, (2, 4, 6)):
                count = sum(reference_compliant(w, q) for w in worlds)
                expected = "supported" if count == len(worlds) else "contradicted" if count == 0 else "unresolved"
                self.assertEqual(m.classify(worlds, q), expected)

    def test_empty_is_invalid(self):
        self.assertEqual(m.classify((), F(6)), "invalid")
        self.assertFalse(m.admissible((), F(0)))
        self.assertIsNone(m.plan((), F(6))["cost"])

    def test_impossible_observation_is_invalid(self):
        self.assertEqual(m.classify(m.observe(m.CATALOGUE, F(0), F(-9)), F(6)), "invalid")

    def test_probe_cannot_use_target_truth(self):
        self.assertFalse(m.admissible(m.CATALOGUE, F(6)))
        self.assertIsNone(m.plan(m.CATALOGUE, F(6), ((F(6), 0),))["cost"])

    def test_every_selected_probe_and_leaf_against_balance(self):
        def check(worlds, q, tree):
            if "probe" not in tree:
                if tree["status"] == "supported":
                    self.assertTrue(all(reference_compliant(w, q) for w in worlds))
                elif tree["status"] == "contradicted":
                    self.assertTrue(all(not reference_compliant(w, q) for w in worlds))
                return
            probe = F(tree["probe"])
            self.assertTrue(all(reference_compliant(w, probe) for w in worlds))
            for value, child in tree["branches"].items():
                # Use the independent balance solution to derive observations.
                subset = tuple(w for w in worlds if balance_reference(w, probe)[1] == F(value))
                self.assertTrue(subset)
                check(subset, q, child)
        for worlds in m.subsets(m.CATALOGUE):
            for q in map(F, (2, 4, 6)):
                check(worlds, q, m.plan(worlds, q))

    def test_competent_conventional_policy_ties(self):
        tree = m.plan(m.CATALOGUE, F(6))
        self.assertEqual(tree["cost"], 2)
        self.assertEqual(tree["probe"], "1")
        self.assertTrue(all(reference_compliant(w, F(1)) for w in m.CATALOGUE))
        values = [balance_reference(w, F(1))[1] for w in m.CATALOGUE]
        self.assertEqual(len(set(values)), 4)
        results = m.report()
        self.assertEqual(results["conventional_separating_probe"]["worst_case_cost"], tree["cost"])
        self.assertEqual(results["cheap_first_worst_case_cost"], 3)
        for group in (results["conventional_separating_probe"]["runs"], results["cheap_first_runs"]):
            for w, run in zip(m.CATALOGUE, group):
                self.assertEqual(run["decision"], "supported" if reference_compliant(w, F(6)) else "contradicted")

    def test_budget_one_retains_two_unresolved_worlds(self):
        results = [m.classify(m.observe(m.CATALOGUE, F(0), balance_reference(w, F(0))[1]), F(6))
                   for w in m.CATALOGUE]
        self.assertEqual(results.count("unresolved"), 2)

    def test_endpoint_does_not_cover_transition(self):
        w = m.World(F(1, 4))
        self.assertTrue(reference_compliant(w, F(6)))
        self.assertFalse(reference_compliant(w, F(14)))

    def test_identity_only_restoration_can_be_wrong(self):
        old, restored = m.World(F(1, 4)), m.World(F(1, 4), F(3))
        self.assertEqual(m.classify((old,), F(2)), "supported")
        self.assertFalse(reference_compliant(restored, F(2)))
        self.assertEqual(m.assess(m.Evidence("old", (old,)), "new", F(2)), "invalid")

    def test_no_auto_repair_of_out_of_catalogue_model(self):
        # Deliberately wrong model can pass: checks are not physical coverage.
        self.assertEqual(m.assess(m.Evidence("same", (m.World(F(1, 4)),)), "same", F(2)), "supported")
        self.assertFalse(reference_compliant(m.World(F(1, 4), F(3)), F(2)))

    def test_global_capacity_depends_on_shared_path(self):
        self.assertTrue(reference_compliant(m.World(F(1, 4)), F(4)))
        self.assertFalse(reference_compliant(m.World(F(3, 4)), F(4)))


if __name__ == "__main__":
    unittest.main()
