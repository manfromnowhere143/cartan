"""Apply sealed reference choices without feeding measured errors back to selection."""

import argparse
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q
from pathlib import Path
from statistics import median

import numpy as np

from backend.exposures.fit import design, estimate, metrics, solve
from backend.exposures.records import read_measurement
from backend.exposures.replay import check, qr
from backend.exposures.report import direction
from backend.exposures.sample import STUDY, digest, encoded, inventory, pinned, require

from .study import ROOT, positions
from .substitute import PLAN, benefits
from .verify import check_witness


def validate(record, wide, pool):
    original = wide["ids"]
    final = record["ids"]
    require(
        len(set(final)) == len(final) == 9 and set(final) <= set(pool),
        "unqualified reference",
    )
    baseline = [r["gain"] for r in wide["quadratic"][:4]]
    require(record["baseline"] == baseline, "baseline changed")
    changed = [
        i for i, (a, b) in enumerate(zip(original, final, strict=True)) if a != b
    ]
    trials = record["trials"]
    require(
        len(trials) <= 6 and record["screened"] == 9 * min(len(pool) - 9, 256),
        "wrong search budget",
    )
    for idx, trial in enumerate(trials):
        require("tested" in trial, "stopped without qualifying improvement")
        if benefits(trial["tested"], baseline):
            j = trial["slot"]
            require(
                record["state"] == "replace"
                and changed == [j]
                and final[j] == trial["incoming"],
                "wrong exchange",
            )
            points = tuple(pool[i] for i in final)
            require(len(record["certificate"]) == 5, "missing certificate")
            for k, cert in enumerate(record["certificate"]):
                check_witness(points, 2, k, cert)
            require(
                [r["gain"] for r in record["certificate"][:4]] == trial["tested"],
                "gain drift",
            )
            require(
                not any("tested" in rest for rest in trials[idx + 1 :]),
                "continued past acceptance",
            )
            return
    require(record["state"] == "keep" and not changed, "unexpected substitution")


def fit_metrics(stars, ids, solver):
    lookup = {int(sid): i for i, sid in enumerate(stars.ids)}
    indices = np.array([lookup[sid] for sid in ids])
    require(set(indices) <= set(stars.pool), "held-out reference")
    mask = stars.held
    x = design(stars.uv)
    _, fit = estimate(x, stars.offset, indices, 6, x[mask], solver=solver)
    if fit is None:
        return None
    return metrics(
        stars.ids[mask], stars.offset[mask] - fit.predict(x[mask]), stars.edge[mask]
    )


def summary(rows):
    result = {}
    for name in ("maximum", "p90"):
        values = []
        by_program = defaultdict(list)
        for r in rows:
            values.append(r["delta"][name])
            by_program[r["program"]].append(values[-1])
        result[name] = {
            "count": len(values),
            "median": median(values) if values else None,
            "directions": dict(
                Counter(
                    {"original": "worse", "wider": "better", "tie": "tie"}[direction(v)]
                    for v in values
                )
            ),
            "program_medians": {p: median(v) for p, v in by_program.items()},
        }
    return result


def evaluate(phase):
    pinned(ROOT / "SUBSTITUTION.md", PLAN)
    raw = (ROOT / f"{phase}-choices.json").read_bytes()
    ledger = json.loads(raw)
    require(ledger["protocol"] == PLAN, "invalid choice protocol")
    source = json.loads((STUDY / f"{phase}-cells.json").read_bytes())
    certs = json.loads((ROOT / f"{phase}.json").read_bytes())["certificates"]
    manifest = json.loads((STUDY / "measurements/manifest.json").read_bytes())
    require(set(ledger["cells"]) == set(source) == set(certs), "missing cells")
    outcomes = {}
    for frame in inventory():
        if frame.engineering != (phase == "engineering"):
            continue
        _, stars = read_measurement(STUDY / "measurements", frame)
        pools = positions(frame, manifest)
        for chip in (1, 2):
            key = f"{frame.name}/{chip}"
            choice = ledger["cells"][key]
            wide = certs[key]["wider"]
            if wide["status"] == "complete":
                validate(choice, wide, pools[chip])
            else:
                require(choice["state"] == "vacant", "filled a missing layout")
            if source[key]["incomplete"]:
                outcomes[key] = {
                    "state": "incomplete",
                    "reason": source[key]["incomplete"],
                }
                continue
            new = fit_metrics(stars[chip], choice["ids"], solve)
            check(fit_metrics(stars[chip], choice["ids"], qr), new)
            if new is None:
                outcomes[key] = {"state": "unidentified"}
                continue
            base = source[key]["scores"]["measured"]["wider_quadratic"]
            delta = {k: new[k] - base[k] for k in ("maximum", "p90")}
            if choice["state"] == "keep":
                check(new, {k: base[k] for k in new})
            record = {
                "state": choice["state"],
                "program": frame.program,
                "metrics": new,
                "delta": delta,
            }
            if choice["state"] == "replace":
                old = choice["baseline"][3]
                gain = choice["certificate"][3]["gain"]
                record["k3_ratio"] = str(Q(gain) / Q(old)) if old is not None else None
            outcomes[key] = record
    valid = [r for r in outcomes.values() if "metrics" in r]
    return {
        "ledger_sha256": digest(raw),
        "counts": dict(Counter(r["state"] for r in outcomes.values())),
        "all": summary(valid),
        "changed": summary([v for v in valid if v["state"] == "replace"]),
        "cells": outcomes,
    }


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("phase", choices=("engineering", "later"))
    cli.add_argument("--out", type=Path)
    args = cli.parse_args()
    report = evaluate(args.phase)
    if args.out:
        with args.out.open("xb") as f:
            f.write(encoded(report))
    else:
        check(report, json.loads((ROOT / f"{args.phase}-exchange.json").read_bytes()))
    print(args.phase, report["counts"])


if __name__ == "__main__":
    main()
