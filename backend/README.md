# CARTAN offline research

The offline studies cover [abstract exchange](#bounded-abstract-verification),
[report certificates](certificates/README.md),
[interface evidence](interface_evidence/README.md),
[physical observation calculations](../research/block-4/specification.md),
[synthetic retention](retention_case/README.md),
[image registration](../research/successor/image-registration/README.md),
[calibration transfer](../research/successor/calibration-transfer/README.md),
[exposure replay](exposures/README.md),
[reference loss](reference_loss/README.md),
[images after servicing](servicing/README.md) and
[absolute decision stability](decision_radius/README.md).
Read the [current research index](../research/README.md) for results.

## After a repair

[Reproduce ADR-021](decision_radius/README.md) to check the decision
distance with fixed matches and to replay epoch perturbations through
the original extractor. The retained measurement tables support a
separate offline refit.

[Replay both post-repair studies](servicing/README.md). The first follows
the same catalogue errors through two plate fits and checks both chips
on a common clock. The second examines the effect of the search window
using the same images and the same quality cuts.

## Individual images and missing references

[Recompute the image comparison](exposures/README.md) from matched positions,
or verify a new extraction against the public archive. [Check the exact
error bounds](reference_loss/README.md) with the standard library. The
latter calculation includes a conditional estimator and synthetic failures.
The observation study supplies no universal error bound for that estimator.

## Calibration transfer

The [verifier](calibration/verify.py) checks signed point evaluations and
[continuous bounds](calibration/enclosure.py) independently of the numerical
search. The [reference geometry](calibration/geometry.py) determines which
corrections are identifiable. [Run the proof](../research/successor/calibration-transfer/REPLAY.md)
with the standard library. Optional adapters read HST FITS data and propose
candidate fits. The calculation never ingests commands or controls hardware.

## Image registration after a support change

From the repository root, follow the [replay](../research/successor/image-registration/README.md#reproduce-from-the-repository-root).
The [mechanics](registration/beam.py) and [section comparison](registration/envelope.py)
use a pinned [study](registration/study.py). The separate
[reference check](registration/reference.py) works on qualified measurements
and returns the feasible shift interval. Missing evidence can leave the shift
unbounded. Disjoint evidence raises an explicit error. This is offline analysis.

## Bounded abstract verification

This is an offline research model. It controls no hardware and starts no service.
Read [the decision](../research/decisions/ADR-001.md),
[assumptions](../research/specification.md) and [protocol](../research/protocol.md).
No installation is needed. Python 3.11+ runs the model and unit checks using only
its standard library. Contract validation separately uses the already available
`jsonschema==4.26.0`; this repository does not install it automatically.

From the research root, using a **new** output directory each time:

```sh
python3 backend/run_verification.py --output /private/tmp/cartan-verification-new
python3 contracts/cartan/v1/validate.py /private/tmp/cartan-verification-new/bundle.json --manifest
python3 -m unittest discover -s backend -p 'test_*.py' -v
python3 contracts/cartan/v1/validate.py contracts/cartan/v1/fixture.json --self-test --manifest
```

The runner enforces five CPU seconds and requests 256 MiB address space, logging
OS support. It uses one worker, caps cases/commands and refuses to overwrite output.
It emits full truth, observation, command, candidate-set and outcome records,
input/configuration hashes, attempts, a 27-point toy sensitivity grid, resource
usage and a file manifest. Rejected commands consume no modeled time. Instantaneous
actions and ideal sensing are verification conveniences, not measured performance.

`core.json` and its canonical SHA-256 exclude wall-clock/platform metadata, so a
second identical invocation can be compared reproducibly. All model traces remain
in the core. The two input/configuration hash lists must also match before claiming
a same-version replay. A file hash proves byte identity, not scientific correctness.

`cartan_model.py` separates plant, synthetic sensor adapter and belief guard.
`oracle.py` scores truth without invoking the guard. `run_verification.py` contains
the scripted harness; it is not a B0, B1, B2 or C comparative recovery policy.
The frozen case file includes knowingly unsafe negative controls. Their detected
hazards are expected verification outcomes, never baseline performance claims.
The truth scorer shares the abstract state representation, so its independence is
limited to separate scoring logic; there is no independent physical ground truth.

An empty belief is inconsistent. Missing reports give a broad set, not zeros.
Unknown continuous energy uses extrema only for these monotone guards; candidates
are not exhaustive physical trajectories. Only assumed-trustworthy fresh reports
narrow the set. False-positive reports can invalidate that assumption and cause a
hazard. `host_untrusted=True` demonstrates conservative widening; it is not a
validated diagnosis method or evidence of an algorithmic advantage.
