"""Exact comparison on nominal and available reference coordinates, without offsets."""

import argparse
import csv
import gzip
import io
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from statistics import median

from backend.exposures.sample import STUDY, encoded, inventory, pinned, require, scoring
from .bounds import certify
from .verify import check_witness, oracle

ROOT = STUDY.parent / "reference-loss"
PROTOCOL = "2a777a4a03c57cecfc7d03e77eaad11c10026fcccbad8ea642de03704181d43b"
CANDIDATE = "2e3381b4308e42f6c1ae17867670bf21bd251fd52ed55146d5aff9645d2f4312"


def layouts():
    pinned(ROOT / "PROTOCOL.md", PROTOCOL)
    candidate = json.loads(pinned(ROOT / "pattern.json", CANDIDATE))

    def grid(t):
        nodes = (t, Q(1, 2), 1 - t)
        return tuple((u, v) for v, u in product(nodes, repeat=2))

    return {
        "original": grid(Q(1, 8)),
        "wider": grid(Q(1, 16)),
        "searched": tuple((Q(x, 64), Q(y, 64)) for x, y in candidate["points"]),
    }


def certificate(points, *, independent=False):
    result = {}
    for degree, label in ((1, "affine"), (2, "quadratic")):
        claims = certify(points, degree)
        for k, record in enumerate(claims):
            check_witness(points, degree, k, record)
        if independent:
            expected = oracle(points, degree)
            require(
                [str(g) if g is not None else None for g in expected]
                == [c["gain"] for c in claims],
                "independent oracle mismatch",
            )
        result[label] = claims
    return result


def nominal():
    return {
        name: certificate(points, independent=True)
        for name, points in layouts().items()
    }


def positions(frame, manifest):
    path = STUDY / "measurements" / (frame.name + ".csv.gz")
    data = pinned(path, manifest[path.name])
    with gzip.GzipFile(fileobj=io.BytesIO(data), mode="rb") as stream:
        raw = stream.read(4_000_001)
    require(len(raw) <= 4_000_000, "oversized table")
    pool = {1: {}, 2: {}}
    seen = set()
    for r in csv.DictReader(io.StringIO(raw.decode("ascii"))):
        identity = int(r["source_id"])
        require(identity not in seen, "duplicate identity")
        seen.add(identity)
        if scoring(identity):
            continue
        x, y = Q(r["x"]) / 4095, Q(r["y"]) / 2047
        if min(x, y, 1 - x, 1 - y) >= Q(1, 32):
            pool[int(r["chip"])][identity] = (x, y)
    return pool


def choose(pool, targets):
    ids = []
    for u, v in targets:
        pairs = (((x - u) ** 2 + (y - v) ** 2, i) for i, (x, y) in pool.items())
        distance, identity = min(pairs, default=(Q(1), None))
        ids.append(identity if distance <= Q(7, 50) ** 2 else None)
    require(len(set(ids) - {None}) == len(ids) - ids.count(None), "overlapping anchors")
    return ids


def summarize(cells):
    summary = {}
    for layout in layouts():
        present = [
            cell[layout]
            for cell in cells.values()
            if cell[layout]["status"] == "complete"
        ]
        record = {"available": len(present), "unavailable": len(cells) - len(present)}
        for family in ("affine", "quadratic"):
            record[family] = []
            for k in range(5):
                values = [r[family][k]["gain"] for r in present]
                finite = [Q(t) for t in values if t is not None]
                record[family].append(
                    {
                        "k": k,
                        "finite": len(finite),
                        "unbounded": len(values) - len(finite),
                        "finite_median": str(median(finite)) if finite else None,
                        "finite_maximum": str(max(finite)) if finite else None,
                    }
                )
        summary[layout] = record
    paired = {}
    for name in ("original", "wider"):
        out = []
        for cell in cells.values():
            a, b = cell[name], cell["searched"]
            if a["status"] == b["status"] == "complete":
                x, y = (t["quadratic"][3]["gain"] for t in (a, b))
                if x is None and y is None:
                    out.append("both unbounded")
                elif y is None or (x is not None and Q(x) < Q(y)):
                    out.append("grid lower")
                elif x is None or Q(y) < Q(x):
                    out.append("searched lower")
                else:
                    out.append("tie")
            else:
                out.append("unavailable")
        paired[name] = {k: out.count(k) for k in sorted(set(out))}
    return {"by_pattern": summary, "paired_quadratic_k3": paired}


def realized(phase):
    require(phase in ("engineering", "later"), "unknown phase")
    programs = inventory()
    source = json.loads((STUDY / f"{phase}-cells.json").read_bytes())
    manifest = json.loads((STUDY / "measurements/manifest.json").read_bytes())
    geometries = layouts()
    cells = {}
    for frame in programs:
        if frame.engineering != (phase == "engineering"):
            continue
        pool = positions(frame, manifest)
        for chip in (1, 2):
            key = f"{frame.name}/{chip}"
            cell = cells[key] = {}
            for name, targets in geometries.items():
                if "layouts" not in source[key]:
                    cell[name] = {"status": "unavailable"}
                    continue
                ids = choose(pool[chip], targets)
                if name != "searched":
                    require(
                        ids == source[key]["layouts"][name]["ids"],
                        "reference selection mismatch",
                    )
                if None in ids:
                    cell[name] = {"status": "vacant", "ids": ids}
                    continue
                points = tuple(pool[chip][i] for i in ids)
                cell[name] = {"status": "complete", "ids": ids, **certificate(points)}
    require(set(cells) == set(source), "cell accounting mismatch")
    return {"summary": summarize(cells), "certificates": cells}


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("phase", choices=("nominal", "engineering", "later"))
    cli.add_argument(
        "--out", type=Path, help="new file, otherwise compare with retained bytes"
    )
    args = cli.parse_args()
    result = nominal() if args.phase == "nominal" else realized(args.phase)
    data = encoded(result)
    if args.out:
        with args.out.open("xb") as f:
            f.write(data)
    else:
        require(
            (ROOT / (args.phase + ".json")).read_bytes() == data, "certificate drift"
        )
    print(args.phase, len(data), "bytes verified")


if __name__ == "__main__":
    main()
