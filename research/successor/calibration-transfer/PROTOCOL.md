# Two-dimensional calibration transfer protocol

15 December 2026 · [ADR-016](../../decisions/ADR-016.md) · exploratory.
Freeze before comparing coefficients. Source identities and row metadata were
inspected. The source report predicts a null control. There is no physical
error threshold, fitted noise distribution or evidence of causal attribution.

## Field and score

Use the [three named files](SOURCES.md), one filter, both chips, both coordinates.
Normalize the continuous rectangle of pixel centres by X = 1 + 4095u and
Y = 1 + 2047v for u,v in [0,1]. For each channel evaluate the forward polynomial

```math
P(u,v) = 20 \sum_{i=1}^{5}\sum_{j=0}^{i} C_{ij}
(X-2048)^j (Y-1024)^{i-j}.
```

Use the exact binary64 values of CX or CY and the common nominal scale 1/20.
Compare f = earlier post-SM4 minus pre-SM4. Independently compare later post
minus earlier post. Preserve both signs. If any full-frame control field
differs, report it and investigate before interpreting the main comparison.
Do not silently substitute another filter, chip, reference file or sign.

For each axis score the maximum absolute difference between f and the fitted
correction over the entire closed rectangle. The system score is the largest
of four component scores, allowing a separate fit per chip and output axis.
This is a component bound in nominal pixels, not radial error, sky position
or a sample percentile. It compares two static calibration models. No fit to
the catalogue and no statements about actual errors in either model follow.

## Information available

1. Retain the old table unchanged. Score f directly.
2. Using only simulated reports of f at a fixed 3 × 3 grid with each coordinate
   in {1/8, 1/2, 7/8}, fit an offset, a full affine correction and a total-degree
   two correction by ordinary unweighted least squares. Noiseless reports isolate
   the effect of model order. Keep the constant and both pure square terms where
   applicable. Repeat after removing (7/8,7/8) and after losing the entire
   v = 7/8 row. Do not choose a convenient subset after seeing errors.
3. Compare to the smallest maximum error achievable by **any** member of each
   of those three polynomial families. This lower limit has full field knowledge
   unavailable to the sparse fits. Replacing the table outright eliminates the
   discrepancy by construction, assuming the new solution is available. Neither
   comparison measures the cost or time of obtaining that information.
4. Independently enumerate all 512 subsets of the nine reference positions.
   Report rank by survivor count and polynomial degree. A free unobservable
   mode precludes a uniform estimate without another assumption. Do not fill
   missing readings or report a minimum-norm fit as identified. These are
   counts of geometries, never failure probabilities.

For each identified named layout also bound the effect of reference errors.
With basis row a, design matrix D and least-squares predictor weights
h = a(DᵀD)⁻¹Dᵀ, a common additive bias contributes exactly once because the
weights sum to one. Independent here means the full componentwise error box
is permitted, with no probability model. Its amplification is

```math
G=\max_{u,v}\sum_i |h_i(u,v)| =
\max_{s_i\in\{-1,1\}}\max_{u,v}\sum_i s_i h_i(u,v).
```

Calculate G exactly by checking each quadratic at corners, stationary points
on each edge and the interior stationary point if unique. A singular stationary
line reaches the boundary. Given common bias bound c and per-feature bound ε,
a sufficient total allowance is the noiseless upper bound plus c + Gε. The
maxima may occur at different locations. Do not infer a necessary threshold
by adding them. Report no performance for unknown c or ε.

## Independent bounds

Any finite set of signed weights w supported in the rectangle and annihilating
every basis monomial for degree d satisfies

```math
\frac{|\sum_i w_i f(p_i)|}{\sum_i|w_i|}
\le \inf_{q\in\mathcal P_d}\|f-q\|_\infty
\le \|f-\widehat q\|_\infty .
```

Subtract any admissible q from f in the numerator and apply the triangle
inequality. Require nonzero variation after merging repeated points. The
numerical linear program may propose a candidate and weights on a finite grid.
Repair any moment discrepancy on a fixed unisolvent set, then check all moments
exactly. Retain the actual candidate and signed support. The proof uses only
the verified numbers. An identically zero field needs no optimization.

For a power coefficient aᵢⱼ on the unit square, the degree (5,5) Bernstein
coefficient at (k,l) sums aᵢⱼ times
binom(k,i) binom(l,j) / [binom(5,i) binom(5,j)] over i ≤ k and j ≤ l.
The basis is nonnegative and sums to one. The largest absolute coefficient
bounds the maximum. Bisect the patch with the largest remaining bound in
both coordinates using de Casteljau subdivision. Actual corner evaluations
give a lower bound for this particular candidate. Retain a point attaining
the lower bound, including its location relative to the fitting data.
Only the signed witnesses bound all candidates.

Stop a continuous range check at gap ≤ 0.0000001 pixel, with a hard cap of
4,096 splits per field. Use at most 16 grid refinements per numerical fit.
Target an absolute gap of 0.00001 pixel between the universal lower bound and
the candidate upper bound. These are computational tolerances only. If the
target is missed, retain the wider bracket and mark the result unresolved.
Use no random draws. Do not treat a finite mesh or a rounded number as proof.

## Checks and decision

Re-evaluate the original FITS rows independently on an off-grid lattice.
Test polynomial conversion, a maximum between grid points, a known best fit,
rank loss, common bias, bad moments, out-of-domain witnesses, input drift
and the zero control. Reject mismatched or incomplete certificates. Replay
with only the standard library. Enforce [resource limits](../../decisions/ADR-016.md).

A lower bound above a proposed tolerance excludes the family for that model.
An upper bound below it exhibits a fit. In between, the result is inconclusive.
Use the sparse bounds only at their specified geometry and information.
A new calibration can become usable only after its inputs are available and
checked. A later successful fit cannot justify an earlier release of support.
