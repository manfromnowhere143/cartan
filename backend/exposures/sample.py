"""Fixed eligibility and roles. No FITS or numerical dependencies."""

import csv
import hashlib
import io
import json
from collections import Counter, defaultdict
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path

STUDY = Path(__file__).resolve().parents[2] / "research/successor/exposure-replay"
PINS = {
    "PROTOCOL.md": "1c7fd2909d34d0b0e44c0da1f62a5a1cf8d4b5539178df1c90dc6f1b3c6b7a24",
    "exposures.csv": "d5da08b708566c583477ab553e25067dae05f00da902c0022f2df7f008583327",
    "products.csv": "b845eff9f61869c4ea23ec622a209418dd4f390f2631fd84b27319c4cba5f696",
    "frames.csv": "f0dbef0dc346386813d8c2c8e2536f5b77a014b4af75a25c90dffc8b5c422485",
}
PSF_HASH = "6f0438f15faa7d6abe3924cc3b43073d8e46047a27abe96fbce6d2553c70a1d4"
GAIA_HASH = "7be98503accc86b7b032f2e3fa196411933274490cd3f6f9895ac73c9637d530"
ENGINEERING = "16525"
COLUMNS = (
    "chip",
    "source_id",
    "x",
    "y",
    "dx",
    "dy",
    "delivered_dx",
    "delivered_dy",
    "shape",
)


def require(ok, reason):
    if not ok:
        raise ValueError(reason)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def pinned(path: Path, expected: str) -> bytes:
    data = path.read_bytes()
    require(digest(data) == expected, f"input drift: {path.name}")
    return data


def encoded(record) -> bytes:
    return (
        json.dumps(record, indent=2, sort_keys=True, allow_nan=False) + "\n"
    ).encode()


@lru_cache(maxsize=16000)
def scoring(source_id: int) -> bool:
    require(type(source_id) is int and 0 < source_id < 2**63, "bad Gaia identifier")
    return int(digest(f"cartan-017:{source_id}".encode("ascii")), 16) % 3 == 0


@dataclass(frozen=True)
class Frame:
    name: str
    program: str
    mjd: float
    size: int
    partner: str
    first: bool

    @property
    def engineering(self) -> bool:
        return self.program == ENGINEERING

    @property
    def filename(self) -> str:
        return self.name + "_flc.fits.gz"


def inventory(root: Path = STUDY) -> list[Frame]:
    tables = {}
    for key, value in PINS.items():
        data = pinned(root / key, value)
        if key.endswith(".csv"):
            tables[key] = list(csv.DictReader(io.StringIO(data.decode("ascii"))))

    def name(row):
        return row["observation_id"]

    products = tables["products.csv"]
    eligible = [
        r
        for r in products
        if r["artifact_id"] == name(r) + "_flc.fits"
        and not r["members_number"]
        and "0" < r["release_date"] < "2026-12-16"
        and float(r["exposure_duration"]) > 0
    ]
    short = {name(r) for r in tables["exposures.csv"]}
    require(
        len(short) == 16 and short.isdisjoint(map(name, eligible)),
        "eligibility changed",
    )
    duration = min(float(r["exposure_duration"]) for r in eligible)
    rows = [r for r in eligible if float(r["exposure_duration"]) == duration]
    require(duration == 40 and rows == tables["frames.csv"], "incorrect sample")
    require(len(set(map(name, rows))) == len(rows) == 36, "missing or repeated frame")
    groups = defaultdict(list)
    for row in rows:
        groups[(name(row)[:6], row["ra"], row["dec"])].append(row)
    result = []
    for pair in groups.values():
        require(
            len(pair) == 2 and pair[0]["proposal_id"] == pair[1]["proposal_id"],
            "invalid pair",
        )
        for i, row in enumerate(pair):
            result.append(
                Frame(
                    name(row),
                    row["proposal_id"],
                    float(row["start_time_mjd"]),
                    int(row["size_uncompr"]),
                    name(pair[1 - i]),
                    i == 0,
                )
            )
    require([f.name for f in result] == list(map(name, rows)), "pair order changed")
    require(
        Counter(f.engineering for f in result) == {True: 6, False: 30},
        "population drift",
    )
    return result
