# Reproduce the absolute decision test

[Findings](../../research/successor/decision-radius/README.md) ·
[Protocol](../../research/successor/decision-radius/PROTOCOL.md) ·
[Derivation](../../research/successor/decision-radius/METHOD.md)

From the repository root use CPython 3.12.13 and the
[existing numerical pins](../exposures/requirements.txt). With that
environment already available the calculations below run offline. To
make a fresh one with uv, run the following first.

```sh
work=$(mktemp -d)
uv venv --python 3.12.13 "$work/env"
py="$work/env/bin/python"
uv pip install --python "$py" --only-binary :all: -r backend/exposures/requirements.txt
```

## From the retained measurements

```sh
set -eo pipefail
export OPENBLAS_NUM_THREADS=1 MKL_NUM_THREADS=1 OMP_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
study=research/successor/decision-radius
"$py" -B -m backend.decision_radius.fixed
"$py" -B -m backend.decision_radius.replay
"$py" -B -m backend.decision_radius.evidence | cmp - "$study/evidence.json"
"$py" -B -m unittest discover -s backend/decision_radius/checks
for view in decisions locations
do
  "$py" -BS "$study/figure.py" "$view" | cmp - "$study/$view.svg"
done
```

The [catalogue reader](catalogue.py) checks the previous protocol,
measurements and all six uncompressed Gaia DR3 CSV hashes against the
[original queries](../../research/successor/servicing/SOURCES.md).
The [fixed calculation](fixed.py) rebuilds the two-sided score bounds.
The [trial plan](../../research/successor/decision-radius/plan.json)
identifies the two near-threshold directions, single-star examples,
zero controls, pixel rounding probes and the common frame test.
The offline [replay](replay.py) reconstructs the epoch perturbations,
checks that the retained stars have the corresponding coordinates,
refits and independently verifies the verdicts. It cannot recover
unmatched candidates from accepted tables alone.

The original catalogue hash in a trial receipt identifies its parent.
The scenario and SHA-256 of the full epoch changes identify the trial.
Hash N by 5 little-endian binary64 numbers in C order, increasing valid
source ID. The column order is east, north, parallax, east motion and
north motion. Magnitudes and quality flags do not change. Avoid casting
source IDs to floating point. Trial receipts are synthetic perturbations
of archive inputs. They are not additional observations.

## From the pixels

For an independent rematch, populate a separate writable directory
`raw` with the [original public image products and PSF](../servicing/README.md#remeasure-from-the-archive).
Only the first two exposures per field are timely. The command needs
those 12 compressed images in `raw/public` and `raw/psf-primary.fits`.
The Gaia snapshots are already included. A temporary FITS file is
expanded in `raw` and removed after each frame. Use a new output path.

```sh
"$py" -B -m backend.decision_radius.replay --raw "$raw" --out "$work/rebuilt"
diff -qr "$study/trials" "$work/rebuilt"
"$py" -B -m backend.decision_radius.sites "$raw" | cmp - "$study/sites.json"
```

This second path runs the unchanged pixel extractor on all timely
images of each affected field. It checks compressed and expanded hashes,
the original headers and zero-change controls. All 16 trials have two
images each. The [separate scorer](check.py) recomputes roles, edge
and quadrant coverage, the displaced control, centered regression and
acceptance before comparison with the original pipeline.

The byte comparisons target the recorded platform. BLAS, library or
compiler differences can alter floating point values, optimizer choices
and compressed bytes. Use `fixed --new` to emit a fresh calculation to
standard output for inspection. Compare each discrepancy and all exact
inequalities before interpreting a result. Never overwrite the original
record to accommodate a different numerical environment.
