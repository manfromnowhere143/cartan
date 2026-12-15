"""Offline replay from per-exposure matched tables. No image libraries required."""

import argparse
import json
import math
from pathlib import Path

import numpy as np

from .fit import compare, solve
from .records import read_measurement
from .report import summarize
from .sample import PINS, STUDY, digest, encoded, inventory, require


def run(root, engineering, solver=solve):
    cells = {}
    records = []
    previous = {}
    ids = set()
    score_ids = set()
    for frame in inventory():
        if frame.engineering != engineering:
            continue
        receipt, observed = read_measurement(root, frame)
        records.append(receipt)
        for detail in receipt["chips"]:
            chip = detail["chip"]
            if chip in observed:
                stars = observed[chip]
                ids.update(stars.ids)
                score_ids.update(stars.ids[stars.held])
                prior = previous.get((frame.partner, chip))
                cell, models = compare(stars, chip, prior, solver=solver)
                if frame.first:
                    previous[frame.name, chip] = models
            else:
                cell = {"incomplete": [detail["reason"]]}
            cell.update(
                {
                    "program": frame.program,
                    "partner": frame.partner,
                    "first": frame.first,
                }
            )
            cells[frame.name, chip] = cell
    report = summarize(cells, records, engineering)
    report.update(
        {
            "source_ids": len(ids),
            "score_ids": len(score_ids),
            "protocol_sha256": PINS["PROTOCOL.md"],
        }
    )
    details = {f"{name}/{chip}": v for (name, chip), v in cells.items()}
    return report, details


def qr(matrix):
    """Second solver for replay. Solve R X = Qᵀ instead of forming a spectral inverse."""
    rank = np.linalg.matrix_rank(matrix, rtol=1e-12) if matrix.size else 0
    if rank < matrix.shape[1] or np.linalg.cond(matrix) > 1e6:
        return int(rank), None
    q, r = np.linalg.qr(matrix, mode="reduced")
    return int(rank), np.linalg.solve(r, q.T)


def check(got, want, path=""):
    if isinstance(want, dict):
        require(isinstance(got, dict) and got.keys() == want.keys(), f"{path}: keys")
        for key, value in want.items():
            check(got[key], value, f"{path}/{key}")
    elif isinstance(want, list):
        require(isinstance(got, list) and len(got) == len(want), f"{path}: rows")
        for i, (a, b) in enumerate(zip(got, want, strict=True)):
            check(a, b, f"{path}/{i}")
    elif isinstance(want, float):
        require(
            type(got) is float
            and math.isclose(got, want, rel_tol=1e-10, abs_tol=1e-10),
            f"{path}: numeric disagreement",
        )
    else:
        require(type(got) is type(want) and got == want, f"{path}: mismatch")


def verify_bytes(root):
    entries = json.loads((root / "manifest.json").read_bytes())
    expected = {f.name + suffix for f in inventory() for suffix in (".csv.gz", ".json")}
    require(set(entries) == expected, "manifest membership")
    for name, checksum in entries.items():
        require(
            digest((root / name).read_bytes()) == checksum, f"measurement drift: {name}"
        )


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--tables", type=Path, default=STUDY / "measurements")
    cli.add_argument(
        "--engineering", action="store_true", help="engineering sample only"
    )
    cli.add_argument(
        "--out",
        type=Path,
        help="new output folder, otherwise verify the retained study",
    )
    args = cli.parse_args()
    if not args.out:
        verify_bytes(args.tables)
    else:
        args.out.mkdir(exist_ok=False)
    for pilot in (True,) if args.engineering else (True, False):
        prefix = "engineering" if pilot else "later"
        result, cells = run(args.tables, pilot)
        other_result, other = run(args.tables, pilot, qr)
        check(other_result, result)
        check(other, cells)
        for name, record in (("results", result), ("cells", cells)):
            filename = f"{prefix}-{name}.json"
            if args.out:
                (args.out / filename).write_bytes(encoded(record))
            else:
                check(record, json.loads((STUDY / filename).read_bytes()))
        print(
            prefix,
            result["complete"],
            "/",
            result["expected"],
            result.get("decision", "diagnostic only"),
        )


if __name__ == "__main__":
    main()
