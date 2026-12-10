# Minimum support for renewing the means of renewal

10 December 2026. [ADR-014](../../decisions/ADR-014.md) accepts an analytical design
constraint and selects the next architectural comparison. It does not accept a
flight architecture, hardware, mathematical novelty or comparative advantage.
This continuation supersedes the earlier pending-decision handoff and the
cassette-only candidate as the leading experiment. ADR-009/013 remain in force.

The central result is specific: preserving power and connectivity can leave a
required service unobservable or insufficiently accurate. More redundant hardware
cannot repair the wrong geometry. Conversely, no added sensing is warranted for
a mode irrelevant to the service and next operation.

- [Service overlap derivation](service-overlap.md): task-dependent identifiability,
  rigid-reference geometry, conditional minimum counts and error limits.
- [Competing physical organizations and experiment](architecture-comparison.md).
- [Conditional reliability and capability boundary](reliability-boundary.md).
- [Exact verification](verification.json) and [standalone checker](verify_overlap.py):
  rational ranks, finite rotations and every declared individual-loss set.
- [New source assessment](continuation-sources.md) and [retrieval receipts](source-retrievals.json).
- [ISS reconstruction and temporal methods](sources.md), [power bounds](bounds.md)
  and [earlier subsystem candidate](candidate.md), retained with their original scope.
- [Continuation brief](../../../docs/ADR-014-HANDOFF.md).

Reproduce the mathematical controls with:

```sh
python3 research/foundations/minimum-support/verify_overlap.py
```

Two executions agreed byte-for-byte. No hardware values, measured noise, failure
probabilities or costs enter the check. Elimination uses exact rational arithmetic.
The nonlinear ambiguity witness supplies a separate geometric check. These results
verify restricted mathematics, not a physical design.

Next establish a jointly realizable support, access, calibration and useful-output
envelope, including renewal of the carriers used by the preceding operation.
Compare complete burden with ordinary service migration and external support.
The [earlier concentrated brief](next-problem.md) preserves the larger reliability
obligations; its full stochastic extension and broad mission trade remain unfinished.
