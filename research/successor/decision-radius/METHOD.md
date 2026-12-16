# A bound for a score, a replay for a decision

[Protocol](PROTOCOL.md) · [Findings](README.md) · [Executable checks](../../../backend/decision_radius/README.md)

## Catalogue to residual

Let K be the five-parameter error matrix in [the protocol](PROTOCOL.md).
Factor it as FFᵀ with columns for formal and spatial modes. For an epoch
correction δ in the range of F, the minimum norm of a vector u satisfying
Fu = δ equals the square root of δᵀK⁺δ. Off-range displacements are
inadmissible. All retained formal blocks and spatial kernels passed
Cholesky checks. The physical interpretation is an alternative measurement
of sky position and motion. Formal errors and the cluster kernels are
scales for a sensitivity study. They do not describe all admissible true
motions or bound systematic error.

Stack the five-parameter Jacobians J at one exposure midpoint. Use
east then north in mas, chip 1 then chip 2 where comparable, increasing
integer source ID within each chip. Compute JKJᵀ on the corresponding
marginal, keeping cross-chip terms. Restriction to a marginal is valid
because the other coordinates are free. The shortest full vector inducing
a given projection attains its marginal cost. Stars absent from the fit
can still move through correlations in a full replay.

For this finite calculation use the lower Cholesky factor L of that
marginal rounded to ten decimal places. The operator-norm change from
rounding a computed m by m factor is at most its Frobenius change,
bounded by m times half the rounding unit in exact decimal rounding.
This bound excludes errors in forming the factor. Certificates below
concern the finite factor and released coordinates, with real arithmetic
on their integer representations. They do not certify floating point
projection, sky curvature, matching, or the physical covariance.

For each chip the original ordinary plate uses reference design X
and withheld design H. Each row contains an intercept and both
unaligned sky coordinates. Column centering and scaling preserve their
span. After eliminating the intercept, the prediction weights are the
mean weights plus the centered two-column regression weights. Write
A for those weights on references and −1 on each corresponding check.
A acts on both components. Write y for catalogue positions.

$$
e(q) = A y + A L q = b + Gq,\qquad S(q)=\max_i |e_i(q)|.
$$

The same check can constrain different methods and times. Repetition
does not create a new independent source. A constant shift or an affine
function of the design coordinates lies in the fitted span and cancels.
A rotation of the input sky before matching can also change the search.

## From a pass to a failure

Each sign of each row defines a half-space. A pass has S ≤ 25. For a
row with nonzero slope, Cauchy–Schwarz gives the smallest norm reaching
its nearer boundary. Motion along its signed normal attains equality.
Take the minimum across both chips for a covered image.

$$
\rho_{\rm exit} = \min_{i:\lVert G_i\rVert_2>0}
\frac{25-|b_i|}{\lVert G_i\rVert_2}.
$$

An exact boundary point passes. An arbitrarily small further move
along the same normal fails. A constant passing row cannot cause exit.
For these data, fixing eligibility leaves at most one timely image per
field. If there were two timely passes, changing one could leave the
other intact. The code stops before applying that reduction to such data.

## From a failure to a pass

Stack G and −G as B and stack b and −b minus 25 as v. Entry requires
Bq + v ≤ 0 componentwise. For every nonnegative vector λ, multiplying
and applying Cauchy–Schwarz gives

$$
\frac{\max(0,\lambda^\mathsf{T}v)}
{\lVert B^\mathsf{T}\lambda\rVert_2}
\ \le\ \rho_{\rm entry}\ \le\ \lVert q_{\rm feasible}\rVert_2 .
$$

Use only nonzero denominators. A zero denominator and positive numerator
would separate the sets. The implementation conservatively leaves an
unresolved upper bound if it has no feasible witness. It searches the
dual quadratic with a 10⁻⁶ mas inward target. It then discards the solver
status and tests the inequalities at the original limit. Combining
opposite multipliers by cancellation preserves a valid signed normal.
Scaling an oversized dual ray still gives a lower bound. It can lose
primal feasibility, which is checked separately.

