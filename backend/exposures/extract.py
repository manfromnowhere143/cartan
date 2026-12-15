"""Read single public FLCs locally. Only compact matched rows and provenance leave here."""

import argparse
import csv
import gzip
import hashlib
import io
import tempfile
from pathlib import Path

import numpy as np
from astropy.io import fits
from astropy.utils import data, iers

from .photometry import Image, Library, coarse, measure
from .projection import Catalog, candidates, project, solutions
from .sample import (
    COLUMNS,
    GAIA_HASH,
    PINS,
    PSF_HASH,
    digest,
    encoded,
    inventory,
    require,
)


def unpack(frame, source, destination):
    """Bound decompression by the size supplied by the frozen artifact inventory."""
    size = source.stat().st_size
    require(0 < size <= 180_000_000, "invalid transport length")
    raw = hashlib.sha256()
    with source.open("rb") as stream:
        transport = hashlib.file_digest(stream, "sha256").hexdigest()
    with gzip.open(source, "rb") as stream:
        while chunk := stream.read(1024**2):
            require(destination.tell() + len(chunk) <= frame.size, "oversized FITS")
            raw.update(chunk)
            destination.write(chunk)
    require(destination.tell() == frame.size, "truncated FITS")
    destination.flush()
    return {
        "gzip_bytes": size,
        "gzip_sha256": transport,
        "fits_bytes": frame.size,
        "fits_sha256": raw.hexdigest(),
    }


def validate(frame, hdus):
    h = hdus[0].header
    for key, want in {
        "ROOTNAME": frame.name,
        "INSTRUME": "ACS",
        "DETECTOR": "WFC",
        "EXPTIME": 40,
        "SUBARRAY": False,
        "PCTECORR": "COMPLETE",
        "OBSTYPE": "IMAGING",
    }.items():
        require(h[key] == want, f"unexpected {key}")
    require(h["FILENAME"].lower() == frame.filename[:-3], "FITS name mismatch")
    require({h["FILTER1"], h["FILTER2"]} == {"F606W", "CLEAR2L"}, "unexpected filter")
    require(str(h["PROPOSID"]) == frame.program, "program mismatch")
    require(
        abs(h["EXPSTART"] - frame.mjd) * 86400 < 1
        and 39 <= (h["EXPEND"] - h["EXPSTART"]) * 86400 <= 43,
        "exposure timing mismatch",
    )
    for name in ("SCI", "ERR", "DQ"):
        require(
            sorted(x.ver for x in hdus if x.name == name) == [1, 2],
            f"missing or duplicate {name}",
        )
        for version in (1, 2):
            ext = hdus[name, version]
            require(ext.shape == (2048, 4096), "not a full detector")
            if name != "DQ":
                require(ext.header["BUNIT"] == "ELECTRONS", "unknown flux units")
    require(
        [hdus["SCI", v].header["CCDCHIP"] for v in (1, 2)] == [2, 1], "wrong chip order"
    )
    return {
        key: h[key]
        for key in (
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
        )
    }


def extract_chip(hdus, version, library, catalog, sky):
    sci = hdus["SCI", version]
    chip = sci.header["CCDCHIP"]
    image = Image(sci.data, hdus["ERR", version].data, hdus["DQ", version].data, chip)
    before, delivered, key = solutions(hdus, version)
    index, pos, selection = candidates(catalog, sky, before)
    held = catalog.held[index]
    shift, support = coarse(image, pos[~held])
    matches, counts = measure(image, library, pos, shift, held)
    _, displaced = measure(image, library, pos, shift, held, displaced=True)
    selected = np.array([row[0] for row in matches], dtype=int)
    current, roundtrip = project(delivered, sky[index[selected]])
    require((roundtrip <= 0.01).all(), "delivered WCS does not invert for every match")
    table = []
    for (i, x, y, shape), aligned in zip(matches, current, strict=True):
        measured = np.array([x, y])
        coords = (*pos[i], *(measured - pos[i]), *(measured - aligned))
        table.append(
            (
                chip,
                int(catalog.ids[index[i]]),
                *(f"{v:.7f}" for v in coords),
                f"{shape:.7f}",
            )
        )
    record = {
        "chip": chip,
        "version": version,
        "unaligned_key": key,
        "unaligned_name": before.wcs.name,
        "delivered_name": delivered.wcs.name,
        "selection": selection,
        "coarse_shift": shift.tolist(),
        "support": support,
        "matches": counts,
        "displaced": displaced["score"],
        "state": "measured",
    }
    return record, table


def extract_frame(frame, root, library, catalog):
    record = {
        "name": frame.name,
        "program": frame.program,
        "engineering": frame.engineering,
        "protocol": PINS["PROTOCOL.md"],
        "gaia": GAIA_HASH,
        "psf": PSF_HASH,
        "chips": [],
    }
    rows = []
    source = root / "public" / frame.filename
    with tempfile.NamedTemporaryFile(dir=root, suffix=".fits") as tmp:
        record.update(unpack(frame, source, tmp))
        with fits.open(tmp.name, mode="readonly", memmap=True) as hdus:
            record["headers"] = validate(frame, hdus)
            sky = catalog.sky_at(
                (hdus[0].header["EXPSTART"] + hdus[0].header["EXPEND"]) / 2
            )
            for version in (1, 2):
                try:
                    info, accepted = extract_chip(hdus, version, library, catalog, sky)
                except (ValueError, KeyError) as exc:
                    info = {
                        "chip": hdus["SCI", version].header["CCDCHIP"],
                        "state": "unavailable",
                        "reason": str(exc),
                    }
                else:
                    rows.extend(accepted)
                record["chips"].append(info)
    text = io.StringIO()
    writer = csv.writer(text, lineterminator="\n")
    writer.writerow(COLUMNS)
    writer.writerows(sorted(rows))
    table = text.getvalue().encode("ascii")
    record["table_sha256"] = digest(table)
    return record, table


def write_frame(out, record, table):
    prefix = out / record["name"]
    # The JSON receipt is written last. A partial table has no valid receipt.
    with prefix.with_suffix(".csv.gz").open("xb") as stream:
        with gzip.GzipFile(
            fileobj=stream, mode="wb", filename="", mtime=0, compresslevel=9
        ) as gz:
            gz.write(table)
    with prefix.with_suffix(".json").open("xb") as stream:
        stream.write(encoded(record))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("inputs", type=Path)
    cli.add_argument("out", type=Path)
    cli.add_argument("phase", choices=("engineering", "later"))
    cli.add_argument("--frame", help="one identifier from the specified population")
    args = cli.parse_args()
    frames = [
        f
        for f in inventory()
        if f.engineering == (args.phase == "engineering")
        and args.frame in (None, f.name)
    ]
    require(frames, "identifier outside phase")
    args.out.mkdir(parents=True, exist_ok=True)
    with (
        data.conf.set_temp("allow_internet", False),
        iers.conf.set_temp("auto_download", False),
    ):
        library = Library(args.inputs / "psf-primary.fits")
        catalog = Catalog.read(args.inputs / "gaia.csv")
        for frame in frames:
            print(frame.name, flush=True)
            if not (args.inputs / "public" / frame.filename).exists():
                print("  missing product", flush=True)
                continue
            record, table = extract_frame(frame, args.inputs, library, catalog)
            write_frame(args.out, record, table)
            for detail in record["chips"]:
                print(
                    " ",
                    detail["chip"],
                    detail["state"],
                    detail.get("reason", ""),
                    {
                        k: v.get("accepted", 0)
                        for k, v in detail.get("matches", {}).items()
                    },
                    flush=True,
                )


if __name__ == "__main__":
    main()
