"""Replay a single epoch change on every timely image of a field."""

import argparse
import gzip
import json
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.utils import data, iers

from backend.exposures.extract import write_frame
from backend.exposures.photometry import Library
from backend.exposures.sample import digest, encoded, require
from backend.servicing.audit import check_catalogue
from backend.servicing.compare import evaluate
from backend.servicing.extract import extract
from backend.servicing.records import read
from backend.servicing.service import image as combine, timeline
from backend.servicing.sky import triad, plane

from .catalogue import STUDY, TABLES, Population, inputs
from .check import crosscheck
from .fixed import direction


def offset(pop, recipe, first, cells, cert):
    ids = pop.field.catalog.ids
    mode = recipe["mode"]
    step = np.zeros((len(ids), 5))
    cost = None
    if mode == "face":
        u = direction(pop, cells, first, cert)
        step = pop.action(u)
        u *= recipe["radius"] / np.sqrt(np.sum(u * step))
        step = pop.action(u)
        cost = float(np.sqrt(np.sum(u * step)))
        # Check the cost by factoring the separate formal and spatial modes.
        local = np.linalg.cholesky(pop.field.cov)
        power = np.linalg.norm(np.einsum("nij,ni->nj", local, u)) ** 2
        for k, kernel in enumerate(pop.spatial, 2):
            power += np.linalg.norm(np.linalg.cholesky(kernel).T @ u[:, k]) ** 2
        require(abs(np.sqrt(power) - cost) < 1e-10, "inconsistent epoch cost")
    elif mode == "star":
        i = pop.indices([int(recipe["id"])])[0]
        step[i] = recipe["offset"]
        # This feasible decomposition uses no spatial modes.
        cost = float(
            np.linalg.norm(
                np.linalg.solve(np.linalg.cholesky(pop.field.cov[i]), step[i])
            )
        )
    elif mode == "frame":
        e, n, _ = triad(pop.field.catalog.astrometry[:, :2])
        axis = np.array([1.0, -2.0, 3.0]) / np.sqrt(14)
        axes = np.column_stack([n @ axis, -e @ axis])
        step[:, :2] = axes * recipe["orientation_mas"]
        step[:, 3:] = axes * recipe["spin_mas_yr"]
    else:
        require(mode == "zero", "unknown replay")
    j = np.argmax(np.linalg.norm(step, axis=1))
    return step, {
        "cost_upper": cost,
        "largest_id": str(ids[j]) if step.any() else None,
        "largest_step": step[j].tolist(),
        "epoch_sha256": digest(step.astype("<f8").tobytes()),
    }


def summarize(frame, meta, cells, original, table, start):
    evaluations = {
        str(i): evaluate(cells[i], i) if i in cells else {"state": "unavailable"}
        for i in (1, 2)
    }
    raw = combine(frame, meta, evaluations)

    def ids(cc):
        return {(k, int(t)) for k, s in cc.items() for t in s.ids}

    before, after = ids(original), ids(cells)
    end = round((raw["end_mjd"] - start) * 86400, 6)
    scores = {
        k: v["scores_mas"]["idc_affine"]["max"]
        for k, v in evaluations.items()
        if "scores_mas" in v
    }
    result = {
        "name": frame.name,
        "states": {k: v["state"] for k, v in evaluations.items()},
        "control": raw["control"],
        "end_s": end,
        "scores": scores,
        "accept": raw["state"] == "covered"
        and end <= 900
        and max(scores.values()) <= 25,
        "added": [[k, str(i)] for k, i in sorted(after - before)],
        "lost": [[k, str(i)] for k, i in sorted(before - after)],
        "table": digest(table),
        "receipt": digest(encoded(meta)),
    }
    result["independent"] = crosscheck(table, meta, start, result)
    return result, raw


