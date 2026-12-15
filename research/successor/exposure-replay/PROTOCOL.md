# Does moving nine references outward improve prediction?

15 December 2026 · Frozen before inspecting science pixels. This is a
retrospective comparison within one field. [ADR-017](../../decisions/ADR-017.md)
records the failed first selection and its replacement. [Sources](SOURCES.md)
includes the archive queries and the header finding that informs this design.

## Units, information and populations

A cell is one chip of one 40 s individual, calibrated, charge-transfer-corrected
ACS/WFC F606W exposure. Require two 4096 × 2048 chips with corresponding SCI,
ERR and DQ arrays, correct identity, time and instrument. Score each separately.
Work in zero-based native pixel centres. The first six frames (program 16525)
give 12 engineering cells. Use them to check software, not to support the
claim. Retain every later cell, including failures, in the denominator of
60. Log material revisions before processing those 30 frames. Preserve first
results if subsequent corrections are necessary. The files may transfer
while this plan is written. Do not score the later sample before the
implementation and engineering checks are committed.

For each DR3 source assign the score role if the big-endian integer SHA-256
of ASCII `cartan-017:` plus its decimal source_id is divisible by three.
Keep the role across chips, visits and programs. The other sources form
the reference pool. This withholds identities inside CARTAN only. Matching
may use the whole reference pool. A nine-point fit uses nine measured
offsets **after association**, not nine observations end to end.

Use the unaligned distortion-corrected WCS named IDC plus the exact IDCTAB
stem, with no fitted or guide-star suffix. Require TAN-SIP, both detector
and both distortion lookups. Do not fall back to OPUS or the delivered
aligned solution. Keep the latter separate as an information-rich,
potentially Gaia-fitted comparator after association. Retain names, timing,
pipeline and reference identities. A shared field, crowding, archive
calibration and guide stars preclude external independence.

## Measurement

1. Use the [fixed Gaia cone](SOURCES.md). Reject duplicated sources,
   nonfinite astrometry or missing motion. From the reference epoch to
   the exposure midpoint in Julian years (TCB), propagate the unit direction
   along local east and north using pmra and pmdec in mas/yr. Add the
   first-order apparent displacement from signed catalogue parallax and
   the Earth's barycentric position in au (Astropy builtin), then normalize.
   Do not divide pmra by cos δ a second time. This neglects perspective
   acceleration, the HST orbital baseline and catalogue systematic
   corrections. The measured residual includes catalogue and measurement
   error. It cannot be ascribed solely to optics.
2. Screen by linear projection with a 400-pixel guard. Invert the full WCS
   at tolerance 10⁻⁷ px, at most 50 iterations. Reject divergent or
   unconverged positions, require sky round trip within 0.01 mas on chip.
   Retain candidates at least 14 pixels from the boundary and at least
   10 px from another projected source in the usable cone. This rejects
   some crowded regions and cannot remove all blends.
3. Estimate only a coarse association shift from **reference identities**.
   For each, take the brightest pixel in a 17 × 17 square about the rounded
   prediction, requiring clean peak and peak excess above the square median
   of at least 20 ERR. Take the densest 3 × 3 neighbourhood of the integer
   offset histogram (row-major ties), then the component medians of
   peak minus prediction within two pixels per axis of that mode. Require
   20 supporters. Never subtract this shift from the scored response.
4. About the shifted prediction take the brightest pixel in 7 × 7 and
   require distance ≤3 px. Require a strict local maximum, finite SCI and
   positive finite ERR and zero DQ in the 5 × 5 core, peak excess ≥20 ERR
   above the 7 × 7 median and no other local maximum within three pixels
   per axis of the peak above a quarter of that excess. Fit only the image
   core, independently of catalogue coordinates. Evaluate the post-SM4
   empirical PSF with bilinear field weights at the peak, fourfold sampling
   and bicubic interpolation within each model. Split planes 0–44 for WFC2
   and 45–89 for WFC1. Subtract one from grid coordinates, and a further
   2048 from WFC1 grid y. The PSF array centre is (50,50).
5. Minimize the sum of squared residuals for constant sky, positive flux
   and two offsets, with per-pixel variance ERR² plus the square of 1% of
   the observed positive signal above the initial sky. Use bounded nonlinear
   least squares from the peak, maximum 40 function evaluations. Require
   convergence, both offsets strictly within 0.95 px of the peak, and
   sum of absolute residuals ≤12% of the fitted flux in the core.
   Record failed checks and the dimensionless shape residual. Never reject
   by final astrometric discrepancy. Quantize positions and offsets to
   10⁻⁷ detector pixel for the released table before comparing any fits.
