"""Archive selection checks available in a standard-library checkout."""

import hashlib
import tempfile
import unittest
from pathlib import Path

from backend.exposures.sample import encoded, inventory, pinned, scoring


class InventoryTests(unittest.TestCase):
    def test_pairs_and_populations(self):
        frames = inventory()
        self.assertEqual(36, len(frames))
        self.assertEqual(5, len({f.program for f in frames}))
        self.assertEqual(6, sum(f.engineering for f in frames))
        self.assertTrue(all(f.engineering for f in frames[:6]))
        for a, b in zip(frames[::2], frames[1::2], strict=True):
            self.assertTrue(a.first and not b.first)
            self.assertEqual((a.partner, b.partner), (b.name, a.name))
            self.assertLess(a.mjd, b.mjd)

    def test_id_is_never_a_float(self):
        identity = 4689614626604064001
        for bad in (-1, 0, True, 2**63, float(identity), str(identity)):
            with self.assertRaises(ValueError):
                scoring(bad)
        for i in range(identity, identity + 50):
            # Powers of 256 are one modulo 3.
            key = hashlib.sha256(("cartan-017:" + str(i)).encode()).digest()
            self.assertEqual(scoring(i), sum(key) % 3 == 0)

    def test_bad_bytes_and_nonfinite_rejected(self):
        with tempfile.TemporaryDirectory() as folder:
            p = Path(folder) / "input"
            p.write_bytes(b"one")
            with self.assertRaisesRegex(ValueError, "input drift"):
                pinned(p, hashlib.sha256(b"two").hexdigest())
        with self.assertRaises(ValueError):
            encoded({"value": float("nan")})
