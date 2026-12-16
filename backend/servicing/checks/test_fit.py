import unittest

import numpy as np

from backend.exposures.fit import WIDTH
from backend.servicing.compare import evaluate, plate, repeat, static_maps
from backend.servicing.records import Stars


def synthetic(n=160):
    rng = np.random.default_rng(11586)
    pixel = rng.uniform(0, WIDTH, (n, 2))
    model = static_maps(1, pixel)["post"]
    sky = model @ np.array([[49.0, 2.0], [-2.0, 48.0]]) + [120, 440]
    return Stars(
        np.arange(1, n + 1, dtype=np.int64), pixel, sky, sky, sky, np.ones_like(sky)
    )


class PlateFit(unittest.TestCase):
    def test_published_table_origin(self):
        for chip in (1, 2):
            for v in static_maps(chip, np.array([[2047.0, 1023.0]])).values():
                np.testing.assert_array_equal(v, [[0.0, 0.0]])

    def test_solver_and_held_values(self):
        z = synthetic()
        fit = plate(z.pixel, z.sky, z.references, z.checks)
        changed = z.sky.copy()
        changed[z.checks] += 123
        perturbed = plate(z.pixel, changed, z.references, z.checks)
        np.testing.assert_allclose(fit.error - perturbed.error, 123.0)
        np.testing.assert_allclose(
            fit.weights @ z.sky[z.references] - z.sky[z.checks], fit.error, atol=1e-8
        )
        with self.assertRaises(ValueError):
            plate(z.pixel, z.sky, z.references | z.checks, z.checks)

    def test_rank_and_information(self):
        z = synthetic()
        x = z.pixel.copy()
        x[:, 0] = 2 * x[:, 1] + 3
        self.assertIsNone(plate(x, z.sky, z.references, z.checks))
        self.assertEqual(evaluate(synthetic(10), 1)["state"], "insufficient")
        self.assertEqual(repeat(None, z, 1), {"state": "unavailable"})

    def test_known_post_shape(self):
        z = synthetic()
        r = evaluate(z, 1)
        self.assertIn(r["state"], ("covered", "partial"))
        self.assertLess(r["scores_mas"]["post"]["max"], 1e-7)
        self.assertLess(r["post_minus_pre_mas"]["max"], -1)
        self.assertGreater(r["scores_mas"]["raw_affine"]["max"], 100)

    def test_repeat_does_not_use_sky(self):
        a = synthetic()
        b = synthetic()
        b.sky[:] += np.arange(len(b.sky))[:, None] ** 2
        r = repeat(a, b, 1)
        for s in r["scores_rectified_px"].values():
            self.assertLess(s["max"], 1e-9)

    def test_bad_identifier_or_duplicate_peak(self):
        for field in ("ids", "pixel"):
            z = synthetic()
            getattr(z, field)[1] = getattr(z, field)[0]
            with self.assertRaises(ValueError):
                z.__post_init__()
