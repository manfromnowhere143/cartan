# Error bounds when a reference can be wrong

[Study](../../research/successor/reference-loss/README.md) ·
[Mathematical specification and prior work](../../research/successor/reference-loss/PROTOCOL.md)
· [Independent follow-up](../../research/successor/reference-loss/SUBSTITUTION.md)

## Verify with standard Python

Run from the repository root with Python 3.11 or later. The proof uses the
released coordinate tables. It never fits an image or contacts a service.

```sh
packet=research/successor/reference-loss
for phase in nominal engineering later
do
  python3 -BS -m backend.reference_loss.study "$phase" || exit 1
done
python3 -BS -m backend.reference_loss.demonstrate | cmp - "$packet/intervals.json"
python3 -BS "$packet/figure.py" | cmp - "$packet/ambiguity.svg"
python3 -BS -m unittest backend.reference_loss.test_bounds backend.reference_loss.test_interval
```

[Study](study.py) selects positions with rational squared distances and
compares the two shared layouts against the exposure replay. It leaves
measured offsets unused. [Bounds](bounds.py) enumerates the signed active
constraints, solves with fraction-free integer elimination and checks the
full rectangle, including stationary points. [Verification](verify.py)
checks each extremum and an explicit ambiguous record. Nominal calculations
also use an independent solver with rational normal equations.

The certificate arrays use k = 0 through 4 in order. Row numbers start at
zero. Coefficients follow 1, x, y, x², xy and y², truncated after y for an
affine field. Read fractions exactly. A null gain with status **unbounded**
comes with a nonzero invisible polynomial. An unavailable placement has
no gain claim. A finite witness proves a lower bound. Independent repetition
of the enumeration checks the upper bound.

[Interval recovery](interval.py) computes the local range for known error
bounds and a stated fault budget. [Synthetic examples](demonstrate.py)
show how two worlds can give identical observations. The range can include
gaps and the midpoint need not be physically attainable. A correction
must be justified separately for a real camera.

## Reproduce the numerical proposals and measured comparison

Use the [isolated exposure environment](../exposures/README.md) with
its one-worker settings, `py` and `work` shell variables. These searches
use NumPy. The certification and identity checks are separate.

```sh
"$py" -B -m backend.reference_loss.search > "$work/pattern.json"
cmp "$work/pattern.json" "$packet/pattern.json"
for phase in engineering later
do
  "$py" -B -m backend.reference_loss.substitute "$phase" "$work/$phase-choices.json" || exit 1
  cmp "$work/$phase-choices.json" "$packet/$phase-choices.json" || exit 1
  "$py" -B -m backend.reference_loss.evaluate "$phase" || exit 1
done
"$py" -B -m unittest discover -s backend/reference_loss/checks
```

The [candidate search](search.py) and [single exchange](substitute.py)
screen on a finite mesh. Different numerical libraries may order close
candidates differently. A changed ledger is a new proposal. Preserve it
separately. The [evaluation](evaluate.py) verifies the selected positions,
reads the ordinary offsets only after selection, and checks the fit with two
different solvers. Eligibility is shared with the image study. Using many
stars to find nine costs more than obtaining nine raw measurements.