def one(recipe, raw, path):
    frames, catalogs, images = inputs()
    name = recipe["field"]
    meta = catalogs[name]
    pop = Population.load(name, meta)
    fixed = json.loads((STUDY / "fixed.json").read_bytes())["fields"][name]
    first_start = next(im["start_mjd"] for im in images if im["field"] == name)
    pairs = [
        (f, im)
        for f, im in zip(frames, images, strict=True)
        if f.field == name and round(86400 * (im["end_mjd"] - first_start), 6) <= 900
    ]
    require([f.name for f, _ in pairs] == fixed["timely"], "deadline mismatch")
    first = pairs[0][1]
    start = first["start_mjd"]
    _, cells = read(TABLES, pairs[0][0], meta)
    step, change = offset(
        pop,
        recipe,
        first,
        cells,
        fixed["fixed_radius"]["joint"] if recipe["mode"] == "face" else None,
    )
    field = pop.moved(step)
    if raw:
        path.mkdir(parents=True, exist_ok=False)
        lib = Library(raw / "psf-primary.fits")
        models = fits.getdata(raw / "psf-primary.fits", header=True)
    reports, records = [], []
    for f, original in pairs:
        base, old = read(TABLES, f, meta)
        if raw:
            record, table = extract(f, raw, field, meta, lib, models)
            record["scenario"] = recipe
            record["epoch_sha256"] = change["epoch_sha256"]
            write_frame(path, record, table)
        record, cells = read(path, f, meta)
        require(
            record["scenario"] == recipe
            and record["epoch_sha256"] == change["epoch_sha256"],
            "wrong scenario",
        )
        for k in ("fits_sha256", "gzip_sha256", "headers"):
            require(base[k] == record[k], "changed image")
        if recipe["mode"] == "zero":
            require(
                all(base[k] == record[k] for k in base), "nominal measurement changed"
            )
        mid = (original["start_mjd"] + original["end_mjd"]) / 2
        sky, _ = field.at(mid)
        alternative, _, _ = check_catalogue(field, meta["center"], mid)
        require(
            np.max(abs(alternative - plane(sky, field.axes))) < 1e-5,
            "independent projection",
        )
        for s in cells.values():
            expected = (
                plane(sky[pop.indices(s.ids)], field.axes) if len(s.ids) else s.sky
            )
            require(
                np.allclose(expected, s.sky, rtol=0, atol=5.1e-8),
                "stale epoch or source",
            )
        table = gzip.decompress((path / (f.name + ".csv.gz")).read_bytes())
        report, row = summarize(f, record, cells, old, table, start)
        reports.append(report)
        records.append(row)
    verdict = timeline(records, "idc_affine")["thresholds_mas"]["25"]
    accept = verdict.get("clocks", {}).get("900", {}).get("state") == "in_window"
    require(accept == any(i["accept"] for i in reports), "field decision")
    return {
        "recipe": recipe,
        "perturbation": change,
        "original": fixed["accept"],
        "accept": accept,
        "images": reports,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--raw", type=Path)
    parser.add_argument("--out", type=Path)
    args = parser.parse_args()
    require(bool(args.raw) == bool(args.out), "raw and new output required together")
    dest = args.out or STUDY / "trials"
    if args.out:
        dest.mkdir(parents=True, exist_ok=False)
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        reports = {}
        for key, recipe in json.loads((STUDY / "plan.json").read_bytes()).items():
            require(key.replace("-", "").isalnum(), "invalid trial label")
            record = one(recipe, args.raw, dest / key)
            if record["accept"] != record["original"]:
                gaps = [
                    abs(max(row["scores"].values()) - 25)
                    for row in record["images"]
                    if row["control"]["passed"]
                    and all(x == "covered" for x in row["states"].values())
                ]
                if gaps:
                    require(
                        min(gaps) >= 1e-4, "threshold too close for a score witness"
                    )
            reports[key] = record
            print(
                key,
                record["original"],
                "to",
                record["accept"],
                [r["scores"] for r in record["images"]],
                flush=True,
            )
    if args.out:
        (dest / "summary.json").write_bytes(encoded(reports))
    else:
        require(
            encoded(reports) == (dest / "summary.json").read_bytes(), "changed witness"
        )


if __name__ == "__main__":
    main()
