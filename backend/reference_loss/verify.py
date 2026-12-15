"""Check ambiguity witnesses. Independent rational oracle for nominal designs."""

from fractions import Fraction as Q
from itertools import combinations, product

from backend.calibration.fields import basis, evaluate
from backend.calibration.geometry import weights, fit, quadratic_max
from backend.exposures.sample import require


def check_witness(points, degree, k, record):
    """Verify an actual common report in two incompatible worlds."""
    require(record["k"] == k and type(k) is int and k in range(5), "wrong loss count")
    rows = record["rows"]
    require(
        len(set(rows)) == len(rows) == 9 - k and set(rows) <= set(range(9)),
        "invalid common rows",
    )
    terms = basis(degree)
    field = dict(zip(terms, map(Q, record["field"]), strict=True))
    target = tuple(map(Q, record["target"]))
    require(
        len(target) == 2 and all(0 <= p <= 1 for p in target), "target outside chip"
    )
    peak = abs(evaluate(field, target))
    require(peak > 0 and peak == quadratic_max(field), "invalid extremum")
    values = [evaluate(field, p) for p in points]
    if record["status"] == "unbounded":
        require(
            record["gain"] is None and all(values[i] == 0 for i in rows),
            "invalid null field",
        )
        return
    require(
        record["status"] == "finite" and Q(record["gain"]) == peak, "incorrect gain"
    )
    require(all(abs(values[i]) <= 1 for i in rows), "invalid slab")
    other = sorted(set(range(9)) - set(rows))
    # Explicitly verify every decomposition k = s + 2t on this witness.
    for faults in range(k // 2 + 1):
        common = {i: Q(0) for i in rows}
        common.update({i: values[i] for i in other[:faults]})
        common.update({i: -values[i] for i in other[faults : 2 * faults]})
        require(len(common) == 9 - (k - 2 * faults), "missing reports")
        for sign in (-1, 1):
            bad = sum(abs(y - sign * values[i]) > 1 for i, y in common.items())
            require(bad <= faults, "invalid common record")


def oracle(points, degree):
    """Use the preceding study's Fraction normal-equation solves, no integer elimination."""
    d = len(basis(degree))
    limit = [Q(0)] * 5
    for indices in combinations(range(9), d):
        response = weights(tuple(points[i] for i in indices), degree)
        if response is None:
            continue
        remaining = sorted(set(range(9)) - set(indices))
        for signs in product((1, -1), repeat=d - 1):
            field = fit(response, (1,) + signs)
            violations = sum(abs(evaluate(field, points[i])) > 1 for i in remaining)
            if violations < len(limit):
                limit[violations] = max(limit[violations], quadratic_max(field))
    for k in range(5):
        if any(weights(group, degree) is None for group in combinations(points, 9 - k)):
            return limit[:k] + [None] * (5 - k)
        if k:
            limit[k] = max(limit[k - 1], limit[k])
    return limit
