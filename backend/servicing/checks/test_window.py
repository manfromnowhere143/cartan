import unittest
from unittest.mock import patch

import numpy as np

from backend.exposures.photometry import Image
from backend.servicing.association import associate
from backend.servicing.sample import LOG
from backend.servicing.window import compare_fields, source


class SearchBoundary(unittest.TestCase):
    def test_truncated_wings_and_true_offset(self):
        # A broad, bright Gaussian produces an apparently strong mode at
        # the edge of a box even when every maximum is outside that box.
        y, x = np.mgrid[-40:41, -40:41]
        profile = 1e5 * np.exp(-((x + 15) ** 2 + (y - 9) ** 2) / 18)
        pixels = np.tile(profile, (4, 6))
        image = Image(pixels, np.ones_like(pixels), np.zeros_like(pixels, dtype=int), 2)
        u, v = np.meshgrid(40 + 81 * np.arange(6), 40 + 81 * np.arange(4))
        predicted = np.column_stack([u.ravel(), v.ravel()])
        original, details = associate(image, predicted)
        self.assertEqual(details["support"], 24)
        np.testing.assert_array_equal(original, [-8, 8])
        for method in ("boundary", "broad"):
            recovered, proof = associate(image, predicted, method)
            self.assertEqual(proof["support"], 24)
            np.testing.assert_array_equal(recovered, [-15, 9])

    def test_threshold_and_fallback(self):
        for delta, wanted in (
            ([7, 0], "broad"),
            ([0, -7], "broad"),
            ([-6.99, 3], "original"),
        ):
            self.assertEqual(
                source({"search": {"search_px": 8}, "shift": delta}), wanted
            )
        self.assertEqual(source({"search": {"search_px": 40}}), "broad")

    def test_boundary_failure_cannot_use_original(self):
        with (
            patch(
                "backend.servicing.association.coarse",
                return_value=(np.array([7.0, 1.0]), 29),
            ),
            patch("backend.servicing.association.peaks", return_value=[]),
        ):
            self.assertIsNone(associate(None, np.zeros((20, 2)), "boundary")[0])

    def test_untriggered_branch(self):
        with (
            patch(
                "backend.servicing.association.coarse",
                return_value=(np.array([6.99, -1.0]), 21),
            ),
            patch(
                "backend.servicing.association.peaks",
                side_effect=AssertionError("broad invoked"),
            ),
        ):
            self.assertEqual(associate(None, None, "boundary")[1]["search_px"], 8)

    def test_design_never_counts(self):
        def item(covered, calls):
            return {
                "covered": covered,
                "by_900s": False,
                "broad_calls": calls,
                "missing": [],
            }

        fields = {
            name: {
                "original": item([], 2),
                "boundary": item([name], 5),
                "broad": item([name], 10),
            }
            for name in LOG
        }
        test = compare_fields(fields)
        self.assertNotIn("NGC6426", test["gaining_fields"])
        self.assertTrue(test["advance_for_testing"])
        fields["NGC7006"]["original"]["by_900s"] = True
        self.assertFalse(compare_fields(fields)["advance_for_testing"])
        fields["NGC7006"]["original"]["by_900s"] = False
        fields["NGC7006"]["broad"]["covered"].append("miss")
        self.assertFalse(compare_fields(fields)["advance_for_testing"])
