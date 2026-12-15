# Reproduce the calibration comparison

Run from the CARTAN root. Use one process at a time. The verifier was tested
on CPython 3.12.13 and 3.14.2. All numerical comparisons that supply the bounds
use integers and rational numbers. The floating-point solvers only propose
witnesses or cross-check results.

## Check the retained proof without installing anything

```sh
study=research/successor/calibration-transfer
python3 -BS -m backend.calibration.study | cmp - "$study/results.json"
python3 -BS -m backend.calibration.challenge | cmp - "$study/challenge.json"
python3 -BS "$study/figure.py" | cmp - "$study/spacing.svg"
python3 -BS -m unittest -v backend.calibration.test_calibration
```

The first two commands reconstruct the fields from [six table rows](coefficients.json),
check each polynomial and its signed witnesses, bound the maxima and reproduce
both reports. The original report deliberately includes one unresolved gap.
The separate challenge checks a fresh witness. A `cmp` exit status of zero
means byte identity. The tests check both reports, the negative control,
known-bad certificates, basis conversion, rank, the missed peak and the
sensitivity reversal. The chart uses sampled cells for presentation only.

## Re-extract and check the original inputs

Optional. Put the [three original FITS files](SOURCES.md) in one directory
under their supplied names. The adapter checks all three entire file digests
before using the selected data from each. The source files stay outside Git.
The following commands use isolated temporary environments and public downloads.
No build from source is required.

```sh
study=research/successor/calibration-transfer
scratch=$(mktemp -d)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 MKL_NUM_THREADS=1
for id in 4bb1536oj 4bb1536cj 4bb1536mj
do
  file="${id}_idc.fits"
  curl --fail --location --silent --show-error --proto '=https' \
    --max-filesize 4000000 --max-time 30 \
    "https://hst-crds.stsci.edu/unchecked_get/references/hst/$file" -o "$scratch/$file"
done
uv venv --python python3.12 "$scratch/read"
uv pip install --python "$scratch/read/bin/python" --only-binary :all: astropy==7.1.1 numpy==2.3.4
"$scratch/read/bin/python" -B -m backend.calibration.extract "$scratch" | cmp - "$study/coefficients.json"
"$scratch/read/bin/python" -B -m backend.calibration.audit "$scratch"
```

The [audit](../../../backend/calibration/audit.py) uses fixed row numbers,
native pixel coordinates and direct powers. It checks an off-grid 32 × 16
lattice against the expanded fields. A separate least-squares solve uses a
different basis and evaluates every identified fit at the lattice and its
reported witness. Rank checks use a singular-value decomposition. This
diagnostic allows 10⁻⁹ pixel numerical difference plus one unit of outward
rounding at a reported witness. It does not prove the continuum bound.

## Recreate the numerical proposals

Optional. With the same temporary directory and thread settings as above,
the recorded search used CPython 3.14.2, NumPy 2.4.2, SciPy 1.17.1 and
HiGHS dual simplex. SciPy warns that it passes the one-thread option through
to HiGHS. Other builds may choose different witnesses. Verify any replacement
in a separate checkout and preserve the original result.

```sh
uv venv --python python3.14 "$scratch/search"
uv pip install --python "$scratch/search/bin/python" --only-binary :all: numpy==2.4.2 scipy==1.17.1
"$scratch/search/bin/python" -B -m backend.calibration.discover > "$scratch/witnesses.json"
"$scratch/search/bin/python" -B -m backend.calibration.discover --exchange > "$scratch/exchange.json"
cmp "$scratch/witnesses.json" "$study/witnesses.json"
cmp "$scratch/exchange.json" "$study/exchange.json"
```

The [original search](../../../backend/calibration/discover.py) starts with
17 × 17 points and adds successively closer neighbours of active dual sites.
It scales the objective in units of 0.0001 pixel. The follow-up starts afresh
on the same grid for the missed case and also adds the worst sampled location
from the continuous check. Both stop after at most 16 solves. Moment repair
subtracts the signed interpolant on a fixed triangular node set. The verifier
checks exact cancellation, domain membership and nonzero total variation
after duplicate locations are combined.
