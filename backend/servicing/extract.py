"""One-pass image measurement with independent forward and centroid checks."""

import argparse
import csv
import io
import tempfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.utils import data, iers

from backend.exposures.check_images import forward, refit
from backend.exposures.extract import unpack, write_frame
from backend.exposures.photometry import Image, Library, measure
from backend.exposures.projection import angular_mas, candidates, solutions
from backend.exposures.sample import PSF_HASH, digest, require

from .association import associate
from .sample import COLUMNS, PINS, WINDOW_PROTOCOL, inventory
from .sky import Field, plane


def headers(frame, hdus):
    h = hdus[0].header
    expected = {
        "ROOTNAME": frame.name,
        "TARGNAME": frame.field,
        "PROPOSID": 11586,
        "INSTRUME": "ACS",
        "DETECTOR": "WFC",
        "EXPTIME": frame.duration,
        "SUBARRAY": False,
        "OBSTYPE": "IMAGING",
        "PCTECORR": "COMPLETE",
    }
    for k, value in expected.items():
        require(h[k] == value, f"unexpected {k}")
    require(h["FILENAME"].lower() == frame.filename[:-3], "wrong artifact")
    require({h["FILTER1"], h["FILTER2"]} == {"F606W", "CLEAR2L"}, "wrong filter")
    require(
        abs(h["EXPSTART"] - frame.mjd) * 86400 < 1
        and -1 <= (h["EXPEND"] - h["EXPSTART"]) * 86400 - frame.duration <= 3,
        "wrong exposure time",
    )
    for kind in ("SCI", "ERR", "DQ"):
        require(
            sorted(a.ver for a in hdus if a.name == kind) == [1, 2],
            "incomplete detectors",
        )
        for version in (1, 2):
            ext = hdus[kind, version]
            require(ext.shape == (2048, 4096), "unexpected image dimensions")
            if kind != "DQ":
                require(ext.header["BUNIT"] == "ELECTRONS", "unknown flux units")
    require([hdus["SCI", i].header["CCDCHIP"] for i in (1, 2)] == [2, 1], "chip order")
    keys = (
        "DATE",
        "EXPSTART",
        "EXPEND",
        "CAL_VER",
        "APERTURE",
        "PCTETAB",
        "IDCTAB",
        "NPOLFILE",
        "D2IMFILE",
        "POSTARG1",
        "POSTARG2",
        "QUALITY",
    )
    return {k: h.get(k) for k in keys}


def audit(hdus, version, key, at, measured, roles, mapped, models, image):
    checks = {}
    for name, coords, suffix in zip(
        ("idc", "delivered"), mapped, (key, ""), strict=True
    ):
        alt = forward(hdus, version, suffix, measured)
        diff = float(angular_mas(alt, coords).max())
        require(diff < 0.01, "independent forward projection")
        checks[name + "_max_mas"] = diff
    errors = []
    for held in (True, False):
        ix = np.flatnonzero(roles == held)
        if len(ix):
            for j in np.unique(ix[[0, len(ix) // 2, -1]]):
                errors.append(
                    refit(
                        image.data, image.error, models, image.chip, at[j], measured[j]
                    )
                )
    require(errors and max(errors) < 0.0001, "independent centroid refit")
    checks["refits_px"] = errors
    return checks


def extract_chip(hdus, version, field, sky, uncertainty, psf, models, method):
    chip = hdus["SCI", version].header["CCDCHIP"]
    image = Image(*(hdus[k, version].data for k in ("SCI", "ERR", "DQ")), chip)
    unaligned, delivered, key = solutions(hdus, version)
    catalog = field.catalog
    ids, pos, selection = candidates(catalog, sky, unaligned)
    held = catalog.held[ids]
    shift, search = associate(image, pos[~held], method)
    desc = {
        "chip": chip,
        "selection": selection,
        "unaligned": unaligned.wcs.name,
        "delivered": delivered.wcs.name,
        "search": search,
    }
    if shift is None:
        return {
            **desc,
            "state": "unavailable",
            "reason": "no reliable coarse shift",
        }, []
    matched, counts = measure(image, psf, pos, shift, held)
    _, control = measure(image, psf, pos, shift, held, displaced=True)
    desc.update(
        state="measured",
        shift=shift.tolist(),
        matches=counts,
        displaced=control["score"],
    )
    if not matched:
        return desc, []
    selection, x, y, shape = zip(*matched, strict=True)
    selected = np.asarray(selection, dtype=int)
    source = ids[selected]
    measured = np.column_stack([x, y])
    require(len(np.unique(np.rint(measured), axis=0)) == len(source), "peak reused")
    mapped = [wcs.all_pix2world(measured, 0) for wcs in (unaligned, delivered)]
    desc["audit"] = audit(
        hdus,
        version,
        key,
        pos[selected] + shift,
        measured,
        held[selected],
        mapped,
        models,
        image,
    )
    values = np.column_stack(
        [
            measured,
            plane(sky[source], field.axes),
            *(plane(z, field.axes) for z in mapped),
            uncertainty[source],
            shape,
        ]
    )
    require(np.isfinite(values).all(), "invalid extracted coordinate")
    rows = [
        (chip, int(i), *(f"{a:.7f}" for a in row))
        for i, row in zip(catalog.ids[source], values, strict=True)
    ]
    return desc, rows


def extract(frame, raw, field, meta, psf, models, method="original"):
    record = {
        "name": frame.name,
        "field": frame.field,
        "program": 11586,
        "protocol": PINS["PROTOCOL.md"],
        "gaia": meta["sha256"],
        "psf": PSF_HASH,
        "chips": [],
    }
    if method != "original":
        record.update(search_policy=method, window_protocol=WINDOW_PROTOCOL)
    rows = []
    with tempfile.NamedTemporaryFile(dir=raw, suffix=".fits") as tmp:
        record.update(unpack(frame, raw / "public" / frame.filename, tmp))
        with fits.open(tmp.name, memmap=True) as hdus:
            h = record["headers"] = headers(frame, hdus)
            sky, sigma = field.at((h["EXPSTART"] + h["EXPEND"]) / 2)
            for v in (1, 2):
                desc, table = extract_chip(
                    hdus, v, field, sky, sigma, psf, models, method
                )
                record["chips"].append(desc)
                rows.extend(table)
    require(len({r[1] for r in rows}) == len(rows), "ID straddles detectors")
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(COLUMNS)
    writer.writerows(sorted(rows))
    table = text.getvalue().encode("ascii")
    record["table_sha256"] = digest(table)
    return record, table


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("raw", type=Path)
    p.add_argument("destination", type=Path)
    p.add_argument("--frame", help="only this one observation")
    p.add_argument(
        "--method", choices=("original", "broad", "boundary"), default="original"
    )
    args = p.parse_args()
    frames, catalogs = inventory()
    selected = [e for e in frames if args.frame in (None, e.name)]
    require(selected, "unknown observation")
    args.destination.mkdir(parents=True, exist_ok=True)
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        path = args.raw / "psf-primary.fits"
        psf, models = Library(path), fits.getdata(path, header=True)
        for frame in selected:
            if not (args.raw / "public" / frame.filename).is_file():
                print(frame.name, "missing", flush=True)
                continue
            meta = catalogs[frame.field]
            field = Field.read(args.raw, frame.field, meta)
            record, table = extract(
                frame, args.raw, field, meta, psf, models, args.method
            )
            write_frame(args.destination, record, table)
            print(
                frame.name,
                [(x["state"], x["search"]["support"]) for x in record["chips"]],
                flush=True,
            )


if __name__ == "__main__":
    main()
