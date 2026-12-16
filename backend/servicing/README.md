# Reproduce the post-repair imaging tests

[Study](../../research/successor/servicing/README.md) ·
[Image protocol](../../research/successor/servicing/PROTOCOL.md) ·
[Window comparison](../../research/decisions/ADR-020.md) ·
[Catalogue sensitivity](../../research/successor/servicing/INFERENCE.md)

Start at the repository root. The retained positions support both offline
replays. No archive connection, device interface or account is required
for scoring. The reference run used CPython 3.12.13 and the existing
[pinned image libraries](../exposures/requirements.txt). With `uv` available,

```sh
work=$(mktemp -d)
uv venv --python 3.12.13 "$work/env"
py="$work/env/bin/python"
uv pip install --python "$py" --only-binary :all: -r backend/exposures/requirements.txt
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
"$py" -B -m backend.servicing.replay
"$py" -B -m backend.servicing.window
"$py" -B -m unittest discover -s backend/servicing/checks
```

The replay checks exact bytes in the recorded numerical environment.
Different numerical libraries can select different feasible witnesses.
For a platform comparison use `--new` with a fresh output directory
for the image replay or a fresh file for the window replay. Examine
numerical differences separately. Do not overwrite the original results.

## What enters each calculation

* [Inventory](sample.py) checks the archive list against the published
  observing log. [Sky coordinates](sky.py) carry each source and its
  formal errors to the mid-exposure time. The raw queries stay external.
* [Association](association.py) and [extraction](extract.py) operate on
  one full-size image at a time. They use the [previous core estimator](../exposures/photometry.py),
  [unaligned distortion projection](../exposures/projection.py) and
  [independent numerical checks](../exposures/check_images.py).
* [Records](records.py) checks table digests, exposure and catalogue
  identities, units, accepted and rejected counts, roles and detector
  states. In each gzip CSV, source IDs are exact integers. Avoid binary64
  when loading IDs. The first two coordinates are zero-based detector
  centroids in pixels. The next six are east and north in mas for Gaia,
  unaligned WCS and delivered WCS. Formal coordinate errors are in mas.
  The correlation and shape residual are dimensionless.
* [Plate fits](compare.py) compare two static shapes and ordinary maps
  on common accepted stars. [Stress calculation](stress.py) uses affine
  prediction weights to bound each comparison. Reversal witnesses give
  pairs of scaled east and north shifts, first the interior references
  and then the withheld stars, in increasing source-ID order per group.
* [Acquisition clocks](service.py) combine the two chips within an
  exposure. [Replay](replay.py) never selects an image using one chip
  from another time. [Window comparison](window.py) chooses from two
  extractions before accessing the score for that policy. It never
  updates the original verdict.

## Remeasure from the archive

Use the [source ledger](../../research/successor/servicing/SOURCES.md)
to assemble a separate local directory `raw` containing the following.

1. `public/<observation_id>_flc.fits.gz` for each of the 35 observations.
   Verify the gzip and FITS SHA-256 values in the original receipts.
2. The six `<target_name>.csv` responses, named exactly as in
   [catalogs.json](../../research/successor/servicing/catalogs.json).
3. The [F606W post-SM4 library](../../research/successor/exposure-replay/SOURCES.md#image-model)
   as `psf-primary.fits`. Use the decoded FITS bytes at the published hash.

The reader needs room for one temporary uncompressed FITS file under
`raw`. Set `crds` to a separate directory with the pinned
[pre- and post-repair tables](../../research/successor/calibration-transfer/SOURCES.md#instrument-and-reference-data).
Use fresh destinations. The direct boundary run verifies the selection
logic independently of the two stored extractions.

```sh
for method in original broad boundary
do
  "$py" -B -m backend.servicing.extract "$raw" "$work/$method" --method "$method" || exit 1
done
"$py" -B -m backend.servicing.replay --tables "$work/original" --seal --new "$work/results"
"$py" -B -m backend.servicing.window --original "$work/original" --broad "$work/broad" \
  --direct "$work/boundary" --seal --new "$work/windows.json"
packet=research/successor/servicing
for file in images.json repeats.json results.json
do
  cmp "$work/results/$file" "$packet/$file" || exit 1
done
cmp "$work/windows.json" "$packet/windows.json"
"$py" -B -m backend.servicing.audit "$raw" "$crds"
```

[Audit](audit.py) compares the fixed-plane projection with a separate
WCS transform, differentiates the motion model numerically, reads
coefficients from the original CRDS rows and refits after eliminating the
intercept. It checks the retained primary series. These tests share
observations and models. They cannot verify a physical error bound.
