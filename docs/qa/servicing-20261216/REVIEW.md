# Replaying the images after repair

16 December 2026 · [Verified science revision](https://github.com/manfromnowhere143/cartan/commit/32670dec83ab30ae986b6bb738c11299fe8a2670) · [Study](../../../research/successor/servicing/README.md) · [Reproduction](../../../backend/servicing/README.md)

Only three of 35 exposures had enough checks on both detectors. One
field met the trial accuracy limit by exposure end, one missed it and
four lacked the coverage needed to decide. The remaining time after a
qualifying exposure must still pay for readout, validation and recovery.
The archive cannot establish when a replacement was ready for use.

## What preceded inspection

* [ADR-019](../../../research/decisions/ADR-019.md) and the six-field
  inventory at `bed7948` preceded image inspection. The
  [protocol](../../../research/successor/servicing/PROTOCOL.md) at
  `a265923` fixed the comparisons, catalogue perturbations and clocks.
  The estimator and numerical median check at `371fa45` preceded scoring.
* The first four NGC 6426 images suggested a [search failure](../../../research/successor/servicing/DESIGN-FIELD.md).
  [ADR-020](../../../research/decisions/ADR-020.md) at `445294c` and
  the comparison at `d721511` reserved the other five fields before
  inspecting their pixels. All five NGC 6426 exposures stayed in the
  first comparison and out of the second test. The extra trigger never
  fired on the 30 test images. Both methods covered the same two.
* The independent calculations at `71aa1a1` accompanied a correction
  to an earlier label for the first NGC 6426 image. The post-repair
  shape led on chip 1. The pre-repair shape led on chip 2, where a
  common catalogue perturbation reversed the order. The signed results
  were unchanged. The full record at `653615a` preceded the guide and
  mission diagram at `32670de`.

## Input recovery

The [archive and sky queries](../../../research/successor/servicing/SOURCES.md)
returned all 35 products and 4,023 Gaia rows across six fields. Two
catalogue requests returned HTTP 503 before succeeding on retry.

The transfer of `jb1605jeq` timed out after 116,388,591 of 118,744,238
bytes. Two retries failed at DNS resolution during the interruption.
On the operator's instruction to resume, one range request beyond the
three scheduled attempts returned HTTP 206 and the remaining 2,355,647
bytes. The gzip integrity check passed. The decompressed file was
168,448,320 bytes. The [receipt](../../../research/successor/servicing/measurements/jb1605jeq.json)
records the digests of both representations. These locally computed
hashes support repeat checks. A separate provider digest was unavailable.

## Numerical checks

* [Serial replay](replay.json) covered 4,073,001,587 compressed bytes
  and 5,895,691,200 expanded bytes. Remeasurement reproduced 70 tables
  and 70 receipts byte for byte across the original and broad searches.
  Direct extraction with the boundary rule agreed with selecting the
  corresponding measurements on all 70 chips.
* The original measurements include 2,136 appearances of 992 distinct
  sources. There were 722 withheld appearances of 340 sources. Independent
  refits of 269 centroids agreed within 8.903 × 10⁻⁸ pixel. The largest
  projection disagreement was below 3.933 × 10⁻⁷ milliarcsecond (mas).
* A [separate calculation](../../../backend/servicing/audit.py) read
  original calibration rows and eliminated the intercept before fitting.
  The [differences](independent.json) for 76 fits on 38 comparable chips
  were below 5.83 × 10⁻¹¹ mas. All 33 reversal cases were refitted and
  agreed within 8.74 × 10⁻¹¹ mas. The largest derivative difference was
  below 7.197 × 10⁻⁶ mas per input unit. Propagated standard deviations
  agreed within 4.60 × 10⁻⁷ mas. These are numerical comparisons using
  shared inputs. They provide no independent bound on physical error.
* The isolated candidate passed 169 distinct tests. The new study
  contributed 45. The earlier image and reference loss tests contributed
  22 and three. Backend discovery ran 65 and the certificate, interface
  and observation suites ran 12, 11 and 11. Ruff lint and format checks
  passed on 49 files. The prior ADR-016 through ADR-018 results and
  both study figures reproduced exactly.
* A single numerical worker processed up to five images per batch.
  The largest recorded resident set was 348,733,440 bytes. Measurements
  exclude transfer and rendering. The earlier certificate runner reported
  that macOS did not enforce the requested 256 MiB address-space limit.
  Observed usage gives no hard memory or flight-time guarantee.

## Publication checks

The eight commits passed identity, full message, diff and redacted
Gitleaks checks in the isolated worktree. An initial provider query
returned HTTP 403. After verifying the existing CLI identity, a fresh
read confirmed automatic Git deployment was disabled before publication.
The production release stayed unchanged. Setup, shared contracts,
frontend and foundations had no changes in the candidate.

[GitHub readback](readback.json) matched all 1,661 paths, modes and
object identifiers and all 18 selected raw downloads at the science
revision. Mermaid CLI 11.4.2 rendered the changed [source](progression.mmd)
to [SVG](progression.svg) and [PNG](progression.png). The other eleven
README diagrams stayed unchanged. The [browser check](render.json)
found twelve diagrams with titles and descriptions, a visible equation
with matching MathML, and both figures at their expected sizes. Reviewed
the public [mission diagram](github-progression.png), [coverage table](github-ledger.png)
and [check positions](github-positions.png) at that revision.
