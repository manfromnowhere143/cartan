"""Reconcile the European Hubble archive inventory with Dotter et al., Table 1."""

import csv
import io
import json
from dataclasses import dataclass
from pathlib import Path

from backend.exposures.sample import pinned, require

ROOT = Path(__file__).resolve().parents[2] / "research/successor/servicing"
WINDOW_PROTOCOL = "2657b2c5135a07ce415ca9fd72ffeb00a26e876d01642970cb82bec9c9b8f1e5"
PINS = {
    "INFERENCE.md": "3303bdafbd65f1be27e3abced09ae89a74e7e352cac626df4e07b2a7f1149c4c",
    "PROTOCOL.md": "da88c759f849102c7e0c92174b22e3eb0c19fc280e29b5c53aaafce8513e60bb",
    "frames.csv": "ffc6fbb02fda8a77aa8f76c01b134b3bcec9f499aaa504344115d7b5a1b0a710",
    "program.sql": "05bd297664ade7a3a993473a4e09dd36714508c7b4903d7f8b226687a4c193ac",
    "catalogs.json": "79216f91ca769c44d0458c2794909be02b57e2f125dfb98bef465533f5a97123",
}
LOG = {
    "NGC6426": ("jb1604", 45, 500),
    "NGC7006": ("jb1605", 45, 505),
    "PYXIS": ("jb1601", 50, 517),
    "PALOMAR15": ("jb1606", 10, 550),
    "IC4499": ("jb1603", 60, 603),
    "RUPRECHT106": ("jb1602", 55, 550),
}
COLUMNS = (
    "chip",
    "source_id",
    "x_px",
    "y_px",
    "east_mas",
    "north_mas",
    "idc_east_mas",
    "idc_north_mas",
    "delivered_east_mas",
    "delivered_north_mas",
    "sigma_east_mas",
    "sigma_north_mas",
    "corr",
    "shape",
)


@dataclass(frozen=True)
class Exposure:
    name: str
    field: str
    index: int
    mjd: float
    duration: float
    size: int

    @property
    def filename(self):
        return self.name + "_flc.fits.gz"


def inventory(root=ROOT):
    pinned_inputs = {
        name: pinned(root / name, checksum) for name, checksum in PINS.items()
    }
    catalogs = json.loads(pinned_inputs["catalogs.json"])
    rows = list(
        csv.DictReader(io.StringIO(pinned_inputs["frames.csv"].decode("ascii")))
    )
    require(catalogs.keys() == LOG.keys(), "catalogue coverage")
    result = []
    for field, (prefix, short, long) in LOG.items():
        group = [r for r in rows if r["target_name"] == field]
        durations = [short] + [long] * 4
        if field == "PALOMAR15":
            durations.extend([65] + [550] * 4)
        require(len(group) == len(durations), "missing exposure")
        require(
            [group[0]["ra"], group[0]["dec"]] == catalogs[field]["center"],
            "wrong tangent plane",
        )
        for index, (row, duration) in enumerate(zip(group, durations, strict=True)):
            name = row["observation_id"]
            require(
                name.startswith(prefix)
                and row["proposal_id"] == "11586"
                and row["artifact_id"] == name + "_flc.fits"
                and row["calibration_level"] == "2"
                and not row["members_number"]
                and "0" < row["release_date"] < "2026-12-16"
                and float(row["exposure_duration"]) == duration,
                "inventory mismatch",
            )
            result.append(
                Exposure(
                    name,
                    field,
                    index,
                    float(row["start_time_mjd"]),
                    duration,
                    int(row["size_uncompr"]),
                )
            )
    require(len(rows) == len({x.name for x in result}) == 35, "wrong population")
    require(
        [x.name for x in result] == [r["observation_id"] for r in rows]
        and all(a.mjd < b.mjd for a, b in zip(result, result[1:])),
        "not chronological",
    )
    return result, catalogs
