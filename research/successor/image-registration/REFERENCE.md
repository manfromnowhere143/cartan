# When can ordinary image correction erase the difference?

15 December 2026 · Decision addendum to [ADR-015](../../decisions/ADR-015.md)
after the [member calculation](results.json). Exploratory, before implementing
the reference check. [Flight examples and mathematical source](SOURCES.md#a-challenge-to-the-member-comparison).

## Decision and information boundary

Compare ordinary correction on the same exposure before ranking the two
supports. A relative shift common across the field is particularly easy to
remove. A shift that varies across the field can defeat that correction. Keep
one feature out of the fit. Scoring the very point used to set the shift would
hide the error. Reject a reference derived from that point.

Use two distinct matched features at known nonzero signed coordinates on one
line through the check feature. This tests one component of a smooth displacement
field. A single reference cannot identify a free slope. Richer multi-point
fits, full camera models and direct metrology remain competitors. One line
cannot certify a two-dimensional image. This calculation belongs to product
processing by the deadline. It provides no permission for an earlier transfer.

Let f(x) be the displacement in metres before this correction. Put the withheld
feature at zero. Use a symmetric bound |f(0)| ≤ r only if the **whole** shift
at the feature is bounded at this stage. Member motion alone generally omits
other terms. The two readings obey yᵢ = f(xᵢ) + b + nᵢ with |b| ≤ c and
|nᵢ| ≤ εᵢ. The shared bias b does not average away. Assume continuous second
derivative bounded by K in absolute value over all three positions and the
interval between them. Positions are metres, K is in inverse metres. The
bounds define a full admissible set. No probability law or independence of
samples is used. Unknown feature identities, terrain discontinuities, parallax
or invalid timing can invalidate this assumption.

## A sharp test for this model

For distinct positions define λ₁ = x₂/(x₂−x₁) and λ₂ = −x₁/(x₂−x₁).
The line through the two readings predicts z = λ₁y₁ + λ₂y₂. As the weights
sum to one, the common error enters exactly once. The standard linear
interpolation remainder gives

```math
C = c + |\lambda_1|\varepsilon_1 + |\lambda_2|\varepsilon_2
      + K |x_1 x_2| / 2,\qquad
f(0) \in [-r,r]\cap[z-C,z+C].
```

The optical interval is exact under these assumptions. Choose the two errors
and bias at their signed extremes. Through the resulting true anchor values
draw the line and add ±K(x−x₁)(x−x₂)/2. This preserves both readings and
attains either endpoint. Convex combinations attain every interior value.
Intersect with the prior interval. An empty intersection signals inconsistent
inputs. For a nonempty interval the midpoint minimizes worst absolute error
and the remaining radius is half its width.

Across all admissible reports the worst remaining radius is **min(r,C)**.
It cannot be larger than either radius. Zero readings align both intervals and
attain the bound. With only one nonzero position and no slope bound an affine
field can fit any target shift, so retain the prior alone. Without a justified
prior the optical interval can stand alone. Without either path the answer is
unknown. A missing bound, a conflicting observation and a measured zero must
remain distinguishable.

Let w be a separate, unavoidable residual half-width after this correction,
admissible with either sign at every state. Do not debit a term twice. A uniform
30 m guarantee requires and suffices that min(r,C) + w ≤ 30 m **within this
model**. If both designs can use the same references and C + w ≤ 30 m, relative
stiffness cannot decide this requirement. If C + w exceeds 30 m, a guarantee
across all reports needs r + w ≤ 30 m. Particular observations may still narrow
the interval. Moving the instrument outside the field or smearing the exposure
can destroy the references themselves.

For equally accurate references at −s and +s, C = c + ε + Ks²/2. Moving the
first to +2s yields C = c + 3ε + Ks². With K positive and positive remaining
budget, the symmetric layout requires
s ≤ √(2(30 m − w − c − ε)/K) to suffice on its own. Two reference readings
cannot establish their own curvature bound. Measure that bound on independent
scenes spanning the proposed temperatures, configurations and calibration ages.

## Implementation contract

Add a small standard-library interval function and exact tests alongside
the member model. Use rational SI inputs. Only prequalified, same-exposure
measurements may enter. Require an explicit common-bias and curvature bound
for the optical path. Treat missing information as unavailable, reject duplicate
or scoring positions, flag conflicts and preserve single-point intersections.
Reconstruct quadratic fields independently at all signed error corners for
both interpolation and extrapolation. Check the shared bias, the minimax result
and the zero, absent, boundary and contradictory cases. Retain the resource
limits of ADR-015. No change to the pinned computation, UI or shared contract.
No measured input has been supplied.
