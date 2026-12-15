# Research · two-dimensional calibration transfer

15 December 2026, 18:55 UTC · `research/architecture` through isolated
`integration/observatory-20261215`. Research published at
[b291e36](https://github.com/manfromnowhere143/cartan/commit/b291e36e067cdc71d6171a544f15e9bed7ed9743).
[ADR-016](../../research/decisions/ADR-016.md) extends the
[previous registration question](research-20261215T1839Z-registration.md).
It preserves the earlier thermal, reference, recovery and mission gates.

[Study and source ledger](../../research/successor/calibration-transfer/README.md) ·
[Engine](../../backend/calibration/) · [Checks and publication](../../docs/qa/calibration-20261215/REVIEW.md)

Three published HST calibration tables supplied the static fields. Simulated
nine-point fits changed order with placement and measurement uncertainty.
A missing row left a quadratic unidentified. The original fit search missed
one numerical target. A separate exchange check recovered it. The study
retains both. Exact replays, an independent raw FITS comparison, 85 Python
tests, the detector maps and README diagram passed their checks.

**Narrow to actual exposure validation.** Before scoring, identify eligible
archived observations and catalogue provenance. Separate observations used
to build a calibration from held-out images. Freeze time ordering, coverage,
matching and quality rules, ordinary pipeline, field and exposure holdouts
and missing-product accounting. If reuse cannot be excluded, classify the
result as a replay with dependence. Count reference availability and loss.
No Hubble error estimate translates directly to a CARTAN ground requirement.

No physical, flight, novelty or lifecycle conclusion. No site, setup or
shared contract changes. The pre-existing setup environment edit remains
unstaged. The first study, later challenge and QA records have separate scopes.
