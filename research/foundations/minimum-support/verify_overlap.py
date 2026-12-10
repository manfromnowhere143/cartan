#!/usr/bin/env python3
"""Exact mathematical witnesses for ADR-014; no fitted or simulated hardware.

Run from any directory; deterministic JSON goes to stdout. Standard library only.
Rational elimination checks geometry-derived ranks; finite rotations independently
exhibit indistinguishable measurements with different task outputs.
"""

from fractions import Fraction as F
from itertools import combinations
import json


def rank(rows):
    a = [[F(x) for x in row] for row in rows]
    if not a:
        return 0
    r = 0
    for c in range(len(a[0])):
        pivot = next((i for i in range(r, len(a)) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        scale = a[r][c]
        a[r] = [x / scale for x in a[r]]
        for i in range(len(a)):
            if i != r:
                scale = a[i][c]
                a[i] = [x - scale * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a):
            break
    return r


def point_map(p):
    x, y, z = p
    return [[1, 0, 0, 0, z, -y],
            [0, 1, 0, -z, 0, x],
            [0, 0, 1, y, -x, 0]]


def observation(points):
    return [row for p in points for row in point_map(p)]


def quarter_turn(p):
    x, y, z = p
    return (x, -z, y)


def norm2(v):
    return sum(F(x) ** 2 for x in v)


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def require(condition, label):
    if not condition:
        raise AssertionError(label)


def main():
    layouts = {
        "single_point": ([(0, 0, 0)], 3),
        "two_points": ([(-1, 0, 0), (1, 0, 0)], 5),
        "five_collinear": ([(i, 0, 0) for i in range(-2, 3)], 5),
        "planar_triangle": ([(0, 0, 0), (1, 0, 0), (0, 1, 0)], 6),
    }
    ranks = {}
    for label, (points, expected) in layouts.items():
        actual = rank(observation(points))
        require(actual == expected, label)
        ranks[label] = actual

    line = layouts["five_collinear"][0]
    h = observation(line)
    service = {}
    for label, point, expected in [
        ("on_axis", (1, 0, 0), True),
        ("off_axis", (0, 1, 0), False),
    ]:
        identifiable = rank(h + point_map(point)) == rank(h)
        require(identifiable == expected, label)
        service[label] = identifiable
    require(all(quarter_turn(p) == p for p in line), "exact invariant points")
    require(quarter_turn((0, 1, 0)) != (0, 1, 0), "exact task ambiguity")

    square = [(0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0)]
    parabola = [(i, i * i, 0) for i in range(-2, 3)]
    loss_results = {}
    for label, points, losses, expected in [
        ("four_points_one_withdrawal", square, 1, 6),
        ("four_points_withdrawal_and_one_loss", square, 2, 5),
        ("five_points_withdrawal_and_one_loss", parabola, 2, 6),
    ]:
        actual = [rank(observation([p for i, p in enumerate(points) if i not in d]))
                  for d in combinations(range(len(points)), losses)]
        require(all(r == expected for r in actual), label)
        loss_results[label] = {"surviving_ranks": sorted(set(actual)),
                               "loss_sets_exhausted": len(actual)}
    require(rank(observation([])) == 0, "shared carrier removed")

    a = F(1, 100)  # normalized witness only, not a physical tolerance
    thin = [(F(0), F(0), F(0)), (F(1), F(0), F(0)), (F(0), a, F(0))]
    rotated = [quarter_turn(p) for p in thin]
    midpoint = [tuple((x + y) / 2 for x, y in zip(p, q))
                for p, q in zip(thin, rotated)]
    noise_a = [sub(y, p) for y, p in zip(midpoint, thin)]
    noise_b = [sub(y, p) for y, p in zip(midpoint, rotated)]
    require(sum(map(norm2, noise_a)) == a * a / 2, "noise bound A")
    require(sum(map(norm2, noise_b)) == a * a / 2, "noise bound B")
    require(rank(observation(thin)) == 6, "thin full rank")
    task_separation2 = norm2(sub(quarter_turn((0, 1, 0)), (0, 1, 0)))
    require(task_separation2 == 2, "large task separation")

    report = {
        "schema": "cartan.adr014.exact-witnesses.v1",
        "evidence_class": "exact mathematical checks, not physical validation",
        "coordinates": "dimensionless rational witnesses; no hardware parameters",
        "methods": ["rational row elimination", "explicit proper finite rotation",
                    "exhaustion of declared individual point-loss sets"],
        "ranks": ranks,
        "task_identifiability_for_collinear_points": service,
        "finite_rotation_counterexample": "identical point observations, changed off-axis task",
        "loss_sets": loss_results,
        "all_points_on_removed_common_carrier_rank": 0,
        "full_rank_but_ambiguous_with_bounded_noise": {
            "a": str(a), "stacked_noise_norm_squared_each": str(a * a / 2),
            "service_separation_squared": str(task_separation2),
            "observations": "same exact midpoint under both poses"
        },
        "limitations": ["no deformation or dynamics model", "no bearing-only inference",
                        "no probability law", "no hardware or comparative advantage"],
        "status": "all declared witnesses verified"
    }
    print(json.dumps(report, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
