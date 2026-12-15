"""Geometry-only proposal. A separate standard-library calculation certifies the result."""

import json
from itertools import combinations, product
from random import Random

import numpy as np

SEED = 17018
TRIALS = 12288
SUBSETS = np.array(list(combinations(range(9), 6)))


def candidate(rng):
    points = []
    for _ in range(128):
        x, y = rng.randint(4, 60), rng.randint(4, 60)
        if all((x - u) ** 2 + (y - v) ** 2 >= 18**2 for u, v in points):
            points.append((x, y))
            if len(points) == 9:
                return points
    return None


def basis(points):
    x, y = np.array(points, dtype=float).T / 32 - 1
    return np.column_stack([np.ones_like(x), x, y, x * x, x * y, y * y])


def propose():
    rng = Random(SEED)
    targets = basis(list(product((0, 32, 64), repeat=2)))
    best = float("inf")
    incomplete = singular = 0
    retained = None
    for trial in range(TRIALS):
        layout = candidate(rng)
        if layout is None:
            incomplete += 1
            continue
        designs = basis(layout)[SUBSETS]
        try:
            inverses = np.linalg.inv(designs)
        except np.linalg.LinAlgError:
            singular += 1
            continue
        value = float(np.abs(targets @ inverses).sum(axis=2).max())
        if value < best:
            retained = {"points": layout, "screen": value, "trial_zero_based": trial}
            best = value
    if retained is None:
        raise ValueError("no candidates")
    return {
        "seed": SEED,
        "trials": TRIALS,
        "incomplete": incomplete,
        "numerically_singular": singular,
        "denominator": 64,
        **retained,
    }


if __name__ == "__main__":
    print(json.dumps(propose(), sort_keys=True, indent=2, allow_nan=False))
