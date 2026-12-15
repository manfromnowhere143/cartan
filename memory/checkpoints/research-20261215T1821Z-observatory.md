# Observatory and Research integration

15 December 2026 · research integration · branch `integration/observatory-20261215`

Daniel requested reconciliation of the deployed UI with main and the diagrams.
Public main was `4fc3d17`. The completed UI branch at `926660b` contained the
December 12 source recovery and all five December 15 releases. Integrated all
14 commits and the README update at [adcac77](https://github.com/manfromnowhere143/cartan/commit/adcac77ff5068b0df3f4d943e7d54d70c74e099f)
through a normal fast-forward. This supersedes the UI checkpoints' GitHub status.
The [review](../../docs/qa/observatory-20261215/REVIEW.md) records exact rebuilds,
public HTTPS, tests, the early cache miss, links, native rendering and Git readback.
The [UI release](../../frontend/qa/inspection-20261215/README.md) identifies the
production source and outstanding physical-device checks.

The source of the live site remains `d1b9da2`. No deployment, portfolio change,
setup adjustment or model session. The only earlier research worktree edit was
setup's environment pin and was excluded. The original study records and contracts
are unchanged. Rebuilds ran serially using one locked dependency in the isolated
candidate, a single Chrome instance at a time and the existing HTTP verifier.

Continue from ADR-014 and the [physical support handoff](../../research/foundations/physical-support/ARCHITECTURE-HANDOFF.md).
Daniel requested the mission, engine and scientific architecture next. Compare
usable calibrated imagery through a support change with competent alternatives.
