"""Validate measurement receipts and reconstruct fixed reference and check roles."""

import csv
import gzip
import io
import json
import re
from dataclasses import dataclass

import numpy as np

from backend.exposures.fit import WIDTH
from backend.exposures.records import counts_ok
from backend.exposures.sample import PSF_HASH, digest, require, scoring

from .sample import COLUMNS, PINS, WINDOW_PROTOCOL

MAX_TABLE = 4_000_000


@dataclass(frozen=True)
class Stars:
    ids: np.ndarray
    pixel: np.ndarray
    sky: np.ndarray
    idc: np.ndarray
    delivered: np.ndarray
    sigma: np.ndarray

    def __post_init__(self):
        n = len(self.ids)
        require(
            self.ids.dtype.kind == "i"
            and self.ids.shape == (n,)
            and (self.ids > 0).all()
            and (np.diff(self.ids) > 0).all(),
            "invalid source identities",
        )
        for array in (self.pixel, self.sky, self.idc, self.delivered, self.sigma):
            require(
                array.shape == (n, 2) and np.isfinite(array).all(),
                "incomplete star record",
            )
        require(
            ((self.pixel >= 0) & (self.pixel <= WIDTH)).all(), "centroid outside chip"
        )
        require((self.sigma > 0).all(), "invalid formal errors")
        require(len(np.unique(np.rint(self.pixel), axis=0)) == n, "peak reused")

    @property
    def checks(self):
        return np.array([scoring(int(i)) for i in self.ids], dtype=bool)

    @property
    def edge(self):
        xy = self.pixel / WIDTH
        return np.minimum(xy, 1 - xy).min(axis=1) < 1 / 32

    @property
    def references(self):
        return ~self.checks & ~self.edge


def manifest(root, frames):
    allowed = {e.name + suffix for e in frames for suffix in (".csv.gz", ".json")}
    found = {p.name for p in root.iterdir() if p.name != "manifest.json"}
    require(found <= allowed, "unlisted artifact")
    return {name: digest((root / name).read_bytes()) for name in sorted(found)}


def validate_counts(info, stars, n, method):
    selection = info["selection"]
    cuts = (
        "catalog_excluded",
        "outside_linear_guard",
        "failed_inverse_or_round_trip",
        "outside_margin",
        "not_isolated",
        "eligible",
    )
    require(
        all(type(selection[k]) is int and selection[k] >= 0 for k in cuts)
        and sum(selection[k] for k in cuts) == n,
        "incomplete catalogue selection",
    )
    require(0 <= selection["max_round_trip_mas"] <= 0.01, "round trip")
    search = info["search"]
    require(
        search["search_px"] in (8, 40) and search["support"] >= 20,
        "invalid association",
    )
    if search["search_px"] == 40:
        require(
            search["peak"] >= 2 * search["runner_up"]
            and (method != "original" or search.get("initial_failure")),
            "ambiguous shift",
        )
    reference, score = (info["matches"][k] for k in ("reference", "score"))
    shifted = info["displaced"].copy()
    border = shifted.pop("outside_shift", 0)
    require(type(border) is int and border >= 0, "bad displaced margins")
    for tally in (reference, score, shifted):
        counts_ok(tally)
    require(
        sum(reference.values()) + sum(score.values()) == selection["eligible"]
        and sum(shifted.values()) + border == sum(score.values()),
        "candidate counts",
    )
    require(
        reference.get("accepted", 0) == np.count_nonzero(~stars.checks)
        and score.get("accepted", 0) == np.count_nonzero(stars.checks),
        "role mismatch",
    )
    if len(stars.ids):
        audit = info["audit"]
        require(
            all(0 <= audit[k + "_max_mas"] < 0.01 for k in ("idc", "delivered"))
            and len(audit["refits_px"])
            == sum(min(3, t.get("accepted", 0)) for t in (reference, score))
            and all(0 <= v < 0.0001 for v in audit["refits_px"]),
            "invalid measurement check",
        )


def read(root, frame, catalog, method="original"):
    receipt, table = (root / (frame.name + ext) for ext in (".json", ".csv.gz"))
    if not receipt.exists() and not table.exists():
        return None, {}
    require(receipt.is_file() and table.is_file(), "partial observation")
    meta = json.loads(receipt.read_bytes())
    require(
        method in ("original", "broad", "boundary")
        and meta.get("search_policy", "original") == method,
        "wrong search policy",
    )
    if method != "original":
        require(meta["window_protocol"] == WINDOW_PROTOCOL, "search protocol mismatch")
    if method == "broad":
        require(
            all(d["search"]["search_px"] == 40 for d in meta["chips"]),
            "unexpected narrow search",
        )
    expected = {
        "name": frame.name,
        "field": frame.field,
        "program": 11586,
        "protocol": PINS["PROTOCOL.md"],
        "gaia": catalog["sha256"],
        "psf": PSF_HASH,
        "fits_bytes": frame.size,
    }
    for k, v in expected.items():
        require(meta[k] == v, "unexpected " + k)
    require(
        all(re.fullmatch("[0-9a-f]{64}", meta[k + "_sha256"]) for k in ("fits", "gzip"))
        and 0 < meta["gzip_bytes"] <= 180_000_000,
        "archive digest or size",
    )
    h = meta["headers"]
    require(
        abs(h["EXPSTART"] - frame.mjd) * 86400 < 1
        and -1 <= (h["EXPEND"] - h["EXPSTART"]) * 86400 - frame.duration <= 3,
        "clock mismatch",
    )
    require([r["chip"] for r in meta["chips"]] == [2, 1], "missing chip")
    with gzip.open(table, "rb") as src:
        data = src.read(MAX_TABLE + 1)
    require(
        len(data) <= MAX_TABLE and digest(data) == meta["table_sha256"],
        "table mismatch",
    )
    rows = {1: [], 2: []}
    reader = csv.reader(io.StringIO(data.decode("ascii")))
    require(tuple(next(reader)) == COLUMNS, "wrong columns")
    seen = set()
    for row in reader:
        require(len(row) == len(COLUMNS), "ragged measurement")
        chip, sid = map(int, row[:2])
        require(chip in rows and sid not in seen, "duplicate identity or unknown chip")
        seen.add(sid)
        require(
            abs(float(row[-2])) <= 1 and 0 <= float(row[-1]) <= 0.12,
            "invalid correlation or shape",
        )
        rows[chip].append((sid, list(map(float, row[2:-2]))))
    cells = {}
    for info in meta["chips"]:
        chip = info["chip"]
        if info["state"] == "unavailable":
            require(info["reason"] and not rows[chip], "unexplained absence")
            continue
        require(info["state"] == "measured", "unknown measurement state")
        ids = np.array([r[0] for r in rows[chip]], dtype=np.int64)
        values = np.array([r[1] for r in rows[chip]], dtype=float).reshape(-1, 10)
        stars = Stars(ids, *np.split(values, 5, axis=1))
        validate_counts(info, stars, catalog["count"], method)
        cells[chip] = stars
    return meta, cells
