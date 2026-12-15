# Calibration transfer review

15 December 2026 · Research architecture · [Verified revision](https://github.com/manfromnowhere143/cartan/commit/b291e36e067cdc71d6171a544f15e9bed7ed9743)

The [decision](../../../research/decisions/ADR-016.md) and
[protocol](../../../research/successor/calibration-transfer/PROTOCOL.md)
at `833d8f1` preceded the first computation at `b9570cb`. The
[challenge](../../../research/successor/calibration-transfer/CHALLENGE.md)
at `6fa0d2b` preceded its implementation at `5461d92`. The first comparison
includes a missed numerical target. The second search closed that particular
gap. Both reports and both sets of witnesses are preserved. Neither experiment
was a blind test on observations.

## Verification

[Replay instructions](../../../research/successor/calibration-transfer/REPLAY.md) ·
[Run times, memory and hashes](replay.json) · [Raw table comparison](raw-comparison.json)

* All three original FITS digests matched. The six extracted rows replayed
  exactly. Direct evaluation of raw rows on a separate 32 × 16 lattice gave
  4,096 coordinate comparisons across two table differences. The largest
  disagreement with the expanded polynomial was below 1.6 × 10⁻¹² nominal
  pixel. No science images entered the calculation.
* Independent numerical ranks agreed on 1,536 pattern/family combinations.
  Separately fitted least-squares models agreed at all 52 identified
  component witnesses within the stated numerical and output tolerances.
  The formal bounds rely on the rational verifier, independent of those
  numerical checks.
* Both proposal files were reproduced exactly. SciPy reported that it forwards
  the one-thread option to HiGHS. Standard-library replays on CPython 3.14.2,
  including optimized runs, matched the two reports byte for byte. Both
  reports and 17 focused tests also passed with site packages disabled on
  CPython 3.12.13. The chart regenerated exactly.
* 85 distinct Python tests passed. Root backend discovery ran 51 including
  the 17 new cases. Separate certificate, interface and observation suites
  ran 12, 11 and 11. Ruff lint and formatting passed on the eleven calibration
  modules and the chart generator. The serial numerical checks used 120-second
  timeouts. Individual recorded runs took under two seconds with observed
  peak RSS below 112 MiB. This excludes installation, rendering and networking.

## Integration

The isolated candidate passed both proof replays, 17 focused tests, chart
comparison and 343 local link checks. The five initial commits passed identity,
message, diff and redacted Gitleaks checks. [Remote readback](readback.json)
matched all 1,324 paths, modes and object identifiers and ten anonymous raw
downloads. The previous registration packet and site inputs were unchanged.

Mermaid CLI 11.4.2 rendered the [source](progression.mmd) to
[SVG](progression.svg) and [PNG](progression.png). GitHub [rendered](render.json)
all twelve diagrams with accessible titles and descriptions and five display
equations across the study. Visually inspected the [GitHub mission diagram](github-progression.png)
and [detector maps](github-spacing.png). The first map capture omitted its
lower axis because of the viewport height. The full-height capture includes it.
No website deployment accompanied this work.
