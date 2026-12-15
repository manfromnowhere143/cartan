"""A positive fixture is deliberately easier than an actual observation."""

import unittest

from backend.exposures.report import summarize


def trial():
    cells = {}
    frames = []
    for i in range(30):
        chips = []
        for chip in (1, 2):
            scores = {}
            for name, level in (("original_quadratic", 2.0), ("wider_quadratic", 1.0)):
                scores[name] = dict.fromkeys(
                    ("maximum", "p90", "median", "edge_maximum", "edge_p90"), level
                )
            cells[str(i), chip] = {
                "program": str(i // 6 if i < 18 else 3),
                "first": i % 2 == 0,
                "partner": str(i ^ 1),
                "incomplete": [],
                "scores": {"measured": scores, "model": scores},
                "targets": 40,
                "pool": 20,
                "outer": 8,
            }
            chips.append(
                {
                    "state": "measured",
                    "matches": {
                        "reference": {"accepted": 20},
                        "score": {"accepted": 40},
                    },
                    "displaced": {"faint": 39, "accepted": 1},
                }
            )
        frames.append({"chips": chips})
    return cells, frames


class DecisionTests(unittest.TestCase):
    def test_per_program_and_missing(self):
        cells, frames = trial()
        positive = summarize(cells, frames, False)
        self.assertTrue(all(positive["conditions"].values()))
        for (name, chip), cell in cells.items():
            if int(name) < 6:
                cell["scores"]["measured"]["wider_quadratic"]["maximum"] = 4.0
        result = summarize(cells, frames, False)
        self.assertLess(
            result["measured_outcome"]["differences"]["maximum"]["cell_median"], 0
        )
        self.assertFalse(result["conditions"]["maximum_in_every_program"])
        self.assertEqual(result["decision"], "withhold preference")
        cells["0", 1] = {"first": True, "incomplete": ["missing"]}
        self.assertFalse(summarize(cells, frames, False)["conditions"]["complete"])

    def test_displaced_denominator_and_strict_threshold(self):
        cells, frames = trial()
        for f in frames:
            for chip in f["chips"]:
                chip["displaced"] = {"accepted": 3, "faint": 27, "outside_shift": 10}
        self.assertFalse(
            summarize(cells, frames, False)["conditions"]["displaced_control"]
        )

    def test_strict_pair_majority(self):
        cells, frames = trial()
        for (name, chip), cell in cells.items():
            if chip == 1 and cell["first"]:
                cell["scores"]["measured"]["wider_quadratic"]["maximum"] = 2.0
        result = summarize(cells, frames, False)
        self.assertEqual(
            result["measured_outcome"]["differences"]["maximum"]["repeated"][
                "wider/wider"
            ],
            15,
        )
        self.assertFalse(result["conditions"]["repeats"])
