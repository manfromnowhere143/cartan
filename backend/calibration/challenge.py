"""Post-study challenges. Keep the first report, including its missed peak."""

import hashlib
import json
from fractions import Fraction as Q
from itertools import product

from .fields import PACKET, fields, evaluate, checked
from .geometry import GRID, weights, amplification
from .study import bounds, detail, sparse, residuals
from .verify import verify_fit, unique

FIRST_HASH = "8d9d16866799ba7b124aa8e946504223838f1801c47ff931c488f5264f2763d0"
PLAN_HASH = "191b997012bd75bf1171780ba37d5fd4c46c6b5270f8f22e03a1b021c22396fa"
WIDE = tuple(product((Q(1, 16), Q(1, 2), Q(15, 16)), repeat=2))


def sensitivity(main, degree):
    """Test for actual coincidence of the two worst cases, using exact values."""
    response = weights(GRID, degree)
    if response is None:
        raise ArithmeticError("Expected an identified full pattern")
    errors = residuals(main, GRID, response)
    name = max(errors, key=lambda k: errors[k].lower)
    peak = errors[name]
    gain = amplification(response)
    local_gain = sum(abs(evaluate(h, peak.witness)) for h in response)
    sharp = local_gain == gain and peak.lower == max(e.upper for e in errors.values())
    return {
        "axis": name,
        "witness_uv": [str(t) for t in peak.witness],
        "witness_px": str(peak.lower),
        "witness_gain": str(local_gain),
        "upper_px": str(max(e.upper for e in errors.values())),
        "gain": str(gain),
        "sharp": sharp,
    }


def crossing(affine, quadratic):
    if not (affine["sharp"] and quadratic["sharp"]):
        return None
    delta = Q(quadratic["gain"]) - Q(affine["gain"])
    if not delta:
        return None
    value = (Q(affine["witness_px"]) - Q(quadratic["witness_px"])) / delta
    return str(value) if value >= 0 else None


def report():
    checked(PACKET / "CHALLENGE.md", PLAN_HASH)
    checked(PACKET / "results.json", FIRST_HASH)
    main, _ = fields()
    path = PACKET / "exchange.json"
    if path.stat().st_size > 16384:
        raise ValueError("Oversized witness")
    proof = verify_fit(
        main["2Y"], 2, json.loads(path.read_bytes(), object_pairs_hook=unique)
    )
    affine, quadratic = (sensitivity(main, d) for d in (1, 2))
    return {
        "schema": "cartan.calibration-challenge.v1",
        "plan_sha256": PLAN_HASH,
        "first_study_sha256": FIRST_HASH,
        "exchange": {
            "source_sha256": hashlib.sha256(path.read_bytes()).hexdigest(),
            "case": "2Y quadratic",
            "best_px": bounds(proof.universal_lower, proof.candidate.upper),
            "resolved": proof.resolved,
            "candidate": detail(proof.candidate),
        },
        "original_grid": {
            "affine": affine,
            "quadratic": quadratic,
            "equal_error_per_reference_px": crossing(affine, quadratic),
        },
        "wider_grid": {
            key: {
                label: sparse(main, pts, d)
                for d, label in ((1, "affine"), (2, "quadratic"))
            }
            for key, pts in (
                ("full", WIDE),
                ("corner_lost", WIDE[:-1]),
                ("row_lost", tuple(p for p in WIDE if p[1] != Q(15, 16))),
            )
        },
        "observed_reference_error_px": None,
        "actual_placement_available": None,
    }


if __name__ == "__main__":
    print(json.dumps(report(), sort_keys=True, indent=2))
