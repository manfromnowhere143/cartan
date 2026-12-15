# Replay a calibration comparison

[Study](../../research/successor/exposure-replay/README.md) ·
[Protocol](../../research/successor/exposure-replay/PROTOCOL.md) ·
[Geometry and loss of references](../reference_loss/README.md)

All commands start at the repository root. The retained inputs are derived
positions and per-image accounting. No image download is needed to recompute
the comparison. Use a Python installation with 64-bit integers and load
Gaia IDs as integers, never as binary64. The serialized JSON and CSV use
exact decimal IDs, which can exceed the integer precision of browser JSON
readers. These files are research data. They are outside the UI contract.

## Matched positions

The scorer needs NumPy. The pinned [environment](requirements.txt)
also supports the optional remeasurement and independent checks. The
recorded run used CPython 3.12.13. Use an isolated environment and one
worker. For example, with a fresh temporary directory and uv installed,

```sh
work=$(mktemp -d)
uv venv --python 3.12.13 "$work/env"
py="$work/env/bin/python"
uv pip install --python "$py" --only-binary :all: -r backend/exposures/requirements.txt
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
export VECLIB_MAXIMUM_THREADS=1 NUMEXPR_NUM_THREADS=1
"$py" -B -m backend.exposures.replay
"$py" -B -m unittest backend.exposures.test_sample
"$py" -B -m unittest discover -s backend/exposures/checks
```

[Inventory](sample.py) rebuilds eligibility from the retained product
join, verifies protocol and source-list bytes, and assigns roles by
identity. [Record checks](records.py) reconcile accepted rows, reasons
for rejection, membership and the displaced control. [Fits](fit.py)
use singular value decomposition and the pinned polynomials from the
previous study. [Replay](replay.py) recomputes every comparison with
QR factorization. It verifies exact counts, decisions, selected IDs and
witness identity. Numerical summaries use relative and absolute tolerances
of 10⁻¹⁰. [Aggregation](report.py) keeps the program and pair structure.
A changed implementation should be checked against a fresh extraction as
well as the retained tables.

## Re-extract from the public archives

This stage is optional and reads several gigabytes. Use the [source ledger](../../research/successor/exposure-replay/SOURCES.md)
and its exact ADQL, catalogue and library hashes. Outside the checkout,
prepare an input directory with the following files.

* `gaia.csv` is the unmodified catalogue response.
* `psf-primary.fits` is the STScI post-SM4 F606W library.
* `public/<observation_id>_flc.fits.gz` contains each EHST product as
  delivered. Use the artifact_id column in [frames.csv](../../research/successor/exposure-replay/frames.csv)
  for the ARTIFACTID parameter, without adding .gz to the request.
  Keep the returned gzip stream intact. Each [measurement receipt](../../research/successor/exposure-replay/measurements/)
  gives both gzip and unpacked SHA-256 hashes. A different pipeline version
  or repacked transport is a different input. Record it separately.

Set `raw` to that local directory. Use a new destination for results.
Temporary expansion requires room for one additional FITS file under
`raw`. The image reader, [projection](projection.py), [photometry](photometry.py)
and [cross-check](check_images.py) work with internet access disabled in
Astropy. The code starts no archive client or scheduled job.

```sh
for phase in engineering later
do
  "$py" -B -m backend.exposures.extract "$raw" "$work/tables" "$phase" || exit 1
  "$py" -B -m backend.exposures.check_images "$raw" "$work/tables" "$phase" "$work/$phase-check.json" || exit 1
done
"$py" -B -m backend.exposures.replay --tables "$work/tables" --out "$work/results"
cp research/successor/exposure-replay/measurements/manifest.json "$work/tables/"
"$py" -B -m backend.exposures.replay --tables "$work/tables"
```

The last command compares a replay with the retained results. Receipts and
compressed tables must match the retained manifest when verifying new
extractions with the original manifest. The copy above supplies that manifest. Compression library differences alone may change
the transport hash. Check the uncompressed table hash in each receipt.
If upstream bytes or rounding differ, use the new-output mode and account
for each difference. An absent product remains unavailable. A partial or
inconsistent output raises an error. No missing reading is imputed.
