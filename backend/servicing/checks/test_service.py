import unittest
from types import SimpleNamespace

from backend.servicing.service import controls, decision, image, timeline


def exposure(index, end, errors, state="covered"):
    return {
        "name": str(index),
        "index": index,
        "field": "one",
        "state": state,
        "start_mjd": 55000.0 + (0 if index == 0 else end - 1) / 86400,
        "end_mjd": 55000.0 + end / 86400,
        "chips": {
            str(i + 1): {"scores_mas": {"post": {"max": v}}}
            for i, v in enumerate(errors)
        },
    }


def paired_info(displaced):
    return {
        "headers": {"EXPSTART": 55000.0, "EXPEND": 55000.1},
        "chips": [
            {
                "state": "measured",
                "matches": {"score": {"accepted": 10, "flagged": 20}},
                "displaced": {"accepted": displaced, "distance": 30 - displaced},
            }
            for _ in range(2)
        ],
    }


class ExposureClock(unittest.TestCase):
    def test_worst_chip_and_first_qualifying_exposure(self):
        series = [
            exposure(0, 50, [1.0, 101.0]),
            exposure(1, 800, [8.0, 9.0]),
            exposure(2, 1000, [9.0, 8.0]),
            exposure(3, 1600, [3.0, 4.0]),
        ]
        result = timeline(series, "post")
        self.assertEqual([x["index"] for x in result["best_so_far"]], [0, 1, 3])
        low = result["thresholds_mas"]["5"]
        self.assertEqual(low["first"], "3")
        self.assertEqual(low["clocks"]["900"], {"state": "late", "margin_s": -700.0})
        self.assertEqual(result["thresholds_mas"]["100"]["first"], "1")

    def test_threshold_equality_is_allowed(self):
        r = timeline([exposure(0, 900, [5, 5])], "post")["thresholds_mas"]["5"]
        self.assertEqual(r["clocks"]["900"], {"state": "in_window", "margin_s": 0})

    def test_no_stitching_or_imputed_success(self):
        bad = [
            exposure(0, 50, [2, 3], "incomplete"),
            exposure(1, 200, [1, 2], "control_failed"),
        ]
        self.assertEqual(
            timeline(bad, "post")["thresholds_mas"]["5"]["state"], "no_coverage"
        )
        bad.append(exposure(2, 300, [6, 3]))
        self.assertEqual(
            timeline(bad, "post")["thresholds_mas"]["5"]["state"], "above_tolerance"
        )
        bad.append(exposure(3, 400, [], "missing"))
        self.assertEqual(
            timeline(bad, "post")["thresholds_mas"]["5"]["state"], "missing_evidence"
        )
        bad[0]["start_mjd"] = None
        self.assertEqual(timeline(bad, "post")["state"], "missing_origin")

    def test_reject_ordering(self):
        with self.assertRaises(ValueError):
            timeline([exposure(0, 100, [1, 2]), exposure(1, 90, [1, 2])], "post")
        with self.assertRaises(ValueError):
            timeline([exposure(1, 100, [1, 2])], "post")

    def test_displaced_rate_uses_eligible_denominator(self):
        self.assertFalse(controls(paired_info(1))["passed"])
        self.assertTrue(controls(paired_info(0))["passed"])
        d = paired_info(0)
        d["chips"][0]["displaced"] = {"accepted": 1, "outside_shift": 29}
        self.assertTrue(controls(d)["passed"])
        d["chips"][1]["displaced"] = {"accepted": 0, "outside_shift": 2, "distance": 28}
        self.assertFalse(controls(d)["passed"])

    def test_both_detectors_in_one_frame(self):
        frame = SimpleNamespace(name="a", field="one", index=0)
        chips = {"1": {"state": "covered"}, "2": {"state": "partial"}}
        self.assertEqual(image(frame, paired_info(0), chips)["state"], "incomplete")
        chips["2"]["state"] = "covered"
        self.assertEqual(image(frame, paired_info(1), chips)["state"], "control_failed")
        self.assertEqual(image(frame, paired_info(0), chips)["state"], "covered")

    def test_median_must_keep_its_sign(self):
        fields = {
            i: {
                "covered_images": 1,
                "chip_states": {"covered": 2},
                "covered_effects_mas": {"max": -1.0, "outer": 0.0, "p90": -0.1},
                "covered_catalogue": {"stable": 2},
                "effect_interval_mas": [-2.0, -0.5],
            }
            for i in range(6)
        }
        self.assertEqual(decision(fields)["calibration_preference"], "post")
        fields[0]["effect_interval_mas"] = [-2.0, 0.2]
        self.assertEqual(decision(fields)["calibration_preference"], "withhold")
        fields[0]["effect_interval_mas"] = [-2.0, -0.5]
        fields[0]["covered_images"] = 0
        self.assertEqual(decision(fields)["calibration_preference"], "withhold")
        fields[0]["covered_effects_mas"]["max"] = None
        self.assertIsNone(decision(fields)["field_balanced_post_minus_pre_mas"])
        self.assertFalse(decision(fields)["authority_to_retire_incumbent"])
        self.assertIsNone(decision(fields)["delivery_time_s"])