[Integer verification](../../../backend/decision_radius/distance.py)
uses exact 10⁻⁷ mas inputs, clears denominators in the centered fit
and compares squared norms by integer products. Each recorded
multipliers pair gives a zero-based component index and signed integer
coefficient. Divide coefficients by 10¹² to obtain k and take q = Gᵀk.
For entry, the two nonnegative weights are the negative and positive
parts of k. Intervals round outward to 10⁻⁸. All 38 individual score
problems and 17 two-chip score problems closed within 2.81 × 10⁻⁷ norm
units. Partial images retain only conditional scores. A successful
score cannot supply missing coverage.

## When one independent scalar suffices

Choose the north position of the pivotal star at the exposure midpoint.
Let h be its row of L. The independent evidence restricts |hq|, with
uncertainty in other stars still present. At radius R = 3, consider the
threshold plane gq = s for one signed component. Its closest point
to zero is p = sgᵀ/‖g‖². The remaining displacement lies in the null
space of g. Project h into that space to obtain h⊥. The smallest
absolute measurement change on the plane is

$$
d = \max\left(0,\ |hp|-\lVert h_\perp\rVert_2
               \sqrt{R^2-\lVert p\rVert_2^2}\right).
$$

A segment from zero to a reversing point must meet this plane, or the
farther opposite plane for an exit. Reflection and contraction handle
that opposite sign. In IC 4499 only one component could exit at radius
three. In NGC 6426 every entry must at least correct the selected north
violation. These facts give necessary lower bounds. To test tightness,
[the implementation](../../../backend/decision_radius/evidence.py)
constructs a point slightly beyond the plane, rounds to a 10⁻¹² latent
grid, then checks the ball, every signed row on both chips and the
achieved measurement change with integers. These feasible points are
stored as integer vectors in [evidence.json](evidence.json).

| Field | Smaller absolute change rules out reversal | Reversal possible by |
|---|---:|---:|
| NGC 6426 | 5.8305797 mas | 5.8305799 mas |
| IC 4499 | 4.5302957 mas | 4.5302960 mas |

The information count is minimal for confirmation near the original
value. The result does not assert that a particular reference exists or
that every possible measured value will settle the decision. Keep the
independent observation out of the fit and of source selection.

## Back to the pixels

For a candidate combination k of signed component rows, set
u = JᵀAᵀk in the full source space and use the direction Ku. Its squared
cost is uᵀKu. Normalize to the radius in the plan. This uses the original
unrounded epoch model. Separately verify cost by factoring the formal
and spatial contributions. The isolated-star examples use a feasible
formal-only decomposition, an upper bound on their joint costs.

[Replay](../../../backend/decision_radius/replay.py) recomputes the
moving basis, projection, candidate cuts, association, core selection,
shape tests, displaced controls, fit eligibility and the complete
900-second decision. The catalogue query stays conditioned on the
original sample. The delivered image reduction is held fixed. The
ordinary fit has no residual clipping. The other fits, including robust
weight updates, are recomputed where required for identification. The
independent check derives roles from the IDs and uses a separate
centered QR fit to the extracted tables. It shares data and instrument
assumptions with the primary calculation.

Two exploratory probes moved individual non-check sources across
nearest-integer search boundaries. We used centered pixel differences
in the five parameters to propose small offsets and retained the
actual vectors. [Direct WCS evaluation](sites.json) verifies the two
crossings. Both leave scores unchanged. The six-field rotation control
uses a common axis (1, −2, 3) normalized to unit length, a 0.01 mas
orientation and 0.01 mas/yr spin. These are illustrative scales.
None changed the verdict. The tested displacements do not partition
the continuous catalogue domain into all possible search branches.

The fixed distances for NGC 6426 and IC 4499 are 1.274436 and 1.816655
with formal covariance alone. With spatial components and 20% larger
formal standard errors they become 1.062025 and 1.513863. A small effect
of the selected spatial kernels is consistent with rejection of smooth
common shifts by the plate. It cannot exclude other spatial errors.

At a prospective edge site the fit is unchanged. Apply the prediction
weights to the joint covariance of the references, take three times the
larger component scale and subtract it from 25 mas. This leaves a
sufficient budget for the new discrepancy and all other bounded errors.
The [site screen](../../../backend/decision_radius/sites.py) uses the
original WCS at four specified positions. It makes no inference about
star availability, physical distortion between checks or future
association and control outcomes.
