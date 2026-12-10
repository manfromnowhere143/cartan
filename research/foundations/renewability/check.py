"""Exact mathematical controls for ADR-013; no hardware parameters or simulation.

Run with Python 3.11+ and the standard library. All finite-grid values are
dimensionless algebra/time-index examples. The proofs and physical limitations
are in principles.md; these checks do not establish their physical assumptions.
"""

from fractions import Fraction
from itertools import product
import json


def successors(state, lifetime_a, lifetime_b, duration_a, duration_b,
               independent_support=True):
    """An entire renewal, not a zero-time state reset: supporter ages throughout."""
    if not independent_support:
        return ()
    age_a, age_b = state
    result = []
    if age_b + duration_a <= lifetime_b:
        result.append(("renew_A", (0, age_b + duration_a)))
    if age_a + duration_b <= lifetime_a:
        result.append(("renew_B", (age_a + duration_b, 0)))
    return tuple(result)


def finite_graph_check(lifetime_a, lifetime_b, duration_a, duration_b,
                       independent_support=True):
    """Build reachable states, then prune states with no surviving successor.

    A surviving finite directed graph has a cycle. A cycle must contain both
    renewal labels: repeating only one increases the other's age strictly.
    No idle edge or age reset by identity is permitted.
    """
    initial = (0, 0)
    todo, graph = [initial], {}
    while todo:
        state = todo.pop()
        if state in graph:
            continue
        edges = successors(state, lifetime_a, lifetime_b, duration_a, duration_b,
                           independent_support)
        graph[state] = edges
        todo.extend(next_state for _, next_state in edges if next_state not in graph)
    retained = set(graph)
    while True:
        next_retained = {
            state for state in retained
            if any(target in retained for _, target in graph[state])
        }
        if next_retained == retained:
            break
        retained = next_retained
    return initial in retained, len(graph)


def capability_closure(seed):
    """Optimistic non-consuming capability closure, not a physical scheduler."""
    current = set(seed)
    while True:
        updated = current | ({"A"} if "B" in current else set())
        updated |= {"B"} if "A" in current else set()
        if updated == current:
            return sorted(current)
        current = updated


def run():
    comparisons = []
    for la, lb, da, db in product(range(1, 5), repeat=4):
        observed, states = finite_graph_check(la, lb, da, db)
        expected = la >= db and lb >= da
        if observed != expected:
            raise AssertionError((la, lb, da, db, observed, expected))
        comparisons.append((expected, states))

    # Same lifetime/duration inventory, but removal disables shared support.
    independent, _ = finite_graph_check(2, 2, 1, 1, True)
    shared, _ = finite_graph_check(2, 2, 1, 1, False)
    assert independent and not shared
    equality, _ = finite_graph_check(1, 1, 1, 1)
    assert equality  # Exact model boundary, explicitly zero margin.

    # Compare stored-energy difference with the reduced expression using exact
    # rationals. These are algebra controls, not selected capacitor specifications.
    capacitor_cases = []
    for c1, c2, v1, v2 in [(1, 1, 1, 0), (2, 3, -1, 2), (1, 3, 2, 2)]:
        c1, c2, v1, v2 = map(Fraction, (c1, c2, v1, v2))
        vf = (c1 * v1 + c2 * v2) / (c1 + c2)
        initial = (c1 * v1**2 + c2 * v2**2) / 2
        final = (c1 + c2) * vf**2 / 2
        loss = c1 * c2 * (v1 - v2)**2 / (2 * (c1 + c2))
        assert c1 * v1 + c2 * v2 == (c1 + c2) * vf
        assert initial - final == loss and loss >= 0
        capacitor_cases.append({
            "normalized_inputs": list(map(str, (c1, c2, v1, v2))),
            "final_voltage": str(vf), "energy_converted_to_heat": str(loss),
        })

    closures = {name: capability_closure(seed) for name, seed in {
        "neither_tool": set(), "only_energy": {"energy"},
        "external_A": {"A"}, "external_B": {"B"},
    }.items()}
    assert closures == {
        "neither_tool": [], "only_energy": ["energy"],
        "external_A": ["A", "B"], "external_B": ["A", "B"],
    }
    return {
        "mode": "exact_mathematical_controls",
        "physical_validation": False,
        "novelty_established": False,
        "normalized_duration_lifetime_grid": [1, 2, 3, 4],
        "graph_vs_derived_condition": {
            "comparisons": len(comparisons),
            "supported": sum(row[0] for row in comparisons),
            "unsupported": sum(not row[0] for row in comparisons),
            "max_reachable_states": max(row[1] for row in comparisons),
            "mismatches": 0,
        },
        "same_inventory_support_control": {
            "independent_support": independent,
            "shared_dependency_unavailable_during_renewal": shared,
            "scope": "Different declared physical prerequisites; no hardware tested",
        },
        "equality_case": {"model_supported": equality, "lifetime_margin": 0},
        "capacitor_energy_controls": capacitor_cases,
        "capability_closure": closures,
        "limits": [
            "Known state, no faults, complete mutual-support primitives assumed",
            "Fresh replacements and energy available; their cost is not evaluated",
            "No geometry, sensing, hardware wear law or physical service verified",
            "Finite checks support the stated derivation; they are not its proof",
            "Algorithms and derivation share an author/session, not external review",
        ],
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2, sort_keys=True))
