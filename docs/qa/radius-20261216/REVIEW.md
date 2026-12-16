# Verification of the timed field decisions

16 December 2026 · [Published scientific revision](https://github.com/manfromnowhere143/cartan/commit/9ec85468a7bc4ed0ff0d190d56e0767abc46e38a) · [Reproduction](../../../backend/decision_radius/README.md)

## Sequence and scope

The research lane, isolated candidate and public main began at
`bba98af`. Reconciliation of the [previous record](../../../research/successor/servicing/README.md)
confirmed 35 images, 38 comparable chip cases and 76 pre/post fits.
All reported counts matched. The 14 potential geometric repairs include
late images and failed controls. Only four could alter an as-yet
uncovered field under the unchanged clock, control and measured scores.

* [ADR-021](../../../research/decisions/ADR-021.md), the [protocol](../../../research/successor/decision-radius/PROTOCOL.md)
  and [method review](../../../research/successor/decision-radius/SOURCES.md)
  were committed at `5f5e8c7` before computing new radii.
  [Source fingerprints](papers.json) cover the locally read PDFs.
  They establish which files were consulted, without independently
  validating a paper or model.
* `98abbe7` records the fixed calculation and the six compressed
  catalogue inputs. Uncompressed queries match the prior pins. Of
  4,023 rows, 4,000 entered the epoch model. The valid identities
  are disjoint between fields.
* `d2b2c63` records the [trial plan](../../../research/successor/decision-radius/plan.json),
  complete replays and the independent-position and site calculations.
  The actual probe directions, distances near the threshold and
  four example sites were selected during analysis. They are
  exploratory. The initial evidence summary stopped on a field-order
  mismatch. Joining by exposure ID fixed the error. A synthetic
  infeasible problem produced oversized dual iterates. The checker
  now rescales a finite dual ray and still demands exact primal
  feasibility. All measured fixed results stayed byte-identical.
* `9ec8546` adds the [interpretation](../../../research/successor/decision-radius/README.md),
  [derivation](../../../research/successor/decision-radius/METHOD.md),
  figures, reproduction guide, README and roadmap.

## Numerical evidence

[Measured resources, repeated file digests and comparisons](verification.json)

* The isolated candidate reproduced all fixed results and the
  centered scalar counterexamples. All 55 score intervals closed
  within 2.81 × 10⁻⁷ norm units. The largest standardized affine
  design condition number was below 1.877. Certificates apply to
  the specified finite model with eligibility fixed.
* Sixteen field scenarios exercised both timely exposures apiece.
  Repeating them from 12 original FITS products reproduced all 32
  extracted tables, 32 receipts and the summary exactly. Rebuilt the
  edge screen separately. The independent scorer agreed on coverage,
  controls, clocks and field decisions. The largest discrepancy across
  46 score comparisons was below 4.37 × 10⁻¹¹ mas. These checks share
  original pixels, software inputs and calibration assumptions.
* No identity set changed in the 16 trials, including two verified
  pixel rounding changes. The [witnesses](../../../research/successor/decision-radius/trials/summary.json)
  establish upper bounds for the full calculation. They cannot exclude
  different histories of candidate exclusion, association, rejection
  or conditioning at lower cost. No full-search lower bound above
  zero was established.
* The 22 new tests include joint entry, infeasible constraints,
  singular modes, exact threshold ties, translation and affine
  cancellation, ill conditioning, repeated identities, covariance
  propagation, deadline and control boundaries, masking and the
  centered independent measurement limit. All 169 prior applicable
  tests passed, for 191 distinct tests. ADR-016 through ADR-020
  regressions and retained figures matched. Ruff 0.15.20 checked
  lint and formatting on 60 files.
* One numerical worker. The repeated raw run took 31.40 s and peaked
  at 554,532,864 resident bytes. Times exclude network and display.
  The older certificate runner again reported that macOS did not
  enforce its requested 256 MiB address-space limit. The observed
  process peak provides no hard resource guarantee or flight timing.

## Publication

Before a normal push, the isolated candidate passed identity, message,
diff and redacted Gitleaks checks. Setup, contracts, foundations, site
inputs and previous research outputs were unchanged. The existing
setup edit stayed outside the candidate. Production was ready with
automatic deployments disabled.

[GitHub readback](readback.json) matched 1,767 paths, object IDs and
modes at the scientific revision and all 26 selected raw downloads.
Mermaid CLI 11.4.2 rendered the changed [source](progression.mmd) to
[SVG](progression.svg) and [PNG](progression.png). The other 11
README diagrams were unchanged. [Browser verification](render.json)
found all 12 accessible diagram titles and descriptions, four visible
equations with matching MathML and the two expected image sizes.
A second view of the same study page first returned HTTP 304.
With the cache disabled both figure views returned HTTP 200.
Reviewed the public [research progression](github-progression.png),
[decision changes](github-decisions.png) and [pivotal stars](github-locations.png).
No website release or independent physical validation was performed.
