"""Audit the failed coarse associations on one entire visit without a retry."""

import argparse
import tempfile
from collections import Counter
from itertools import product
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.utils import data, iers

from .extract import unpack, validate
from .projection import Catalog, candidates, solutions
from .records import read_measurement
from .sample import STUDY, encoded, inventory, require


def count_peaks(hdus, version, points):
    science = hdus["SCI", version].data
    error = hdus["ERR", version].data
    flags = hdus["DQ", version].data
    counts = Counter()
    offsets = Counter()
    for x, y in points:
        i, j = round(x), round(y)
        tile = science[j - 8 : j + 9, i - 8 : i + 9]
        dy, dx = (v - 8 for v in np.unravel_index(tile.argmax(), tile.shape))
        err = error[j + dy, i + dx]
        intensity = tile.max() - np.median(tile)
        if flags[j + dy, i + dx] != 0:
            counts["flagged"] += 1
        elif not (np.isfinite(intensity) and np.isfinite(err) and err > 0):
            counts["invalid"] += 1
        elif intensity < 20 * err:
            counts["faint"] += 1
        else:
            offsets[int(dx), int(dy)] += 1
            counts["accepted"] += 1

    def near(mode, radius):
        y, x = mode
        return sum(
            n for (u, v), n in offsets.items() if max(abs(x - u), abs(y - v)) <= radius
        )

    mode = max(product(range(-8, 9), repeat=2), key=lambda p: near(p, 1))
    require(sum(counts.values()) == len(points), "lost reference candidate")
    return {
        "references": len(points),
        "peaks": dict(counts),
        "mode_xy": list(reversed(mode)),
        "support": near(mode, 2),
    }


def inspect(root):
    catalog = Catalog.read(root / "gaia.csv")
    report = {}
    for frame in inventory():
        if not frame.name.startswith("jfln02"):
            continue
        receipt, _ = read_measurement(STUDY / "measurements", frame)
        with tempfile.NamedTemporaryFile(dir=root, suffix=".fits") as tmp:
            hashes = unpack(frame, root / "public" / frame.filename, tmp)
            require(all(receipt[k] == v for k, v in hashes.items()), "raw image drift")
            with fits.open(tmp.name, memmap=True) as hdus:
                h = hdus[0].header
                require(receipt["headers"] == validate(frame, hdus), "metadata drift")
                record = {
                    key: h.get(key)
                    for key in (
                        "DATE-OBS",
                        "TIME-OBS",
                        "FGSLOCK",
                        "GYROMODE",
                        "EXPFLAG",
                        "QUALITY",
                        "OBSMODE",
                        "POSTARG1",
                        "POSTARG2",
                    )
                }
                sky = catalog.sky_at((h["EXPSTART"] + h["EXPEND"]) / 2)
                for detail in receipt["chips"]:
                    chip = detail["chip"]
                    version = 3 - chip
                    model, current, _ = solutions(hdus, version)
                    idx, pos, selection = candidates(catalog, sky, model)
                    trial = count_peaks(hdus, version, pos[~catalog.held[idx]])
                    trial.update(
                        unaligned=model.wcs.name,
                        delivered=current.wcs.name,
                        selection=selection,
                        score_candidates=int(catalog.held[idx].sum()),
                    )
                    if detail["state"] == "measured":
                        require(
                            trial["support"] == detail["support"], "support mismatch"
                        )
                    else:
                        require(
                            trial["support"] < 20
                            and detail["reason"] == "fewer than 20 coarse supporters",
                            "failure not reproduced",
                        )
                    record[str(chip)] = trial
                report[frame.name] = record
    require(len(report) == 6, "incomplete diagnostic visit")
    return report


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path)
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        print(encoded(inspect(parser.parse_args().inputs)).decode(), end="")