6. Repeat association and the same core checks on the score pool displaced
   by +25 detector pixels in x, with the same coarse shift and boundary cut.
   Retain counts. This probes chance alignments and structured background.
   It cannot label individual false matches or provide a universal rate.
   Match windows and image cuts condition every score on detectability.

## Comparisons on precisely the same accepted stars

Let p be the unaligned projected position and m the fitted centroid. Use
(u,v) = (pₓ/4095, pᵧ/2047). The primary response is **m − p**, in detector
pixels. A second, separate control evaluates the post-minus-pre polynomial
from [ADR-016](../../decisions/ADR-016.md) at those same locations, in
nominal rectified pixels. It supplies noiseless simulated readings on real
geometry. Never add these responses. Neither a model change nor a telescope
support exchange is observed in these images.

Use all accepted score identities. Report separately the outer strip with
min(u,v,1−u,1−v) < 1/32. Exclude that strip from every correction fit.
Choose the nearest eligible reference in Euclidean normalized distance
≤0.14 for each Cartesian grid point, breaking ties by smaller ID. The two
grids use {1/8, 1/2, 7/8} and {1/16, 1/2, 15/16} respectively on each axis.
The search disks within one grid are disjoint. Keep vacancies explicit.

For each response compare zero correction, translation, full affine and
total-degree two. Fit the latter three by ordinary least squares to each
layout, separately for each coordinate with common rows. Centre and scale
the inputs to [−1,1]. Require all nine for the named comparison. Record
rank of each incomplete design without substituting stars. With all
eligible reference stars fit affine and quadratic by least squares and
also a robust affine fit. For that last fit use three reweightings from
the affine solution, each with radial residual r and weight
min(1, max(0.01, 1.5 median(r)) / r), taking weight one at zero.
Require full rank with relative singular cutoff 10⁻¹² and condition
number ≤10⁶. Retain the delivered WCS discrepancy on measured stars only.
Report unavailable fits as such. Never score on reference rows.

For each scored star use the larger absolute coordinate error. Report its
maximum, median and linear-interpolated 90th percentile, plus outer-strip
maximum and 90th percentile. The maximum is over finite matched samples.
No continuous bound follows. Also record each layout's maximum sum of
absolute prediction weights on these score positions. On paired exposures
check whether the direction of the quadratic comparison repeats on the
same chip. As a separate operational stress test, carry each fitted
correction from the earlier member to the later member at the latter's
coordinates without refitting or adjusting pointing. Compare to the later
fresh fit. This tests short-term reuse, including pointing changes.

## Decision before scores

The primary contrast is wider minus original **quadratic maximum** on
measured stars. Negative favours wider. Treat absolute differences ≤10⁻⁶ px
as ties. A complete cell requires both full layouts, identified fits,
≥30 score stars and ≥5 outer-strip score stars. Report every cell, counts,
per-program medians of paired differences and their equally weighted
median. Use the same comparison for outer-strip maxima and overall 90th
percentiles. Report counts by chip and repetition. No independent-star
p-values or estimates of spacecraft success.

Require all 60 cells complete, a lower primary median in **every** later
program, lower maxima in both members of more than half the 30 chip pairs,
no worse program median outer-strip maximum or overall 90th percentile,
and fewer than one displaced match per ten true-position matches in
aggregate (compare acceptance fractions). Otherwise withhold a general
placement preference. A secondary control cannot override a failed primary.
If all designs fail, report the first missing requirement. The limits are
study choices, not instrument tolerances. This decision does not select
an overall estimator, fit order, operational threshold or flight design.

## Verification

Check archive selection, timestamp and units, distortion direction, indexing,
known subpixel offsets, poor shapes, masked cores, false matches, duplicate
identities, withheld roles, missing corners, rank loss, common shift and
outliers. Cross-check a sample against independent centroid optimization,
projection against an independent tangent-plane calculation and all scored
fits against a different linear solver. Audit on-disk bytes and published
summaries. Respect the amended [resource limits](../../decisions/ADR-017.md).
Use one worker and an offline scorer. Unrecovered input failures remain
explicit in the report.
