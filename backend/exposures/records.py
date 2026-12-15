"""Validate the on-disk link from a frame receipt to its derived position table."""

import csv
import gzip
import io
import json

import numpy as np

from .fit import Stars, WIDTH
from .sample import COLUMNS, GAIA_HASH, PINS, PSF_HASH, digest, require

MAX_TABLE_BYTES = 4_000_000


def counts_ok(tally):
    allowed = {
        "outside",
        "distance",
        "flagged",
        "invalid",
        "faint",
        "plateau",
        "competing",
        "fit",
        "shape",
        "accepted",
    }
    require(
        tally.keys() <= allowed
        and all(type(n) is int and n >= 0 for n in tally.values()),
        "invalid rejection accounting",
    )


def validate_counts(detail, stars):
    selection = detail["selection"]
    require(
        sum(
            selection[k]
            for k in (
                "catalog_excluded",
                "outside_linear_guard",
                "failed_inverse_or_round_trip",
                "outside_margin",
                "not_isolated",
                "eligible",
            )
        )
        == 15246,
        "missing catalogue candidates",
    )
    require(0 <= selection["max_round_trip_mas"] <= 0.01, "projection check failed")
    score = detail["matches"]["score"]
    reference = detail["matches"]["reference"]
    displaced = detail["displaced"].copy()
    border = displaced.pop("outside_shift", 0)
    require(type(border) is int and border >= 0, "invalid displaced border")
    for tally in (score, reference, displaced):
        counts_ok(tally)
    require(
        sum(score.values()) + sum(reference.values()) == selection["eligible"],
        "lost candidates",
    )
    require(
        sum(score.values()) == sum(displaced.values()) + border,
        "displaced sample mismatch",
    )
    require(20 <= detail["support"] <= sum(reference.values()), "coarse shift support")
    require(int(stars.held.sum()) == score.get("accepted", 0), "score identity count")
    require(
        int((~stars.held).sum()) == reference.get("accepted", 0),
        "reference identity count",
    )


def read_measurement(root, frame):
    receipt = root / (frame.name + ".json")
    table = root / (frame.name + ".csv.gz")
    if not receipt.exists() and not table.exists():
        return {
            "name": frame.name,
            "program": frame.program,
            "engineering": frame.engineering,
            "chips": [
                {"chip": chip, "state": "unavailable", "reason": "absent input"}
                for chip in (2, 1)
            ],
        }, {}
    require(receipt.is_file() and table.is_file(), "partial measurement")
    meta = json.loads(receipt.read_bytes())
    for key, expected in {
        "name": frame.name,
        "program": frame.program,
        "engineering": frame.engineering,
        "protocol": PINS["PROTOCOL.md"],
        "gaia": GAIA_HASH,
        "psf": PSF_HASH,
        "fits_bytes": frame.size,
    }.items():
        require(meta[key] == expected, f"receipt mismatch: {key}")
    require([d["chip"] for d in meta["chips"]] == [2, 1], "incomplete cell ledger")
    with gzip.open(table, "rb") as stream:
        data = stream.read(MAX_TABLE_BYTES + 1)
    require(
        len(data) <= MAX_TABLE_BYTES and digest(data) == meta["table_sha256"],
        "derived table drift",
    )
    reader = csv.DictReader(io.StringIO(data.decode("ascii")))
    require(tuple(reader.fieldnames or ()) == COLUMNS, "column mismatch")
    rows = {1: [], 2: []}
    seen = set()
    for row in reader:
        chip = int(row["chip"])
        sid = int(row["source_id"])
        require(
            None not in row and chip in rows and sid not in seen,
            "duplicate or invalid star",
        )
        seen.add(sid)
        require(0 <= float(row["shape"]) <= 0.12, "invalid shape")
        rows[chip].append((sid, [float(row[k]) for k in COLUMNS[2:-1]]))
    cells = {}
    for detail in meta["chips"]:
        chip = detail["chip"]
        if detail["state"] == "unavailable":
            require(not rows[chip] and detail.get("reason"), "unaccounted failure")
            continue
        require(detail["state"] == "measured", "invalid cell state")
        ids = np.array([r[0] for r in rows[chip]], dtype=np.int64)
        coords = np.array([r[1] for r in rows[chip]]).reshape(-1, 6)
        require(
            ((coords[:, :2] >= 14) & (coords[:, :2] <= WIDTH - 14)).all(),
            "boundary drift",
        )
        require((np.diff(ids) > 0).all(), "wrong source order")
        stars = Stars(ids, coords[:, :2] / WIDTH, coords[:, 2:4], coords[:, 4:])
        validate_counts(detail, stars)
        cells[chip] = stars
    return meta, cells
