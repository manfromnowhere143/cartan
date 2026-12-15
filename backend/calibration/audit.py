"""Independent diagnostic with raw FITS, direct powers and NumPy least squares.

Only source names and file digests are shared with the FITS adapter. This
check reads fixed row positions, not the extracted coefficient records.
"""

import hashlib
import json
import sys
from fractions import Fraction
from itertools import combinations, product
from pathlib import Path

from .extract import SOURCES
from .fields import PACKET, evaluate, fields

TOL = 1e-9


def read(directory):
    from astropy.io import fits

    tables = {}
    for label, (name, digest) in SOURCES.items():
        path = directory / name
        if hashlib.sha256(path.read_bytes()).hexdigest() != digest:
            raise ValueError("Unexpected reference file")
        with fits.open(path, memmap=False) as hdus:
            tables[label] = {}
            for i in (442, 443):
                row = hdus[1].data[i]
                if (row["DETCHIP"], row["FILTER1"], row["FILTER2"]) != (
                    i - 441,
                    "F606W",
                    "CLEAR2L",
                ):
                    raise ValueError("Unexpected audit selector")
                tables[label][str(i - 441)] = {
                    k: float(row[k])
                    for k in row.array.names
                    if k.startswith(("CX", "CY"))
                    or k in ("XREF", "YREF", "SCALE", "XSIZE", "YSIZE")
                }
    return tables


def apply(table, channel, uv):
    """Raw detector coordinates, native FITS names and plate scale."""
    row = table[channel[0]]
    x = 1 + (row["XSIZE"] - 1) * uv[:, 0] - row["XREF"]
    y = 1 + (row["YSIZE"] - 1) * uv[:, 1] - row["YREF"]
    return (
        sum(
            a * x ** int(k[3]) * y ** (int(k[2]) - int(k[3]))
            for k, a in row.items()
            if k.startswith("C" + channel[1])
        )
        / row["SCALE"]
    )


def design(uv, d):
    import numpy as np

    x, y = (2 * uv - 1).T
    columns = (np.ones_like(x), x, y, 3 * x * x - 1, x * y, 3 * y * y - 1)
    return np.column_stack(columns[: (1, 3, 6)[d]])


def audit(directory):
    import numpy as np

    data = read(directory)
    report = json.loads((PACKET / "results.json").read_bytes())
    followup = json.loads((PACKET / "challenge.json").read_bytes())
    main, control = fields()
    # Cell centres are distinct from both reference patterns except the centre.
    # Even dimensions also keep that centre out of the check set.
    lattice = tuple(
        product(
            (Fraction(2 * i + 1, 64) for i in range(32)),
            (Fraction(2 * i + 1, 32) for i in range(16)),
        )
    )
    uv = np.array(lattice, dtype=float)

    def delta(k, points):
        return apply(data["post"], k, points) - apply(data["pre"], k, points)

    worst_field = 0.0
    for k in main:
        for reference, exact in (
            (delta(k, uv), main[k]),
            (apply(data["control"], k, uv) - apply(data["post"], k, uv), control[k]),
        ):
            transformed = np.array([float(evaluate(exact, p)) for p in lattice])
            worst_field = max(worst_field, float(np.max(abs(transformed - reference))))
    if worst_field > TOL:
        raise ArithmeticError("Raw and expanded fields disagree")

    maximum_difference = 0.0
    fits_checked = 0
    counts_checked = 0
    for margin in (1 / 8, 1 / 16):
        grid = np.array(list(product([margin, 0.5, 1 - margin], repeat=2)))
        for d, family in enumerate(("translation", "affine", "quadratic")):
            if margin == 1 / 16 and d == 0:
                continue
            info = report["fit_families"][family]
            if margin == 1 / 8:
                matrix = design(grid, d)
                counts = [0] + [
                    sum(
                        int(
                            np.linalg.matrix_rank(matrix[list(indices)])
                            == matrix.shape[1]
                        )
                        for indices in combinations(range(9), n)
                    )
                    for n in range(1, 10)
                ]
                if counts != info["identified_by_number_retained_0_to_9"]:
                    raise ArithmeticError("Independent rank count differs")
                counts_checked += 512
            for layout, points in (
                ("full", grid),
                ("corner_lost", grid[:-1]),
                ("row_lost", grid[grid[:, 1] < 1 - margin]),
            ):
                result = (
                    info["finite_references"][layout]
                    if margin == 1 / 8
                    else followup["wider_grid"][layout][family]
                )
                matrix = design(points, d)
                identified = np.linalg.matrix_rank(matrix) == matrix.shape[1]
                if identified != (result["status"] == "identified"):
                    raise ArithmeticError("Inconsistent visibility handling")
                if not identified:
                    continue
                for k, record in result["axes"].items():
                    q = np.linalg.lstsq(matrix, delta(k, points), rcond=None)[0]
                    witness = [float(Fraction(t)) for t in record["lower_witness_uv"]]
                    sample = np.vstack((uv, witness))
                    errors = abs(delta(k, sample) - design(sample, d) @ q)
                    lo, hi = map(float, record["maximum_px"])
                    difference = abs(float(errors[-1]) - lo)
                    if np.max(errors) > hi + TOL or difference > 2 * TOL:
                        raise ArithmeticError(
                            "Sparse fit does not reproduce the enclosure"
                        )
                    maximum_difference = max(maximum_difference, difference)
                    fits_checked += 1
    return {
        "field_comparisons": 2 * len(main) * len(uv),
        "max_raw_difference_px": worst_field,
        "independent_rank_checks": counts_checked,
        "least_squares_axis_fits_checked": fits_checked,
        "max_difference_from_outward_rounded_witness_px": maximum_difference,
        "diagnostic_tolerance_px": TOL,
        "science_images_scored": 0,
    }


if __name__ == "__main__":
    print(json.dumps(audit(Path(sys.argv[1])), indent=2, sort_keys=True))
