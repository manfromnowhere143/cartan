# What can we check before the next observation?

16 December 2026 · [ADR-019](../../decisions/ADR-019.md) · Frozen before
examining science pixels. All thresholds below are research choices.

## Population and identity

Use every row of [the program inventory](frames.csv), in time order.
Compare its names, filters and durations against the [observing log](https://arxiv.org/pdf/1106.4307#page=4).
The two sequences of Palomar 15 belong to one target. Report 35
exposures, 70 chip cases, six fields. Preserve every missing product,
failed registration, partial match and insufficient comparison. Order by
start time, then identifier. Never combine two different exposures to
complete a pair of chips. This is a retrospective test of measured inputs
under two alternative calibrations. The six fields were selected after
a metadata search for a dense stellar program outside 47 Tuc.

Verify program, exposure start (within one second), duration, filter,
corrected full-frame product, chip identities, dimensions and flux units.
Keep start and end from the primary header in UTC MJD. Retain the pipeline,
pointing, quality, reference file and WCS names. Pin both compressed and
unpacked inputs. Suffixes denoting additional catalogue fits are excluded
from the primary association. The delivered sky solution remains a
comparison with possible Gaia reuse.

## Measurement

1. Query Gaia DR3 at each target's first pointing, radius 0.064 degrees.
   Use the [previous catalogue cuts and roles](../exposure-replay/PROTOCOL.md).
   In particular, assign a whole integer source ID to checking if
   SHA-256 of ASCII `cartan-017:<id>`, as a big-endian integer, is zero
   modulo three. Keep the role in every image. Do not fit to any check
   star. Require finite astrometry, formal errors and correlations.
2. Use the same midpoint propagation and unaligned header projection as
   ADR-017. Keep its isolation, chip margins and inverse checks. Use the
   original ±8 pixel coarse search first. Earlier guide positions may
   have larger offsets. If it fails, search reference positions alone
   within ±40 pixels. Accumulate **all** isolated pixel maxima above
   20 times their error over local background with zero central flags.
   Count distinct supporting references within two pixels in each axis
   of the best 3 × 3 histogram mode. Take the nearest peak per supporter
   and require at least 20 supporters and a mode count at least twice
   the strongest mode outside a five-pixel square radius. Keep the
   original failure. No subsequent reseeding or hand alignment.
3. Reuse the [same core measurement](../../../backend/exposures/photometry.py),
   library, masks, 3-pixel search and +25 pixel displaced control as ADR-017.
   No cut on the final discrepancy. Keep centroid, propagated position,
   unaligned and delivered sky positions at that centroid, catalogue
   uncertainty and identifiers. Reject repeated identities or reuse of the
   same peak within a chip. Retain reasons and counts. Estimate coarse
   association from references only. It can depend on the same archive
   geometry used by one comparator.
4. Work in an east/north gnomonic plane at each field's fixed first
   pointing, in milliarcseconds (mas). Use no handedness or pixel-scale
   assumption to convert a model residual to sky. Transform the unit
   direction by its dot products against local east and north divided by
   its dot product with the field centre. Multiply by mas per radian.
   Round released numeric coordinates to 10⁻⁷ in their stated units.

## Same stars, different maps

At each measured zero-based centroid take the two fifth-degree static
F606W maps from [ADR-016](../calibration-transfer/SOURCES.md). Subtract
(2047, 1023) and use the published forward coefficients in nominal
rectified pixels. These two options change only the polynomial. Both omit
the separate residual, detector-grid and time corrections. The comparison
does not reconstruct either historical pipeline. Refit a separate affine
map to the current sky on each chip for each option. Keep the cross term
and both squared terms as a second fit for each. Also compare the full
unaligned WCS at the centroid, its affine, robust affine and quadratic
refits, the delivered solution alone and an affine fit on raw centroids.
A model with additional information cannot prove the value of that
information without a matched comparison.

Use all accepted reference stars outside the outer 1/32 of either
normalized coordinate. Score all accepted check stars, retaining the
outer strip separately. Centre and scale design axes before fitting.
Use ordinary least squares, the [previous robust iteration](../../../backend/exposures/fit.py)
with a 0.5 mas floor, relative singular cutoff 10⁻¹² and condition at most
10⁶. Require ≥12 fitting stars, ≥8 checks and identified fits for the
numerical comparison. Call that comparison *covered* only with check
stars in all four chip quadrants and at least two outer checks. Quadrants
split the span of pixel centres at its midpoint, with ties on the high
side. Keep every smaller sample in the accounting. A covered image
requires both chips covered together and fewer than one tenth the pooled
acceptance fraction at displaced locations versus nominal locations in
that image. Keep the numerator and denominator for both searches.

For each check star take the larger absolute east or north discrepancy.
Report the maximum, median, 90th percentile (linear interpolation) and
outer maximum. Primary effect is post minus pre in **maximum error after
affine registration**. Within each field take the median of paired
differences over covered chips and give the six field medians equal
weight. Report partial cases separately. A difference within 10⁻⁶ mas
is a tie. Withhold an across-field preference unless all six have at
least one covered image, all six medians agree strictly, their per-field
outer and 90th percentile medians never worsen, and that ordering survives
the catalogue test below on every covered chip. A failed gate cannot be
rescued by a different metric or a subset of fields.

## Two tests of dependence

**Catalogue perturbation.** Propagate the full within-source five-parameter
Gaia covariance to the fixed plane. Use the Jacobian of the adopted
linear space-motion and annual-parallax model. Omit radial velocity and
the derivative of the local basis with respect to the initial direction.
Check the approximation numerically. Use the two marginal formal standard
errors as independent coordinate *ranges* for a sensitivity test. The
box has no assigned coverage probability. Each catalogue perturbation
must affect both methods identically, including all refitted reference
coordinates and all check positions. Hold matching and centroids fixed.

For the nominal winner A and loser B form their signed error rows, positive
and negative for both coordinates on every check star. With q a vector
of coordinate perturbations scaled to [−1,1], each row is affine because
the reference design is fixed. The worst reversal margin is

```math
\max_i\ \max_{\|q\|_\infty\le 1}\ \min_j
\left[a_i-b_j+(A_i-B_j)q\right].
```

For each i, maximize a common lower limit on the row differences by linear
programming. An explicit q in the box supplies a lower witness. Any convex
combination of opposing rows supplies an upper bound, the weighted
intercept plus the sum of absolute weighted coefficients. Prune using
valid upper bounds. Retain a reversing perturbation if found and audit
by refitting. Accept stability only if every upper bound is below
−10⁻⁶ mas. Count a reversal only above +10⁻⁶ mas. Otherwise report
unresolved or nominal tie. This is a numerical enclosure, without
directed rounding or claims about real reference accuracy.

**Repeatability.** For each adjacent pair within one five-exposure
sequence, separately on each chip, intersect accepted IDs. Use only
references interior in both frames. Fit a direct affine transformation
from each later static map to the corresponding earlier one. Predict
earlier positions of the common check stars, in nominal rectified pixels,
without using their catalogue coordinates as targets. Apply the same
12/8 minimum. Retain all 56 possible comparisons. A distortion common
to both frames can cancel. Repeatability alone cannot certify accuracy.

## Timing and checks

For each target set time zero at the opening of its first selected image.
For each prespecified mapping give the first exposure end at which a
covered image meets 5, 10, 25, 50 or 100 mas on **both** chip maxima.
Report all changes of best achievable tolerance over time. Compare the
first frame with waiting for a later acquisition. At 900 and 3,600 s,
report how much time remains after the first qualifying exposure, if any.
Keep late, no coverage, above tolerance and missing evidence distinct.
Exposure end is an optimistic lower bound. Processing, validation and
recovery times are unknown. These are hypothetical clocks within a visit,
unrelated to real commissioning, a Hubble requirement or a CARTAN ground
error limit. No delivery or retirement decision is authorized.

Check the observing log and source counts, round trips and alternate
projection, independent centroid refits, direct coefficient evaluation,
covariance propagation, fit agreement with QR, false associations, sparse
geometry, repeated identifiers, adverse LP examples, explicit perturbation
replays, ordering, chip simultaneity and missing data. Re-extract from
the pinned images into a new directory and compare. Keep the earlier
studies reproducible. Observe the [resource limits](../../decisions/ADR-019.md).
