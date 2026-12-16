"""Prospective edge error allowances and actual coarse-window branch diagnostics."""

import json
import sys
import tempfile
from pathlib import Path

import numpy as np
from astropy.io import fits

from backend.exposures.extract import unpack
from backend.exposures.projection import candidates, solutions
from backend.exposures.sample import encoded, require
from backend.servicing.records import read
from backend.servicing.sky import plane

from .catalogue import STUDY, TABLES, Population, inputs

SITES = np.array([[32, 1023.5], [4063, 1023.5], [2047.5, 32], [2047.5, 2015]])


def allowances(s, pop, mjd, wcs):
    """Worst change in predicted position only. No measurement is added."""
    x = s.idc[s.references]
    y = plane(wcs.all_pix2world(SITES, 0), pop.field.axes)
    design = np.column_stack((np.ones(len(x)), x))
    weights = np.column_stack((np.ones(len(y)), y)) @ np.linalg.pinv(design)
    ix = pop.indices(s.ids[s.references])
    cov = pop.sky_cov(ix, pop.differential(ix, mjd))
    w = np.kron(weights, np.eye(2))
    bound = 3 * np.sqrt(np.diag(w @ cov @ w.T)).reshape(-1, 2)
    return [
        {"pixel": pt, "reference_mas": b.tolist(), "remaining_mas": 25 - float(b.max())}
        for pt, b in zip(SITES.tolist(), bound, strict=True)
    ]


def crossing(recipe, pop, mjd, wcs):
    j = pop.indices([int(recipe["id"])])[0]
    change = np.zeros((len(pop.field.catalog.ids), 5))
    change[j] = recipe["offset"]
    positions = []
    for c in [pop.field.catalog, pop.moved(change).catalog]:
        ix, xy, _ = candidates(c, c.sky_at(mjd), wcs)
        require(not c.held[j] and j in ix, "not a search reference")
        positions.append(xy[np.flatnonzero(ix == j)[0]])
    require(
        np.any(np.rint(positions[0]) != np.rint(positions[1])), "no discrete change"
    )
    return {
        "id": recipe["id"],
        "before": positions[0].tolist(),
        "after": positions[1].tolist(),
    }


def screen(raw):
    frames, catalogs, images = inputs()
    plan = json.loads((STUDY / "plan.json").read_bytes())
    candidates_by_name = {
        c["name"]: c
        for c in json.loads((STUDY / "evidence.json").read_bytes())["timely_edge_cases"]
    }
    results = {}
    for f, im in zip(frames, images, strict=True):
        case = candidates_by_name.get(f.name)
        key = f.field.lower() + "-branch"
        branch = f.index == 0 and key in plan
        if not (branch or case):
            continue
        pop = Population.load(f.field, catalogs[f.field])
        meta, cells = read(TABLES, f, catalogs[f.field])
        mjd = (im["start_mjd"] + im["end_mjd"]) / 2
        row = results[f.name] = {}
        with tempfile.NamedTemporaryFile(suffix=".fits") as tmp:
            receipt = unpack(f, raw / "public" / f.filename, tmp)
            require(
                all(meta[k] == v for k, v in receipt.items()), "changed FITS source"
            )
            with fits.open(tmp.name) as hdus:
                for chip in (1, 2):
                    wcs = solutions(hdus, 3 - chip)[0]
                    if branch and chip == 2:
                        row["branch_chip_2"] = crossing(plan[key], pop, mjd, wcs)
                    if case and case["extra"][chip - 1]:
                        row[str(chip)] = allowances(cells[chip], pop, mjd, wcs)
    return results


if __name__ == "__main__":
    print(encoded(screen(Path(sys.argv[1]))).decode(), end="")
