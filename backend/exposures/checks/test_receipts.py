"""Check critical admission failures without depending on an external archive."""

import copy
import tempfile
import unittest
from pathlib import Path

from backend.exposures.records import read_measurement, validate_counts
from backend.exposures.sample import STUDY, inventory


class ReceiptTests(unittest.TestCase):
    def setUp(self):
        self.frame = inventory()[0]
        self.path = STUDY / "measurements"

    def test_unavailable_is_distinct_from_corruption(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            receipt, cells = read_measurement(root, self.frame)
            self.assertFalse(cells)
            self.assertEqual(
                [v["state"] for v in receipt["chips"]], ["unavailable"] * 2
            )
            name = self.frame.name + ".json"
            (root / name).write_bytes((self.path / name).read_bytes())
            with self.assertRaisesRegex(ValueError, "partial"):
                read_measurement(root, self.frame)
            import gzip

            (root / (self.frame.name + ".csv.gz")).write_bytes(
                gzip.compress(b"bad rows")
            )
            with self.assertRaisesRegex(ValueError, "drift"):
                read_measurement(root, self.frame)

    def test_rejected_sources_cannot_disappear(self):
        receipt, cells = read_measurement(self.path, self.frame)
        first = receipt["chips"][0]
        for key in ("selection", "matches", "displaced"):
            change = copy.deepcopy(first)
            if key == "selection":
                change[key]["eligible"] += 1
            elif key == "matches":
                change[key]["score"]["accepted"] += 1
            else:
                change[key]["accepted"] = 1 + change[key].get("accepted", 0)
            with self.assertRaises(ValueError):
                validate_counts(change, cells[2])
