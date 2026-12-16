"""Checks on identities, covariance, the trial clocks and retained witnesses."""

import json
import unittest
import numpy as np

from backend.decision_radius.catalogue import Population, STUDY, TABLES, inputs, kernels
from backend.decision_radius.check import independent
from backend.decision_radius.fixed import exposure, geometry
from backend.servicing.records import read
from backend.servicing.service import timeline


class Catalogue(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.frames, cls.catalogs, cls.images = inputs()
        cls.pop = Population.load("NGC6426", cls.catalogs["NGC6426"])

    def test_kernel_units_and_magnitude(self):
        angles = np.array([[0.0, 0.0], [0.3, 0.0]])
        par, e, n = kernels(angles, np.array([18.0, 20.0]))
        np.testing.assert_allclose(par.diagonal(), [0.00012, 0.00036])
        self.assertAlmostEqual(e[0, 1], 1e-6 * (200 + 300 * np.exp(-0.3 / 12)))
        self.assertAlmostEqual(
            par[1, 0], 1e-6 * (25 + 70 * np.exp(-0.01 - (0.3 / 50) ** 2))
        )
        np.testing.assert_equal(e, n)

    def test_representer_matches_joint_sky_covariance(self):
        pop = self.pop
        ix = np.array([0, 5, 12, 95])
        j = pop.differential(ix, 55047.61)
        v = np.arange(8).reshape(4, 2) - 2
        u = np.zeros((len(pop.field.cov), 5))
        u[ix] = np.einsum("ijk,ij->ik", j, v)
        left = np.einsum("ijk,ik->ij", j, pop.action(u)[ix])
        right = pop.sky_cov(ix, j) @ v.ravel()
        np.testing.assert_allclose(left.ravel(), right, rtol=1e-12, atol=1e-12)

    def test_no_implicit_identity_coercion(self):
        i = int(self.pop.field.catalog.ids[0])
        for ids in ([i, i], [i + 1], [2**63 - 1]):
            with self.assertRaises(ValueError):
                self.pop.indices(ids)

    def test_absolute_ellipse_matches_marginals_and_fresh_solve(self):
        meta, cells = read(TABLES, self.frames[0], self.catalogs["NGC6426"])
        args = exposure(self.pop, cells, self.images[0])
        usable, ix, _, j = args
        sigma = np.sqrt(self.pop.sky_cov(ix, j, spatial=False).diagonal())
        np.testing.assert_allclose(
            sigma,
            np.vstack([s.sigma for s in usable.values()]).ravel(),
            atol=5.1e-8,
            rtol=0,
        )
        rows, _ = geometry(self.pop, *args, "joint")
        # Direct one-row optimum, reconstructed without the integer estimator.
        s = cells[1]
        x = np.column_stack([np.ones(len(s.ids)), s.idc])
        w = np.linalg.lstsq(x[s.references].T, x[s.checks][9], rcond=None)[0]
        a = np.zeros((len(ix), 2))
        a[np.flatnonzero(s.references), 1] = w
        a[np.flatnonzero(s.checks)[9], 1] = -1
        nominal = w @ s.sky[s.references, 1] - s.sky[s.checks, 1][9]
        var = a.ravel() @ self.pop.sky_cov(ix, j) @ a.ravel()
        self.assertAlmostEqual((nominal - 25) / np.sqrt(var), 1.27442709, places=6)
        self.assertFalse(rows[1].passes)

    def test_wrong_dimension_and_missing_observation(self):
        with self.assertRaises(ValueError):
            self.pop.moved(np.zeros((1, 5)))
        z = np.zeros((len(self.pop.field.cov), 5))
        z[0, 1] = np.nan
        with self.assertRaises(ValueError):
            self.pop.moved(z)

    def test_proper_motion_moves_same_identity_twice(self):
        c = self.pop.field.catalog
        step = np.zeros((len(c.ids), 5))
        step[0, 4] = 1
        moved = self.pop.moved(step).catalog
        self.assertEqual(c.ids.tolist(), moved.ids.tolist())
        for t in (55047.6, 55047.61):
            observed = (moved.sky_at(t) - c.sky_at(t))[:, 1] * 3_600_000
            self.assertLess(observed[0], -6)
            self.assertEqual(np.count_nonzero(observed), 1)


class Decisions(unittest.TestCase):
    def test_control_equality_is_a_failure(self):
        chip = {
            "chip": 1,
            "state": "measured",
            "matches": {"score": {"accepted": 40, "other": 97}},
            "displaced": {"accepted": 4, "other": 133},
        }
        _, good, _, accepted = independent(
            b"", {"chips": [chip], "headers": {"EXPEND": 1}}, 0
        )
        self.assertFalse(good or accepted)

    def test_equal_time_and_score_pass(self):
        for change, expected in [(0, "in_window"), (1e-5, "late")]:
            img = {
                "name": "a",
                "field": "B",
                "index": 0,
                "state": "covered",
                "start_mjd": 0,
                "end_mjd": (900 + change) / 86400,
                "chips": {
                    k: {"scores_mas": {"idc_affine": {"max": 25}}} for k in ("1", "2")
                },
            }
            verdict = timeline([img], "idc_affine")["thresholds_mas"]["25"]
            self.assertEqual(verdict["clocks"]["900"]["state"], expected)

    def test_selection_clock_and_repair_counts(self):
        f = json.loads((STUDY / "fixed.json").read_bytes())
        extra = [x for x in f["images"] if "additional_edges" in x]
        edge = [x for x in extra if x["edge_only"]]
        timely = [x for x in edge if x["end_s"] <= 900]
        survive = [
            x
            for x in timely
            if x["control"] and x["score"]["both"]["joint"]["state"] == "exit"
        ]
        self.assertEqual(list(map(len, [extra, edge, timely, survive])), [14, 12, 6, 5])
        self.assertEqual(
            len({x["field"] for x in survive if not f["fields"][x["field"]]["accept"]}),
            3,
        )

    def test_every_change_has_a_replayed_witness(self):
        d = json.loads((STUDY / "trials/summary.json").read_bytes())
        self.assertEqual(
            {k for k, u in d.items() if u["original"] != u["accept"]},
            {"ic-exit", "ngc-entry", "ic-motion", "ngc-motion"},
        )
        self.assertEqual(len(d), 16)
        self.assertTrue(all(len(v["images"]) == 2 for v in d.values()))

    def test_no_false_edge_certification(self):
        r = json.loads((STUDY / "evidence.json").read_bytes())
        self.assertEqual(r["masked"]["false_pass"], 1)
        self.assertEqual(r["precision"]["NGC6426"]["axis"], "N")
