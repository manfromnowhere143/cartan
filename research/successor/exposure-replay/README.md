# Do wider reference stars give a better correction?

15 December 2026 · [Decision](../../decisions/ADR-017.md) · [Protocol](PROTOCOL.md)
· [Sources](SOURCES.md) · [Reproduce](../../../backend/exposures/README.md)
· [Results](later-results.json) · [Every exposure and chip](later-cells.json)

**Keep reference placement open.** Spreading nine references helped in
19 of 21 comparisons of the fitted Hubble models. It helped in only nine
of the same 21 comparisons on measured stellar positions. Another 39
cases could not support the specified test. The model result alone would
have been a poor reason to commit the spacecraft to the wider layout.

The question for CARTAN is whether a camera can deliver a useful image
after its support changes. Here we test one step, estimating a correction
from nine available features and predicting other positions. We used
individual Hubble ACS/WFC images of 47 Tuc in F606W and the Gaia DR3
catalogue. No support change is observed in this sample. These observations
cannot establish a CARTAN image tolerance, commissioning time or flight
capability.

![On the same real star positions, wider spacing helps in 19 simulated comparisons but only nine measured ones. Crosses show all 39 incomplete cases.](positions.svg)

## Where the comparison is possible

The [original 16 observations](exposures.csv) had no individual full-frame
charge-transfer-corrected product. We corrected the selection using the
[archive inventory](products.csv) before reading image pixels. The
[replacement sample](frames.csv) includes all 36 eligible exposures at
the shortest positive duration, 40 s. The first six were reserved for
[engineering checks](ENGINEERING.md). The remaining 30 span four programs,
five visits and two chips each.

| Later cases | Count remaining | What the step requires |
|---|---:|---|
| All selected exposures and chips | 60 | Both detector chips count separately |
| After source association | 54 | At least 20 reference stars agree on a coarse shift |
| After overall scoring coverage | 53 | At least 30 matched stars reserved for scoring |
| After outer coverage | 32 | At least five scored stars in the outer 1/32 of a side |
| After filling both layouts | 21 | Nine eligible positions on each grid and identified fits |

Counts apply the checks in the listed order. Causes overlap. Among the
54 measured cases the original grid could be filled in 51, the wider
one in 36. **The wider layout was harder to obtain.** No July 2026 case
passed every check. The first three exposures of the April 2026 visit
[failed association](FAILURES.md) on both chips. Retrying with a larger
window would be a different test.

The 54 measured cases contain 9,131 accepted star appearances from 2,741
identities. We reserved 3,076 appearances from 935 identities for scoring.
Every occurrence of the same star kept its role. The 21 complete cases
provide 1,267 withheld appearances, including 138 near an edge. They
reuse stars, pointings, archive calibrations and instrument conditions.
They are not 1,267 independent experiments.

## What changed when the readings came from images?

The [earlier study](../calibration-transfer/README.md) gave a 38.4% reduction
for ideal positions, exact reports and an entire continuous rectangular
field. The new model control evaluates that same change of polynomial at
**actual matched positions** and scores a finite withheld sample. The
image comparison instead measures a star's fitted centroid minus its
projected catalogue position, before any additional archive alignment.
The two responses have different units and different sources of error.

Each entry below is the within-program median of the paired change
**wider minus original** in the maximum absolute coordinate error. Negative
means wider did better. The final row gives each program equal weight.

| Program | Complete / planned | Simulated change, nominal rectified px | Measured change, detector px |
|---|---:|---:|---:|
| 16973 | 9 / 12 | −0.00266 | +0.03459 |
| 17336 | 3 / 12 | −0.00073 | −0.00171 |
| 17656 | 6 / 12 | −0.00322 | −0.01100 |
| 17979 | 3 / 24 | −0.00100 | +0.04007 |
| Median of program medians | 21 / 60 | −0.00183 | +0.01644 |

The layouts traded places between model and measurement in 12 of 21
cases. On measured positions, wider helped in three of 12 complete cases
on chip 1 and six of nine on chip 2. Of 30 planned pairs on the same
chip, only eight had both members complete. Two favoured wider twice,
four favoured the original twice and two changed direction. The rule
required more than 15 repeated improvements. The outer-strip maximum
and overall 90th percentile each worsened in two programs.

## What could ordinary calibration do?

The table gives medians across the 21 complete cases, in **detector pixels**.
For each star the error is the larger absolute coordinate discrepancy.
The last column takes the worst star in each case before the median.
Differences between columns or rows of marginal medians are not paired
effects. All nine-star methods share a larger pool for association.

| Correction | Median star | 90th percentile | Worst star |
|---|---:|---:|---:|
| Unaligned distortion solution | 0.8511 | 0.9543 | 1.3250 |
| Delivered archive solution | 0.1480 | 0.2832 | 0.6298 |
| Original nine, shift | 0.1022 | 0.2370 | 0.5758 |
| Original nine, affine | 0.0762 | 0.2222 | 0.5495 |
| Original nine, quadratic | 0.0941 | 0.2472 | 0.5645 |
| Wider nine, shift | 0.0986 | 0.2309 | 0.6040 |
| Wider nine, affine | 0.0982 | 0.2096 | 0.5632 |
| Wider nine, quadratic | 0.0988 | 0.2185 | 0.6163 |
| All eligible references, affine | 0.0707 | 0.1924 | 0.5855 |
| All eligible references, quadratic | 0.0706 | 0.1923 | 0.6170 |
| All eligible references, robust affine | 0.0674 | 0.1863 | 0.5858 |

The robust affine fit had the lowest median and 90th percentile in this
table. The original nine-point affine fit had the lowest median of maxima.
These summaries do not establish an overall winner. Carrying forward the
earlier wider quadratic without refitting improved five later maxima and
worsened four where the earlier fit and complete later evaluation were
available. Changes in pointing enter that comparison.

## How much independence did we achieve?

We used the distortion-corrected header solution **before** the additional
alignment, for both association and prediction. Fifty of the 54 measured
chip headers supplied a separate solution fitted to Gaia EDR3. DR3 shares
that astrometry. The delivered solution is an informative comparator with
a different information budget. Even the unaligned solution shares field
history, instrument calibration and guide-star information. Read the
[provenance and limitations](SOURCES.md) before interpreting the errors.

The strict detector mask excluded 39,983 candidate cores. A purposely
displaced search accepted 26 of 16,758 candidates, compared with 3,076
of 16,887 at predicted positions. The ratio of acceptance fractions was
0.00852. This was the only one of six decision checks that passed.
It does not certify individual associations. Crowding, the search window,
catalogue uncertainty, focus, field position and quality cuts can affect
both which stars survive and their discrepancies.

[Independent image checks](later-check.json) reproduced the projection
arithmetic within 0.000009 mas and refitted 324 stars within 0.00000011
detector pixel. Both methods share the input data and instrument model.
No absolute astrometric accuracy follows from numerical agreement.

## Engineering consequence

Preserve the actual reference identities, their geometry and the evidence
that each reading is usable. A successful fit cannot justify releasing
the incumbent before qualification. The [fault and loss study](../reference-loss/README.md)
shows why one plausible wrong reading can matter more than one known loss.
The next discriminating observation needs an independently calibrated field
with a known change and a measured deadline. Keep ordinary affine correction,
more references, a fresh acquisition and retaining the incumbent as comparators.
