# Research · measured image calibration and unreliable references

15 December 2026, 21:20 UTC · Research owner on `research/architecture`
through isolated `integration/observatory-20261215`.
[Published science revision](https://github.com/manfromnowhere143/cartan/commit/111cf8ab9625c82b99c675f1f05f57efa56a5ea2) ·
[Replay, checks and public readback](../../docs/qa/exposures-20261215/REVIEW.md)

[ADR-017](../../research/decisions/ADR-017.md) carries the
[previous comparison](research-20261215T1855Z-calibration.md) into
[real exposures](../../research/successor/exposure-replay/README.md).
The [image engine](../../backend/exposures/) reproduced all 36 tables and
receipts. The initial 16 entries lacked the required archive product.
The amended selection preceded pixel inspection. After six engineering
images, 21 of 60 later chip cases supported the frozen comparison. Wider
spacing helped in 19 model cases and nine measured cases. Retain all 39
incomplete cases. No layout recommendation.

[ADR-018](../../research/decisions/ADR-018.md) adds an
[exact verifier](../../backend/reference_loss/) and
[loss and fault witnesses](../../research/successor/reference-loss/README.md).
One known loss and one unidentified bad reading defeat a uniform
quadratic guarantee on either regular grid. The additional substitution
test changed one scoreable case. Median measured improvement was zero.
Both studies extend ADR-016. Its conditional results and all physical
obligations remain in force.

124 distinct tests passed. Both score replays, exact bounds, independent
coordinate checks, figures, the README progression and GitHub readback
passed. No site, setup, contract or foundations changes. The existing
setup edit remains unstaged.

**Next decision.** Find an independently calibrated field with a documented
physical change and a required delivery time. Freeze the reference error
and residual curvature checks, usable coverage, ordinary calibration,
reacquisition and incumbent comparisons before scoring. Preserve a path
back to the incumbent through recovery. Repeated observations of one
field with shared calibration cannot qualify an upgrade.
