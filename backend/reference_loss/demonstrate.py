"""Construct opposing fields with the same reports and verify the attainable radius."""

import json
from fractions import Fraction as Q
from backend.calibration.fields import basis, evaluate
from backend.exposures.sample import encoded, require
from .interval import recover
from .study import ROOT, layouts
from .verify import check_witness


def examples():
    results = []
    certificates = json.loads((ROOT / "nominal.json").read_bytes())
    for name, points in layouts().items():
        for degree, family in ((1, "affine"), (2, "quadratic")):
            for k in range(4):
                example = certificates[name][family][k]
                check_witness(points, degree, k, example)
                poly = dict(zip(basis(degree), map(Q, example["field"]), strict=True))
                site = tuple(map(Q, example["target"]))
                observations = [Q(0)] * 9
                outside = sorted(set(range(9)) - set(example["rows"]))
                if k % 2:
                    observations[outside.pop()] = None
                if k >= 2:
                    i, j = outside
                    observations[i] = evaluate(poly, points[i])
                    observations[j] = -evaluate(poly, points[j])
                result = recover(
                    points,
                    observations,
                    site,
                    degree=degree,
                    epsilon=1,
                    unreliable=k // 2,
                )
                scaled_radius = None
                if example["gain"] is None:
                    peak = abs(evaluate(poly, site))
                    scaled = recover(
                        points,
                        [100 * r if r is not None else None for r in observations],
                        site,
                        degree=degree,
                        epsilon=1,
                        unreliable=k // 2,
                    )
                    require(
                        result.state == scaled.state == "bounded"
                        and result.radius >= peak
                        and scaled.radius >= 100 * peak,
                        "missing scaled ambiguity",
                    )
                    scaled_radius = str(scaled.radius)
                else:
                    require(
                        result.estimate == 0 and result.radius == Q(example["gain"]),
                        "radius mismatch",
                    )
                results.append(
                    {
                        "layout": name,
                        "degree": degree,
                        "k": k,
                        "reports": [
                            str(v) if v is not None else None for v in observations
                        ],
                        "target": example["target"],
                        "state": result.state,
                        "uniform": example["status"],
                        "radius_at_100_times_reports": scaled_radius,
                        "radius": str(result.radius)
                        if result.radius is not None
                        else None,
                    }
                )
    return results


if __name__ == "__main__":
    print(encoded(examples()).decode(), end="")
