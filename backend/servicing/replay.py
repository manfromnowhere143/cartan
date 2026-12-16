"""Recompute the complete post-service comparison from sealed position tables."""

import argparse
import json
from collections import Counter
from pathlib import Path

from backend.exposures.sample import digest, encoded, require

from .compare import evaluate, repeat
from .records import manifest, read
from .sample import LOG, PINS, ROOT, inventory
from .service import decision, field_summary, image


def compute(tables):
    frames, catalogs = inventory()
    hashes = manifest(tables, frames)
    require(
        json.loads((tables / "manifest.json").read_bytes()) == hashes,
        "measurement manifest mismatch",
    )
    images = []
    pairs = []
    previous = {}
    for frame in frames:
        meta, cells = read(tables, frame, catalogs[frame.field])
        evaluations = {}
        for chip in (1, 2):
            if chip in cells:
                result = evaluate(cells[chip], chip)
            else:
                reason = (
                    "missing product"
                    if meta is None
                    else meta["chips"][2 - chip]["reason"]
                )
                result = {"state": "unavailable", "reason": reason}
            evaluations[str(chip)] = result
            if frame.index % 5:
                pairs.append(
                    {
                        "field": frame.field,
                        "early": images[-1]["name"],
                        "late": frame.name,
                        "chip": chip,
                        **repeat(previous.get(chip), cells.get(chip), chip),
                    }
                )
        images.append(image(frame, meta, evaluations))
        previous = cells
    require(len(pairs) == 56 and len(images) == 35, "incomplete study")
    fields = {
        name: field_summary([x for x in images if x["field"] == name]) for name in LOG
    }
    meta = {
        "inputs": PINS,
        "manifest_sha256": digest(encoded(hashes)),
        "image_states": dict(Counter(x["state"] for x in images)),
        "repeat_states": dict(Counter(p["state"] for p in pairs)),
        "fields": fields,
        "decision": decision(fields),
    }
    return {"images.json": images, "repeats.json": pairs, "results.json": meta}


def seal(tables, method="original"):
    frames, catalogs = inventory()
    # Missing files are absent observations. Half-written pairs are errors.
    for frame in frames:
        read(tables, frame, catalogs[frame.field], method)
    hashes = manifest(tables, frames)
    with (tables / "manifest.json").open("xb") as dest:
        dest.write(encoded(hashes))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--tables", type=Path, default=ROOT / "measurements")
    p.add_argument(
        "--new",
        type=Path,
        help="save a fresh comparison instead of verifying retained outputs",
    )
    p.add_argument(
        "--seal",
        action="store_true",
        help="validate and seal new tables before a first replay",
    )
    args = p.parse_args()
    if args.seal:
        require(
            args.new is not None
            and args.tables.resolve() != (ROOT / "measurements").resolve(),
            "seal only an independent extraction",
        )
        seal(args.tables)
    reports = compute(args.tables)
    if args.new:
        args.new.mkdir(parents=True, exist_ok=False)
    for name, report in reports.items():
        if args.new:
            with (args.new / name).open("xb") as dest:
                dest.write(encoded(report))
        else:
            require(
                (ROOT / name).read_bytes() == encoded(report),
                "changed comparison: " + name,
            )
    report = reports["results.json"]
    print(
        report["image_states"],
        report["repeat_states"],
        report["decision"]["calibration_preference"],
    )


if __name__ == "__main__":
    main()
