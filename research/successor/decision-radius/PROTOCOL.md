# Distance to changing a field decision

16 December 2026 · [ADR-021](../../decisions/ADR-021.md) · Before radius computation.
This is a new analysis of known outcomes. The same data cannot confirm
the procedure independently.

## Reconciliation

Read the [35 retained images](../servicing/images.json), including both
Palomar 15 sequences on one clock. Six fields, 70 detector cases. There
are 38 comparable detectors (76 pre/post affine fits), 15 covered, 12
of those with a previous ranking reversal. Three images cover both
chips, nine one and 23 neither. There are 23 partial chips, 19 missing
only outer checks, three also missing a quadrant and one missing only
a quadrant. These counts agree.

Both chips are comparable in 17 images. Fourteen **additional** images
could gain coverage if every missing check location were supplied, 12
through outer checks alone. Both counts ignore the control, score and
time. Only six additional images are timely. All six need outer checks.
Five survive the nominal control and measured maximum. IC 4499 already
passes once. The remaining four are in NGC 7006, Pyxis and Ruprecht 106.
These are opportunities to test, without a guarantee of success.

## Four different questions

1. The [static pre/post ranking](../servicing/INFERENCE.md) concerns
   differences in maxima. Preserve it unchanged. There is no automatic
   selection of the nominal winner.
2. Use [the original extraction](../../../backend/servicing/extract.py),
   [plate](../../../backend/servicing/compare.py) and
   [roles](../../../backend/servicing/records.py). For detector coordinates
   x,y divide by 4095,2047. The outer strip is strictly within 1/32 of
   any edge. Use interior fit identities only, all accepted check
   identities and no clipping in the ordinary fit. Require 12 references,
   eight checks, all quadrants (midlines assigned right and up), two
   outer checks and all required designs identified. Keep the existing
   relative singular cutoff 10⁻¹² and condition limit 10⁶. Use the full
   unaligned WCS at each centroid. Fit intercept and two coordinates to
   each tangent-plane component by least squares. Score the largest
   absolute component of predicted minus catalogue position over all
   checks. Pass a covered detector at **≤25 mas**, including equality.
3. Both detectors must pass in the same exposure. For the
   [pooled control](../../../backend/servicing/service.py) require
   10 × displaced accepts × nominal trials < nominal accepts × displaced
   trials. Exclude outside-shift trials. Retain failures at equality.
4. For each field take the OR of those image passes at rounded exposure
   end ≤900 s (six decimals from header MJDs relative to the first
   opening). Primary outcome is any bit change in this six-bit vector.
   Preserve absence of evidence, control failure, above limit and lateness
   separately. An unchanged bit can conceal a changed reason. A new early
   pass followed by a later failure still counts. No later image can
   change a decision already closed at 900 s.

## Perturbation geometry

Condition on the recorded cone membership, magnitudes, metadata, finite
solutions, quality flags, star IDs, their deterministic roles and fixed
image bytes. The uncertainty is in **catalogue observations**, including
possibly negative observed parallaxes. Do not interpret them as true
distances. At J2016.0 use the order α*, δ, parallax, μα*, μδ in mas
and mas/yr. Add the east component divided by nominal cos δ to longitude
in angular units. Reuse the same five changes for every occurrence of an
ID. Different cones must be disjoint. No new stars outside the queries.

Use a deterministic ellipsoid. Independent per-ID blocks are Gaia formal
covariances with all ten correlations. Add the [Vasiliev–Baumgardt](SOURCES.md)
eqs. 1 and 2 field kernels for parallax and each proper-motion component,
zero cross-component systematic covariance. Use angular separation in
degrees, brighter G, convert µas² to mas². Use the local catalogue axes
over each small cone. Treat field blocks separately. For changing any bit
only its marginal cost matters if the other blocks can vary freely.
Check positive definiteness. Fail on unexpected degeneracy. In a singular
model vary only in the factor range with minimum latent norm. No free
motion in null directions.

Cost is the minimum Euclidean norm of latent errors producing the epoch
changes. Use radius 1 and 3 as deterministic reference budgets. Neither
is a simultaneous confidence region. Compare formal only and formal
standard errors multiplied by 1.2 with spatial terms unchanged. Test
shared frame orientation and spin as separate coherent controls, without
assigning them an independent confidence budget. A shift in projected
catalogue origin must cancel in a plate with intercept. Spatially varying
unmodelled bias, binaries, crowding, perspective acceleration, orbital
parallax, uncertainty in the HST reduction and true source associations
remain distinct. Do not infer universal physical bounds.

## Two calculations of one endpoint

**Fixed matches.** Use the original midpoint, TCB year, observer vector,
tangent plane and [five-parameter differential](../../../backend/servicing/sky.py).
Here the triad of the differential motion is held fixed. Propagate the
full joint covariance of the stars in each exposure. Use a lower
Cholesky factor of that sky marginal rounded to 10⁻¹⁰ mas as an explicit
finite model. Keep the released 10⁻⁷ mas decimals exact. Solve at detector
and simultaneous image level. Under fixed selection each field has at
most one timely covered image. Therefore no assumption of independent
times is required. Incomplete and control-failed images cannot pass in
this model. Do not apply this simplification after rematching.

Write signed residuals as b + Gq, including **both signs**, with
G obtained by applying the same reference prediction weights and minus
one at the check to the factor. From a pass, distance to leaving the
intersection is the least (25 − bᵢ)/‖Gᵢ‖ over nonzero rows. Equality
is the infimum for a strict exit. From a failure, solve the joint
minimum-norm problem for entry. Any nonnegative combination λ gives
a lower bound max(0, λᵀ(b − 25))/‖Gᵀλ‖ by Cauchy–Schwarz. Any feasible
point gives an upper bound. Check lower and upper inequalities by
integer arithmetic. Aim for a gap below 10⁻⁴ norm units. Report open
bounds if the solver or a check fails. Keep any reduction in distance
from permitting independent motions of different appearances out of
the primary result.

**Full replay.** Lift candidates to epoch parameters with covariance
times the transpose of the differential. Include all correlated sources
in the field. Search either side of predicted crossings and, if needed,
individual source directions near hard selection boundaries. Permit
exploratory refinement with provenance. No claim of exhaustive search.
Use the unchanged nonlinear catalogue-to-image pipeline including
coordinate propagation with moving triads, selection, isolation, both
association windows, peak and shape cuts, centroid fitting, displaced
matches, coverage, fit identification, score and clock on **every timely
image in the changed field**. Verify baseline agreement with archive
receipts. Verify the final score independently using a centered fit,
separate role, geometry, control and clock checks. Require agreement
within 10⁻⁵ mas. For a score-only reversal require ≥10⁻⁴ mas clearance
on the changed side. Use the original inclusive rule to decide. A
changed match or control must reproduce. A field reversal gives a
numerical upper witness only. Use zero as the full lower bound unless
all intervening branch predicates have been enclosed. Do not import
a fixed-match certificate across an unchecked branch.

## Evidence and alternatives

Count missing outer checks separately on each chip. Freeze fit and
retained checks for this **necessary design screen**. Additional checks
must be independent, withheld, in the outer strip, have a credible
total error budget and preserve the pooled control. Compare against
every timely ordinary reacquisition. Report conditional error allowances
and time remaining, with unknown costs. Separately mask all outer checks
of each covered chip. Compare the interior maximum to the hidden
maximum and count false passes at the same threshold. Keep group and
identity counts. No imputation, relabelling, exchangeability assumption
or removal of the outer rule. A change in archive eligibility cannot
establish a physical service capability.
