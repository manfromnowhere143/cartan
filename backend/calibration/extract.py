"""Optional FITS adapter. Give it a local directory of the three CRDS inputs."""

import hashlib
import json
import sys
from pathlib import Path

SOURCES = {
    "pre": (
        "4bb1536oj_idc.fits",
        "8078ef8a34ecd186592f3ad08ca2c4818ced895c6c3b621944eb0377dcd8f782",
    ),
    "post": (
        "4bb1536cj_idc.fits",
        "9bef1901fdecff5c797e8b277870e16800a79b8f7703a06d23835dcdfbcf6ccf",
    ),
    "control": (
        "4bb1536mj_idc.fits",
        "fd8b8dc04ee08d3cf031dcc78da47a9a0bdd2e4cf4455e0fee72e2d5be4467b5",
    ),
}


def extract(directory: Path) -> dict:
    from astropy.io import fits

    output = {}
    for epoch, (name, digest) in SOURCES.items():
        raw = (directory / name).read_bytes()
        if hashlib.sha256(raw).hexdigest() != digest:
            raise ValueError(f"Changed source {name}")
        with fits.HDUList.fromstring(raw) as hdus:
            header, table = hdus[0].header, hdus[1].data
            if (header["INSTRUME"], header["DETECTOR"], header["NORDER"]) != (
                "ACS",
                "WFC",
                5,
            ):
                raise ValueError("Unexpected instrument or polynomial order")
            records = {}
            for n, row in enumerate(table, 1):
                if (row["DIRECTION"], row["FILTER1"], row["FILTER2"]) != (
                    "FORWARD",
                    "F606W",
                    "CLEAR2L",
                ):
                    continue
                chip = int(row["DETCHIP"])
                geometry = tuple(
                    row[k] for k in ("XSIZE", "YSIZE", "XREF", "YREF", "SCALE")
                )
                if (
                    geometry != (4096, 2048, 2048, 1024, 0.05)
                    or n != 442 + chip
                    or chip not in (1, 2)
                ):
                    raise ValueError(f"Unexpected geometry or selector at {n}")
                for axis in "XY":
                    names = [
                        f"C{axis}{i}{j}" for i in range(1, 6) for j in range(i + 1)
                    ]
                    records[f"{chip}{axis}"] = {k: float(row[k]).hex() for k in names}
            if set(records) != {"1X", "1Y", "2X", "2Y"}:
                raise ValueError("Missing full-frame record")
            output[epoch] = {"file": name, "sha256": digest, "coefficients": records}
    return output


if __name__ == "__main__":
    print(json.dumps(extract(Path(sys.argv[1])), indent=2, sort_keys=True))
