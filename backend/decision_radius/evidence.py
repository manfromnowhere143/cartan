"""Minimum centered, independent constraint in the radius-three fixed model."""

import json
from fractions import Fraction
from math import floor, isqrt

import numpy as np

from backend.exposures.sample import encoded, require
from backend.servicing.records import read

from .catalogue import STUDY, TABLES, Population, inputs
from .distance import FACTOR, LIMIT, Rows, integers
from .fixed import exposure, geometry

RADIUS = 3


def centered_bound(rows, h, i):
    """Separation in a scalar measurement from any point reversing this row."""
    g = rows.g[i]
    b = rows.b[i]
    s = (1 if b >= 0 else -1) * LIMIT * rows.d - b
    gg, gh, hh = g @ g, g @ h, h @ h
    require(gg and gg * RADIUS**2 >= s * s, "unreachable face")
    center = abs(Fraction(s * gh, gg * FACTOR))
    spread2 = Fraction(
        (RADIUS**2 * gg - s * s) * (gg * hh - gh * gh), gg * gg * FACTOR**2
    )
    grid = 10**7
    high = isqrt(floor(spread2 * grid**2)) + 1
    lower = max(0, int(grid * center) - high)
    # Construct a point just inside the ball and on the reversed side.
    a = np.asarray(g / rows.d, float)
    v = np.asarray(h / FACTOR, float)
    u = v - (a @ v) / (a @ a) * a
    gap = s / rows.d + (1 if (s >= 0) else -1) * 1e-7
    foot = (gap / (a @ a)) * a
    q = foot - np.sign(foot @ v) * np.sqrt(
        (RADIUS - 1e-8) ** 2 - foot @ foot
    ) * u / np.linalg.norm(u)
    den = 10**12
    witness = integers(q, den)
    target = rows.b * den + rows.g @ witness
    require(witness @ witness <= (RADIUS * den) ** 2, "outside prior")
    require(
        (max(abs(target)) <= LIMIT * rows.d * den) != rows.passes,
        "other rows block reversal",
    )
    upper = abs(h @ witness) * grid // (FACTOR * den) + 1
    require(lower > 0 and 0 <= upper - lower < 100, "unresolved scalar evidence")
    return {
        "safe_below_mas": lower / grid,
        "ambiguous_by_mas": upper / grid,
        "counterexample_1e12": witness.tolist(),
    }


def pivotal(pop, cells, image, certificate):
    args = exposure(pop, cells, image)
    usable, idx, _, jac = args
    parts, _ = geometry(pop, *args, "joint")
    rows = Rows.stack(list(parts.values()))
    # For an exit, every other component must be unreachable.
    i = certificate["multipliers"][0][0]
    if rows.passes:
        reachable = [
            k
            for k, (b, g) in enumerate(zip(rows.b, rows.g))
            if (LIMIT * rows.d - abs(b)) ** 2 < RADIUS**2 * (g @ g)
        ]
        require(reachable == [i], "multiple exit constraints")
    else:
        require(abs(rows.b[i]) > LIMIT * rows.d, "not a separating failure")
    sources = [
        (chip, int(s.ids[j]), s.pixel[j].tolist())
        for chip, s in usable.items()
        for j in np.flatnonzero(s.checks)
    ]
    chip, source, xy = sources[i // 2]
    which = np.flatnonzero(pop.field.catalog.ids[idx] == source).item()
    root = integers(np.linalg.cholesky(pop.sky_cov(idx, jac)), FACTOR)
    h = root[2 * which + i % 2]
    return {
        "name": image["name"],
        "chip": chip,
        "source_id": str(source),
        "pixel": xy,
        "axis": "EN"[i % 2],
        "component_mas": rows.b[i] / rows.d,
        **centered_bound(rows, h, i),
    }


def analyze():
    frames, catalogs, images = inputs()
    stored = json.loads((STUDY / "fixed.json").read_bytes())
    index = {row["name"]: row for row in stored["images"]}
    require(len(index) == len(frames) == len(stored["images"]), "frame count")
    measurements = {}
    candidates = []
    masks = []
    names = set()
    for frame, image in zip(frames, images, strict=True):
        r = index[frame.name]
        require(r["field"] == frame.field, "frame mismatch")
        field = stored["fields"][frame.field]
        for rec in r["score"].values():
            if "mask" in rec:
                mask = rec["mask"]
                names.add(frame.field)
                masks.append(mask)
        if r["end_s"] > 900:
            continue
        if image["state"] == "covered":
            meta = catalogs[frame.field]
            pop = Population.load(frame.field, meta)
            _, cells = read(TABLES, frame, meta)
            measurements[frame.field] = pivotal(
                pop, cells, image, r["score"]["both"]["joint"]
            )
        if not r.get("edge_only"):
            continue
        maximum = max(r["score"][k]["max_at_three"] for k in ("1", "2"))
        candidates.append(
            {
                "field": frame.field,
                "name": frame.name,
                "extra": r["additional_edges"],
                "control": r["control"],
                "existing_max_at_three": maximum,
                "field_already_passes": field["accept"],
                "remaining_s": round(900 - r["end_s"], 6),
            }
        )
    masked = [m for m in masks if m["other_gates"]]
    return {
        "precision": measurements,
        "timely_edge_cases": candidates,
        "masked": {
            "covered": len(masks),
            "fields": len(names),
            "outer_appearances": sum(len(m["outer_ids"]) for m in masks),
            "outer_identities": len({z for m in masks for z in m["outer_ids"]}),
            "eligible": len(masked),
            "apparent_pass": sum(m["interior_max"] <= 25 for m in masked),
            "false_pass": sum(m["interior_max"] <= 25 < m["outer_max"] for m in masked),
        },
    }


if __name__ == "__main__":
    print(encoded(analyze()).decode(), end="")
