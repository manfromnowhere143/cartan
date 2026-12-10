"""ECA-1: exact constructed worlds, not a spacecraft simulation or controller."""

from dataclasses import dataclass
from fractions import Fraction as F
from functools import lru_cache
from itertools import combinations, product
import json


@dataclass(frozen=True, order=True)
class World:
    shared: F
    contact_b: F = F(1)
    sink: F = F(0)


@dataclass(frozen=True)
class Evidence:
    epoch: str
    worlds: tuple[World, ...]


LIMIT_A, LIMIT_B = F(10), F(11, 2)
PROBES = ((F(0), 1), (F(1), 2), (F(2), 3))
CATALOGUE = tuple(World(r, F(1), s) for r, s in product((F(1, 4), F(3, 4)), (F(0), F(1))))


def temperatures(world, load_a):
    base = world.sink + world.shared * (load_a + 2)
    return base + load_a, base + world.contact_b * 2


def compliant(world, load_a):
    a, b = temperatures(world, load_a)
    return a <= LIMIT_A and b <= LIMIT_B


def classify(worlds, load_a):
    if not worlds:
        return "invalid"
    verdicts = {compliant(w, load_a) for w in worlds}
    if verdicts == {True}:
        return "supported"
    if verdicts == {False}:
        return "contradicted"
    return "unresolved"


def assess(evidence, installed_epoch, load_a):
    if evidence.epoch != installed_epoch:
        return "invalid"
    return classify(evidence.worlds, load_a)


def observe(worlds, probe, value):
    """Exact noiseless observation model, with no access to adjudication truth."""
    return tuple(w for w in worlds if temperatures(w, probe)[1] == value)


def admissible(worlds, probe):
    return bool(worlds) and all(compliant(w, probe) for w in worlds)


@lru_cache(None)
def plan(worlds, target, remaining=PROBES):
    """Exact finite decision tree; None cost means no resolving policy exists."""
    state = classify(worlds, target)
    if state == "invalid":
        return {"status": state, "cost": None}
    if state != "unresolved":
        return {"status": state, "cost": 0}
    choices = []
    for probe, cost in remaining:
        if not admissible(worlds, probe):
            continue
        possible_values = sorted({temperatures(w, probe)[1] for w in worlds})
        rest = tuple(p for p in remaining if p[0] != probe)
        branches = {str(y): plan(observe(worlds, probe, y), target, rest) for y in possible_values}
        if any(b["cost"] is None for b in branches.values()):
            continue
        choices.append({"status": state, "probe": str(probe),
                        "cost": cost + max(b["cost"] for b in branches.values()),
                        "branches": branches})
    if not choices:
        return {"status": state, "cost": None}
    return min(choices, key=lambda c: (c["cost"], F(c["probe"])))


def subsets(worlds):
    for n in range(1, len(worlds) + 1):
        yield from combinations(worlds, n)


def serialized_world(w):
    return {"shared_K_per_W": str(w.shared), "contact_b_K_per_W": str(w.contact_b),
            "sink_offset_K": str(w.sink)}


def fixed_policy_run(initial, target, order, truth, budget=None):
    """Separate fixed-policy comparator; truth supplies observations only."""
    worlds, spent, measurements = initial, 0, []
    for probe, cost in order:
        if classify(worlds, target) != "unresolved":
            break
        if not admissible(worlds, probe):
            continue
        if budget is not None and spent + cost > budget:
            break
        value = temperatures(truth, probe)[1]
        worlds = observe(worlds, probe, value)
        spent += cost
        measurements.append({"probe_W": str(probe), "observed_B_K": str(value)})
    return {"decision": classify(worlds, target), "cost": spent, "observations": measurements}


def report():
    low, high = World(F(1, 4)), World(F(3, 4))
    rows = []
    for worlds in subsets(CATALOGUE):
        for target in (F(2), F(4), F(6)):
            rows.append({"worlds": [serialized_world(w) for w in worlds],
                         "target_W": str(target), "decision": classify(worlds, target),
                         "minimum_worst_case_probe_cost": plan(worlds, target)["cost"]})
    sequence = []
    for label, world, q in (("original", low, F(2)), ("first_change", low, F(4)),
                            ("second_change", low, F(6)), ("shared_path_harm", high, F(4)),
                            ("restored_parts_changed_contact", World(F(1, 4), F(3)), F(2))):
        sequence.append({"stage": label, "world": serialized_world(world), "load_A_W": str(q),
                         "temperature_offsets_K": list(map(str, temperatures(world, q))),
                         "decision": classify((world,), q)})
    budget_one = [fixed_policy_run(CATALOGUE, F(6), PROBES, w, budget=1) for w in CATALOGUE]
    conventional = [fixed_policy_run(CATALOGUE, F(6), (PROBES[1],), w) for w in CATALOGUE]
    cheap_first = [fixed_policy_run(CATALOGUE, F(6), PROBES[:2], w) for w in CATALOGUE]
    restored = World(F(1, 4), F(3))
    return {
        "study": "ECA-1", "evidence_class": "constructed exact finite-model calculation",
        "physical_data": False, "source_of_numbers": "evolution-foundations.md, arbitrary research fixture",
        "catalogue": [serialized_world(w) for w in CATALOGUE],
        "decisions": rows, "sequence_witnesses": sequence,
        "endpoint_vs_transition": {"endpoint_6W": classify((low,), F(6)),
                                   "intermediate_steady_stage_14W": classify((low,), F(14))},
        "restoration": {"identity_only_negative_control": classify((low,), F(2)),
                        "old_epoch_evidence": assess(Evidence("original", (low,)), "reinstalled", F(2)),
                        "fresh_reference_world": classify((restored,), F(2))},
        "outside_catalogue": {"decision_using_wrong_catalogue": classify((low,), F(2)),
                              "actual_constructed_world": classify((restored,), F(2)),
                              "meaning": "Model coverage must be established externally; finite checks cannot detect all unmodeled change."},
        "optimal_plan_target_6W": plan(CATALOGUE, F(6)),
        "conventional_separating_probe": {"probe_W": "1", "worst_case_cost": max(r["cost"] for r in conventional),
                                          "runs": conventional, "same_information": True},
        "cheap_first_worst_case_cost": max(r["cost"] for r in cheap_first),
        "cheap_first_runs": cheap_first,
        "one_unit_budget": budget_one,
        "limitations": ["Exact noiseless sensor and finite catalogue", "Constructed probe costs",
                        "No continuous transient or orbital model", "No useful-output or economic result",
                        "No physical calibration, safety or novelty claim"]}


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True))
