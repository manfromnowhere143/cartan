"""Exact illustrative RCA-1 calculations. No hardware, network or control interface."""

from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path
from typing import Optional
import argparse
import hashlib
import json


def number(value):
    """Manifest numbers are bounded-length exact strings, never binary floats."""
    if not isinstance(value, str) or not value or len(value) > 96:
        raise ValueError("numeric values must be exact strings of at most 96 characters")
    try:
        result = F(value)
    except (ValueError, ZeroDivisionError):
        raise ValueError("invalid finite rational number") from None
    if result.numerator.bit_length() > 256 or result.denominator.bit_length() > 256:
        raise ValueError("rational number exceeds the calculation budget")
    return result


@dataclass(frozen=True)
class Interval:
    low: F
    high: F

    def __post_init__(self):
        if self.low <= 0 or self.high < self.low:
            raise ValueError("require 0 < lower <= upper")

    @classmethod
    def read(cls, values):
        if not isinstance(values, list) or len(values) != 2:
            raise ValueError("interval requires two exact strings")
        return cls(number(values[0]), number(values[1]))


@dataclass(frozen=True)
class InertiaSet:
    kind: str
    low: Optional[F] = None
    high: Optional[F] = None

    def record(self):
        return {"kind": self.kind,
                "lower": None if self.low is None else str(self.low),
                "upper": None if self.high is None else str(self.high)}


def inertia_set(a0, a1, delta, ratio):
    if ratio is None:
        return InertiaSet("missing_gain_relation")
    d_max = ratio.high * a0.high - a1.low
    if d_max <= 0:
        return InertiaSet("inconsistent")
    lower = delta.low * a1.low / d_max
    d_min = ratio.low * a0.low - a1.high
    if d_min <= 0:
        return InertiaSet("unbounded_above", lower)
    return InertiaSet("bounded", lower, delta.high * a1.high / d_min)


def upper_limit_decision(feasible, cap):
    if cap <= 0:
        raise ValueError("positive requirement needed")
    if feasible.kind in ("invalid_input", "inconsistent"):
        return "invalid"
    if feasible.kind == "missing_gain_relation":
        return "unresolved"
    if feasible.low > cap:
        return "contradicted"
    if feasible.high is not None and feasible.high <= cap:
        return "supported"
    return "unresolved"


def drift_allocation(a0, a1, delta, cap):
    if cap <= 0:
        raise ValueError("positive requirement needed")
    return 1 - a1.high / a0.low * (1 + delta.high / cap)


def calculate_case(case):
    required = {"id", "a0", "a1", "delta", "gain_ratio", "inertia_cap"}
    if not isinstance(case, dict) or set(case) != required:
        raise ValueError("unexpected case fields")
    if not isinstance(case["id"], str) or not 1 <= len(case["id"]) <= 80:
        raise ValueError("invalid case identity")
    try:
        a0, a1, delta = (Interval.read(case[k]) for k in ("a0", "a1", "delta"))
        ratio = None if case["gain_ratio"] is None else Interval.read(case["gain_ratio"])
        cap = number(case["inertia_cap"])
        feasible = inertia_set(a0, a1, delta, ratio)
        decision = upper_limit_decision(feasible, cap)
        allocation = (None if feasible.kind == "inconsistent" else
                      str(drift_allocation(a0, a1, delta, cap)))
    except ValueError as exc:
        return {"id": case["id"], "feasible": InertiaSet("invalid_input").record(),
                "decision": "invalid", "reason": str(exc),
                "symmetric_drift_upper_target": None}
    return {"id": case["id"], "feasible": feasible.record(), "decision": decision,
            "symmetric_drift_upper_target": allocation}


def equivalence_examples():
    """Constructed normalized examples; no physical operating values."""
    records = []
    for j, k in [(F(1), F(2)), (F(2), F(4))]:
        records.append({"J": str(j), "k": str(k), "a": str(k / j),
                        "motion_alpha_2_at_command_cap_1": k / j >= 2,
                        "torque_for_alpha_2": str(j * 2),
                        "torque_at_most_3": j * 2 <= 3,
                        "disturbed_alpha_at_command_1_D_1": str((k - 1) / j),
                        "disturbed_alpha_at_least_3_over_2": (k - 1) / j >= F(3, 2)})
    return records


def duplicate_safe(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("duplicate JSON key")
        result[key] = value
    return result


def load_manifest(path):
    with path.open("rb") as stream:
        raw = stream.read(1024 * 1024 + 1)
    if len(raw) > 1024 * 1024:
        raise ValueError("manifest exceeds 1 MiB")
    manifest = json.loads(raw, object_pairs_hook=duplicate_safe)
    if not isinstance(manifest, dict) or set(manifest) != {"schema", "evidence_class", "units", "purpose", "cases"}:
        raise ValueError("unexpected manifest fields")
    if not isinstance(manifest["purpose"], str) or not 1 <= len(manifest["purpose"]) <= 1000:
        raise ValueError("invalid fixture purpose")
    if manifest["schema"] != "rca1-illustration-v1":
        raise ValueError("unsupported schema")
    if manifest["evidence_class"] != "constructed_analytical_examples":
        raise ValueError("this calculation accepts illustrative fixtures only")
    if manifest["units"] != "normalized_illustrative_units_not_hardware_parameters":
        raise ValueError("unexpected unit contract")
    cases = manifest["cases"]
    if not isinstance(cases, list) or not 1 <= len(cases) <= 128:
        raise ValueError("require 1 to 128 cases")
    if not all(isinstance(c, dict) and isinstance(c.get("id"), str) for c in cases):
        raise ValueError("invalid case record")
    if len({c["id"] for c in cases}) != len(cases):
        raise ValueError("duplicate case identity")
    return manifest, raw


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("manifest", type=Path)
    args = parser.parse_args()
    try:
        manifest, raw = load_manifest(args.manifest)
        cases = [calculate_case(c) for c in manifest["cases"]]
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    record = {"study": "RCA-1", "evidence_class": manifest["evidence_class"],
              "scope": "Exact conditional algebra; no physical benchmark or algorithmic advantage.",
              "input_sha256": hashlib.sha256(raw).hexdigest(),
              "calculator_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
              "cases": cases, "behavioral_equivalence_examples": equivalence_examples(),
              "gain_ratio_after_three_changes_at_2_percent_per_change":
              [str(F(98, 100) ** 3), str(F(102, 100) ** 3)]}
    print(json.dumps(record, indent=2, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
