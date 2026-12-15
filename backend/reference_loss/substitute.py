"""Select by reference coordinates only. Seal choices before the separate measurement replay."""

import argparse
import json
import math
from fractions import Fraction as Q
from pathlib import Path

import numpy as np

from backend.exposures.sample import STUDY, encoded, inventory, pinned
from .bounds import certify
from .search import SUBSETS
from .study import ROOT, choose, layouts, positions
from .verify import check_witness

PLAN = "b0908e50e4947189fc394e3644e73c5a388146f825391e63ffe12f98e3180413"


def basis(xy):
    x, y = (2 * np.asarray(xy, dtype=float) - 1).T
    return np.column_stack([np.ones_like(x), x, y, x * x, x * y, y * y])


def screen(batch):
    """Maximum interpolation gain on the nine-point mesh for every six-row survivor set."""
    target = basis([(a, b) for a in (0.0, 0.5, 1.0) for b in (0.0, 0.5, 1.0)])
    matrices = batch[:, SUBSETS]
    try:
        inverses = np.linalg.inv(matrices)
    except np.linalg.LinAlgError:
        if len(batch) == 1:
            return [math.inf]
        return [screen(candidate[None, :, :])[0] for candidate in batch]
    scores = np.abs(target @ inverses).sum(axis=3).max(axis=(1, 2))
    return [float(v) if np.isfinite(v) else math.inf for v in scores]


def shortlist(pool, ids):
    alternatives = sorted(set(pool) - set(ids))[:256]
    initial = basis([pool[i] for i in ids])
    other = basis([pool[i] for i in alternatives]) if alternatives else []
    ratings = []
    for slot in range(9):
        for start in range(0, len(alternatives), 32):
            incoming = alternatives[start : start + 32]
            batch = np.repeat(initial[None, :, :], len(incoming), axis=0)
            batch[:, slot, :] = other[start : start + 32]
            ratings.extend(
                (score, slot, i)
                for score, i in zip(screen(batch), incoming, strict=True)
                if math.isfinite(score)
            )
    return len(alternatives) * 9, sorted(ratings)[:6]


def proof(points):
    records = certify(points, 2)
    for i, record in enumerate(records):
        check_witness(points, 2, i, record)
    return records


def benefits(gains, current):
    def value(q):
        return Q(q) if q is not None else math.inf

    return all(value(gains[i]) <= value(current[i]) for i in (0, 1, 2)) and value(
        gains[3]
    ) < value(current[3])


def select(pool, pattern):
    ids = choose(pool, pattern)
    if None in ids:
        return {"state": "vacant", "ids": ids}
    original = proof(tuple(pool[i] for i in ids))
    baseline = [r["gain"] for r in original[:4]]
    trials, top = shortlist(pool, ids)
    record = {
        "state": "keep",
        "ids": ids,
        "screened": trials,
        "baseline": baseline,
        "trials": [
            {"screen": value, "slot": slot, "incoming": i} for value, slot, i in top
        ],
    }
    for trial in record["trials"]:
        next_ids = list(ids)
        next_ids[trial["slot"]] = trial["incoming"]
        found = proof(tuple(pool[i] for i in next_ids))
        gains = [r["gain"] for r in found[:4]]
        trial["tested"] = gains
        if benefits(gains, baseline):
            record.update(state="replace", ids=next_ids, certificate=found)
            break
    return record


def ledger(phase):
    pinned(ROOT / "SUBSTITUTION.md", PLAN)
    pattern = layouts()["wider"]
    manifest = json.loads((STUDY / "measurements/manifest.json").read_bytes())
    cells = {}
    for frame in inventory():
        if frame.engineering != (phase == "engineering"):
            continue
        stars = positions(frame, manifest)
        for chip in (1, 2):
            cells[f"{frame.name}/{chip}"] = select(stars[chip], pattern)
    return {"protocol": PLAN, "cells": cells}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("phase", choices=("engineering", "later"))
    parser.add_argument("out", type=Path, help="a new identity ledger")
    args = parser.parse_args()
    result = ledger(args.phase)
    with args.out.open("xb") as stream:
        stream.write(encoded(result))
    print(args.phase, len(result["cells"]), "choices sealed")


if __name__ == "__main__":
    main()
