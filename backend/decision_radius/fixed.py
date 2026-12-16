"""Absolute score distances with frozen associations. No network or FITS needed."""

import argparse
from collections import Counter

import numpy as np

from backend.exposures.sample import encoded, require
from backend.servicing.compare import design
from backend.servicing.records import read

from .catalogue import STUDY, TABLES, Population, inputs
from .distance import (
    FACTOR,
    SKY,
    Rows,
    certify,
    coefficients,
    integers,
    make_rows,
)

VARIANTS = {"joint": {}, "formal": {"spatial": False}, "inflated": {"scale": 1.2}}


def exposure(pop, cells, image):
    usable = {i: cells[i] for i in (1, 2) if "scores_mas" in image["chips"][str(i)]}
    ids = np.concatenate([s.ids for s in usable.values()])
    ix = pop.indices(ids)
    sky = np.vstack([s.sky for s in usable.values()])
    mid = (image["start_mjd"] + image["end_mjd"]) / 2
    jac = pop.differential(ix, mid)
    return usable, ix, sky, jac


def geometry(pop, usable, ix, sky, jac, variant):
    cov = pop.sky_cov(ix, jac, **VARIANTS[variant])
    root = np.linalg.cholesky(cov)
    factor = integers(root, FACTOR)
    require((factor.diagonal() > 0).all(), "rounded singular factor")
    b = integers(sky, SKY)
    weights, rows = {}, {}
    start = 0
    for i, s in usable.items():
        rows[i], weights[i] = make_rows(s, b, factor, start)
        start += len(s.ids)
    return rows, weights


def direction(pop, cells, image, cert):
    """Lift a joint signed row combination back to a common epoch covector."""
    args = exposure(pop, cells, image)
    _, ix, _, jac = args
    _, weights = geometry(pop, *args, "joint")
    w = np.vstack(list(weights.values()))
    labels = coefficients(cert, 2 * len(w)).reshape(-1, 2)
    u = np.zeros((len(pop.field.catalog.ids), 5))
    u[ix] = np.einsum("ijk,ij->ik", jac, w.T @ labels)
    return u


def mask(s, e):
    edge = s.edge[s.checks]
    inner = ~edge
    xy = s.pixel[s.checks]
    q = (xy[:, 0] >= 2047.5).astype(int) + 2 * (xy[:, 1] >= 1023.5)
    return {
        "interior_max": float(abs(e[inner]).max()) if inner.any() else None,
        "outer_max": float(abs(e[edge]).max()),
        "other_gates": bool(inner.sum() >= 8 and len(set(q[inner])) == 4),
        "outer_ids": [str(i) for i in s.ids[s.checks][edge]],
    }


def scores(pop, cells, image):
    args = exposure(pop, cells, image)
    usable, _, _, _ = args
    result = {str(i): {} for i in usable}
    for variant in VARIANTS:
        if variant != "joint" and image["state"] != "covered":
            continue
        rows, _ = geometry(pop, *args, variant)
        if len(rows) == 2:
            result.setdefault("both", {})[variant] = certify(
                Rows.stack(list(rows.values()))
            )
        if variant != "joint":
            continue
        for i, s in usable.items():
            r = rows[i]
            e = np.asarray(r.b / r.d, float).reshape(-1, 2)
            m = image["chips"][str(i)]
            maximum = float(abs(e).max())
            require(
                abs(maximum - m["scores_mas"]["idc_affine"]["max"]) < 1e-6,
                "wrong absolute fit",
            )
            cond = float(np.linalg.cond(design(s.idc, s.references, 1)[s.references]))
            require(cond <= 1e6, "conditioning")
            sigma = np.linalg.norm(np.asarray(r.g / r.d, float), axis=1).reshape(-1, 2)
            z = {
                "condition": cond,
                "max_mas": maximum,
                "max_at_one": float((abs(e) + sigma).max()),
                "max_at_three": float((abs(e) + 3 * sigma).max()),
                "joint": certify(r),
            }
            if m["state"] == "covered":
                z["mask"] = mask(s, e)
            result[str(i)] = z
    return result


def analyze():
    frames, catalogs, images = inputs()
    out = []
    seen = set()
    for name, meta in catalogs.items():
        pop = Population.load(name, meta)
        ids = pop.field.catalog.ids
        require(seen.isdisjoint(ids), "field overlap")
        seen.update(ids)
        for frame, image in zip(frames, images, strict=True):
            if frame.field != name:
                continue
            if frame.index == 0:
                start = image["start_mjd"]
            dt = round((image["end_mjd"] - start) * 86400, 6)
            _, cells = read(TABLES, frame, meta)
            chips = list(image["chips"].values())
            k = sum(c["state"] == "covered" for c in chips)
            enough = sum("scores_mas" in c for c in chips)
            record = {
                "name": frame.name,
                "field": name,
                "end_s": dt,
                "covered": k,
                "control": image["control"]["passed"],
                "score": scores(pop, cells, image) if enough else {},
            }
            if enough == 2 and k < 2:
                record["additional_edges"] = [
                    max(2 - c["outer_checks"], 0) for c in chips
                ]
                record["edge_only"] = all(min(c["quadrants"]) > 0 for c in chips)
            record["accept"] = (
                image["state"] == "covered"
                and record["score"]["both"]["joint"]["state"] == "exit"
            )
            out.append(record)
    fields = {}
    for name in catalogs:
        timely = [x for x in out if x["field"] == name and x["end_s"] <= 900]
        eligible = [x for x in timely if x["covered"] == 2 and x["control"]]
        require(len(eligible) <= 1, "joint time optimization needed")
        fields[name] = {
            "timely": [x["name"] for x in timely],
            "accept": any(x["accept"] for x in timely),
            "fixed_radius": eligible[0]["score"]["both"]
            if eligible
            else "infinite_no_eligible_image",
        }
    chips = [c for i in images for c in i["chips"].values()]
    partial = [c for c in chips if c["state"] == "partial"]
    counts = {
        "fields": len(fields),
        "images": len(out),
        "valid_ids": len(seen),
        "covered_chips_per_image": dict(Counter(str(x["covered"]) for x in out)),
        "detectors": dict(Counter(c["state"] for c in chips)),
        "comparable": sum("scores_mas" in c for c in chips),
        "ranking_reversals": sum(
            c["state"] == "covered" and c["catalogue"]["state"] == "reversed"
            for c in chips
        ),
        "outer_only": sum(
            min(c["quadrants"]) > 0 and c["outer_checks"] < 2 for c in partial
        ),
    }
    return {"fields": fields, "counts": counts, "images": out}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument(
        "--new", action="store_true", help="print fresh JSON instead of comparing"
    )
    args = p.parse_args()
    result = encoded(analyze())
    if args.new:
        print(result.decode(), end="")
    else:
        require(result == (STUDY / "fixed.json").read_bytes(), "changed fixed evidence")
        print("Fixed-association records match.")


if __name__ == "__main__":
    main()
