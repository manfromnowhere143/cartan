"""Verify every retained candidate and report outward-rounded decimal bounds."""

import hashlib
import json
from fractions import Fraction as Q
from math import floor, ceil

from .enclosure import Enclosure, enclose
from .fields import PACKET, PROTOCOL_HASH, SOURCE_HASH, Poly, evaluate, subtract, fields
from .geometry import LAYOUTS, amplification, fit, weights, geometry_counts
from .verify import Proof, verify_file

FAMILIES = ("translation", "affine", "quadratic")


def bounds(lo: Q, hi: Q) -> list[str]:
    """Round outward to integer nanopixels, then display in nominal pixels."""
    scale = 10**9

    def fmt(n):
        return f"{n // scale}.{n % scale:09d}"

    return [fmt(floor(lo * scale)), fmt(ceil(hi * scale))]


def detail(r: Enclosure, points=()) -> dict:
    return {
        "maximum_px": bounds(r.lower, r.upper),
        "lower_witness_uv": [str(v) for v in r.witness],
        "witness_is_fit_reference": r.witness in points if points else None,
        "splits": r.splits,
        "resolved": r.resolved,
    }


def summary(outs: dict[str, Enclosure], points=()) -> dict:
    return {
        "component_max_px": bounds(
            max(r.lower for r in outs.values()), max(r.upper for r in outs.values())
        ),
        "resolved": all(r.resolved for r in outs.values()),
        "axes": {k: detail(r, points) for k, r in outs.items()},
    }


def residuals(main: dict[str, Poly], points, response) -> dict[str, Enclosure]:
    results = {}
    for name, field in main.items():
        observations = tuple(evaluate(field, pt) for pt in points)
        results[name] = enclose(subtract(field, fit(response, observations)))
    return results


def sparse(main: dict[str, Poly], points, degree: int) -> dict:
    response = weights(points, degree)
    if response is None:
        return {"status": "unidentified", "component_max_px": None, "gain": None}
    results = residuals(main, points, response)
    return {
        "status": "identified",
        "gain": str(amplification(response)),
        **summary(results, points),
    }


def oracle(proofs: dict[str, Proof]) -> dict:
    return {
        "best_component_max_px": bounds(
            max(p.universal_lower for p in proofs.values()),
            max(p.candidate.upper for p in proofs.values()),
        ),
        "all_axis_gaps_resolved": all(p.resolved for p in proofs.values()),
        "axes": {
            k: {
                "best_px": bounds(p.universal_lower, p.candidate.upper),
                "resolved": p.resolved,
                "exhibited_fit": detail(p.candidate),
            }
            for k, p in proofs.items()
        },
    }


def report():
    main, control = fields()
    if any(any(p.values()) for p in control.values()):
        raise ValueError("The later full-frame control differs; investigate first")
    cert = PACKET / "witnesses.json"
    checks = verify_file(cert, main)
    return {
        "schema": "cartan.calibration-transfer.v1",
        "source_sha256": SOURCE_HASH,
        "protocol_sha256": PROTOCOL_HASH,
        "witnesses_sha256": hashlib.sha256(cert.read_bytes()).hexdigest(),
        "quantity": "Maximum absolute coordinate discrepancy in nominal rectified pixels across both chips",
        "evidence": "Static fitted tables with simulated point reports; no image residual measurements",
        "physical": {
            "registration_error": None,
            "reference_noise": None,
            "deadline_met": None,
            "hardware_selection": None,
        },
        "post_to_post": summary({k: enclose(p) for k, p in control.items()}),
        "unchanged": summary({k: enclose(p) for k, p in main.items()}),
        "fit_families": {
            name: {
                "identified_by_number_retained_0_to_9": geometry_counts(d),
                "finite_references": {
                    layout: sparse(main, pts, d) for layout, pts in LAYOUTS.items()
                },
                "full_information": oracle({k: v[d] for k, v in checks.items()}),
            }
            for d, name in enumerate(FAMILIES)
        },
    }


if __name__ == "__main__":
    print(json.dumps(report(), indent=2, sort_keys=True, allow_nan=False))
