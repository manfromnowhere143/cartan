import csv
import gzip
import io
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from backend.exposures.sample import digest, encoded
from backend.servicing.records import read
from backend.servicing.sample import ROOT, inventory
from backend.servicing.window import same_detector


class MeasurementReceipts(unittest.TestCase):
    def setUp(self):
        frames, catalogs = inventory()
        self.frame = frames[0]
        self.catalog = catalogs[self.frame.field]
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.path = Path(work.name)
        self.receipt = self.path / (self.frame.name + ".json")
        self.table = self.path / (self.frame.name + ".csv.gz")
        for file in (self.receipt, self.table):
            shutil.copyfile(ROOT / "measurements" / file.name, file)

    def load(self, method="original"):
        return read(self.path, self.frame, self.catalog, method)

    def change_receipt(self, change):
        info = json.loads(self.receipt.read_bytes())
        change(info)
        self.receipt.write_bytes(encoded(info))

    def change_table(self, change):
        values = list(
            csv.reader(
                io.StringIO(gzip.decompress(self.table.read_bytes()).decode("ascii"))
            )
        )
        change(values)
        text = io.StringIO()
        csv.writer(text, lineterminator="\n").writerows(values)
        raw = text.getvalue().encode("ascii")
        self.change_receipt(lambda meta: meta.update(table_sha256=digest(raw)))
        self.table.write_bytes(gzip.compress(raw, mtime=0))

    def test_missing_input_differs_from_incomplete_export(self):
        self.table.unlink()
        with self.assertRaisesRegex(ValueError, "partial observation"):
            self.load()
        self.receipt.unlink()
        self.assertEqual(self.load(), (None, {}))

    def test_wrong_product_or_clock(self):
        self.change_receipt(
            lambda r: r["headers"].update(EXPEND=r["headers"]["EXPSTART"])
        )
        with self.assertRaisesRegex(ValueError, "clock mismatch"):
            self.load()

    def test_wrong_branch(self):
        with self.assertRaisesRegex(ValueError, "search policy"):
            self.load("broad")

    def test_pair_requires_same_transport(self):
        a, _ = self.load()
        b = {**a, "gzip_sha256": "0" * 64}
        with self.assertRaisesRegex(ValueError, "unpaired input"):
            same_detector(a, b)

    def test_table_byte_drift(self):
        self.table.write_bytes(gzip.compress(b"not the original table"))
        with self.assertRaisesRegex(ValueError, "table mismatch"):
            self.load()

    def test_reused_identity_after_rehashing(self):
        def swap(rows):
            rows[2][1] = rows[1][1]

        self.change_table(swap)
        with self.assertRaisesRegex(ValueError, "duplicate identity"):
            self.load()

    def test_bad_uncertainty_after_rehashing(self):
        def swap(rows):
            rows[1][10] = "nan"

        self.change_table(swap)
        with self.assertRaisesRegex(ValueError, "incomplete star"):
            self.load()

    def test_break_reference_assignment(self):
        def swap(meta):
            tally = meta["chips"][0]["matches"]["score"]
            tally["accepted"] -= 1
            tally["shape"] = tally.get("shape", 0) + 1

        self.change_receipt(swap)
        with self.assertRaisesRegex(ValueError, "role mismatch"):
            self.load()

    def test_reversal_tied_to_design_field(self):
        record = json.loads((ROOT / "images.json").read_bytes())[0]
        self.assertEqual(record["name"], self.frame.name)
        first, second = [record["chips"][k] for k in ("1", "2")]
        self.assertLess(first["post_minus_pre_mas"]["max"], 0)
        self.assertEqual(first["catalogue"]["state"], "stable")
        self.assertGreater(second["post_minus_pre_mas"]["max"], 0)
        self.assertEqual(second["catalogue"]["state"], "reversed")
        witness = second["catalogue"]["refit_mas"]
        self.assertGreater(witness["pre"], witness["post"])
