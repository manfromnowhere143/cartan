"""Exact controls for RESULT.md; no hardware parameters or general optimizer."""
from fractions import Fraction as F
from pathlib import Path
import hashlib
import json


def matvec(a, x):
    return [sum(v * z for v, z in zip(row, x)) for row in a]


def transpose(a):
    return list(map(list, zip(*a)))


def subtract_identity(a):
    return [[F(i == j) - x for j, x in enumerate(row)]
            for i, row in enumerate(a)]


def solve(a, b):
    """Gauss-Jordan elimination, independent of scalar Schur formulas."""
    n = len(b)
    aug = [[F(v) for v in row] + [F(v)] for row, v in zip(a, b)]
    for col in range(n):
        pivot = next((i for i in range(col, n) if aug[i][col]), None)
        if pivot is None:
            return None
        aug[col], aug[pivot] = aug[pivot], aug[col]
        scale = aug[col][col]
        aug[col] = [v / scale for v in aug[col]]
        for i in range(n):
            if i != col:
                scale = aug[i][col]
                aug[i] = [x - scale * y for x, y in zip(aug[i], aug[col])]
    return [row[-1] for row in aug]


def certificate(s, g, w):
    ws = matvec(transpose(s), w)
    demand = sum(x * y for x, y in zip(w, g))
    assert all(x >= 0 for x in w)
    assert all(x <= 0 for x in ws)
    assert demand > 0
    return {"weights": w, "weighted_columns": ws, "weighted_demand": demand}


def encode(x):
    if isinstance(x, F):
        return str(x)
    if isinstance(x, dict):
        return {k: encode(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [encode(v) for v in x]
    return x


def main():
    # Predeclared rational controls of equations (5)/(6), not a parameter sweep.
    fixtures = [
        ("productive_helper", F(1, 2), F(1, 2), F(1, 2), F(1, 4), True),
        ("critical_helper_feedback", F(1, 2), F(1, 2), F(1, 2), F(1, 2), False),
        ("supercritical_helper_feedback", F(1, 2), F(3, 4), F(3, 4), F(1, 2), False),
        ("helper_itself_unproductive", F(0), F(1, 4), F(1, 4), F(5, 4), False),
        ("primary_itself_unproductive", F(1), F(1, 4), F(1, 4), F(0), False),
        ("one_way_helper", F(1, 2), F(0), F(1, 2), F(1, 4), True),
    ]
    cases = []
    for name, p, beta, gamma, delta, expected in fixtures:
        a = [[p, beta], [gamma, delta]]
        s = subtract_identity(a)
        b = [F(1), F(1)]
        direct = solve(s, b)
        condition = p < 1 and delta < 1 and beta * gamma < (1 - p) * (1 - delta)
        assert condition == expected
        item = {"name": name, "consumption_matrix": a, "demand": b,
                "balance_feasible": expected, "direct_equality_solution": direct}
        if expected:
            schur = p + beta * gamma / (1 - delta)
            primary = (b[0] + beta * b[1] / (1 - delta)) / (1 - schur)
            helper = (b[1] + gamma * primary) / (1 - delta)
            assert direct == [primary, helper]
            assert all(v >= 0 for v in direct)
            assert matvec(s, direct) == b
            item["schur_solution"] = [primary, helper]
            item["full_balance_residual"] = [F(0), F(0)]
        else:
            if p >= 1:
                w = [F(1), F(0)]
            elif delta >= 1:
                w = [F(0), F(1)]
            else:
                w = [gamma, 1 - p]
            item["dual_exclusion"] = certificate(s, b, w)
        cases.append(item)

    # A globally supercritical matrix must NOT reject an unneeded disconnected block.
    a = [[F(1, 2), F(0)], [F(0), F(3, 2)]]
    b = [F(1), F(0)]
    z = [F(2), F(0)]
    assert matvec(subtract_identity(a), z) == b
    unused = {"matrix": a, "demand": b, "feasible_rates": z,
              "reject_global_spectral_radius_rule_without_active_demand": True}

    # Check the finite bound, changed reserve, and units using the same witness.
    s = [[F(1, 2), F(-1, 2)], [F(-1, 2), F(1, 2)]]
    g, w, q0 = [F(1), F(1)], [F(1), F(1)], [F(3), F(5)]
    cert = certificate(s, g, w)
    weighted_q = sum(x * y for x, y in zip(w, q0))
    bounds = [(weighted_q + extra) / cert["weighted_demand"] for extra in (F(0), F(2))]
    assert bounds == [F(4), F(5)]
    units = [F(7), F(2, 3)]
    s_scaled = [[units[i] * x for x in row] for i, row in enumerate(s)]
    g_scaled = [u * x for u, x in zip(units, g)]
    q_scaled = [u * x for u, x in zip(units, q0)]
    w_scaled = [x / u for x, u in zip(w, units)]
    cert_scaled = certificate(s_scaled, g_scaled, w_scaled)
    assert cert_scaled["weighted_columns"] == cert["weighted_columns"]
    assert cert_scaled["weighted_demand"] == cert["weighted_demand"]
    assert sum(x * y for x, y in zip(w_scaled, q_scaled)) == weighted_q

    # A real restoration action invalidates the old certificate: do not overclaim it.
    restoration = [F(1), F(0)]
    assert sum(x * y for x, y in zip(w, restoration)) > 0

    # Physical service constraints remain necessary after balance feasibility.
    z = cases[0]["schur_solution"]
    exact_duration = [F(1, 20), F(1, 16)]  # mathematical capacity-boundary control
    overloaded = [F(1, 10), F(1, 16)]
    assert sum(x * y for x, y in zip(exact_duration, z)) == 1
    assert sum(x * y for x, y in zip(overloaded, z)) > 1

    result = encode({
        "scope": "Exact verification of analytical balance identities and exclusion controls; no physical parameters, optimal hardware or timed viability certificate",
        "cases": cases, "inactive_block_control": unused,
        "finite_reserve_control": {"certificate": cert, "q0": q0,
                                   "extra_weighted_capacity": [F(0), F(2)],
                                   "maximum_useful_changes_bound": bounds},
        "unit_scaling_invariant": True, "positive_restoration_breaks_old_certificate": True,
        "rate_capacity_can_reject_productive_balance": True,
        "retained_timing_counterexample": "../renewal-boundaries/RESULT.md, Proposition 1",
    })
    raw = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
    output = Path(__file__).with_name("results.json")
    output.write_bytes(raw)
    print(json.dumps({"status": "pass", "result_sha256": hashlib.sha256(raw).hexdigest()}))


if __name__ == "__main__":
    main()
