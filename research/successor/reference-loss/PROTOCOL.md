# Nine references after a loss · protocol and proof obligation

15 December 2026 · [Decision](../../decisions/ADR-018.md).
Frozen after the six engineering exposures, before measuring the later
sample. This is an additional conditional test. It cannot rescue a failed
[placement comparison](../exposure-replay/PROTOCOL.md).

## What has to be observable?

Take one coordinate of displacement on the closed unit square. Suppose its
field is exactly affine or of total degree at most two. Use a constant
term in both. Each of nine known positions gives a report with absolute
error at most ε. At most s positions are absent with known identities.
At most t other reports can each be arbitrarily wrong with unknown
identities. Allow every remaining error to take either sign. There is no
probability law. Take the worst over missing sets, reports, true fields
and target positions. An estimator may return a value per target. It need
not return one polynomial or infer which report was wrong.

Let A be the matrix evaluating that polynomial basis at the nine points.
Let m(z) be the basis at a target z. Put k = s + 2t. Our quantity is

```math
G_k=\max_{|S|=9-k}\;\sup_{\|A_S b\|_\infty\le1}
           \;\max_{z\in[0,1]^2}|m(z)b|.
```

Test k = 0, 1, 2, 3 and 4. In particular k = 2 covers either two known
losses or one unknown bad report. The k = 3 case covers one loss plus one
wrong report. The k = 4 case tests two wrong reports. The equivalence
concerns the uniform worst case only. It need not hold for particular data.

**Upper bound.** Two fields compatible with the same reports have at least
9 − s − 2t common good rows. On those rows their difference is at most
2ε. Where the gain is finite, half their difference at any target is
bounded by ε times the gain. For given data use the midpoint between
the smallest and largest feasible values at each target. The feasible
set can be disconnected. The midpoint still achieves the stated maximum
error. An empty feasible set contradicts the assumptions. In two coordinates
the same bound holds in the componentwise maximum norm by taking separate
midpoints over jointly feasible worlds.

**Lower bound.** Use opposite fields ±εb attaining the displayed value.
Erase s rows outside S. Split the remaining 2t exceptional indices into
two groups of t. Publish zero on S, the positive field in one group and
the negative field in the other. Both worlds explain the same record,
with opposite groups unreliable. At the worst target every estimator is
wrong by at least ε times the gain in one world. Use the other coordinate
identically zero if needed. If any retained set has deficient rank, an
invisible nonzero polynomial can be scaled without bound, even at ε = 0.
If all sets have full rank and ε = 0, exact recovery is possible.

A separate, unmeasured common offset of magnitude at most c would add c
to the radius since constants are included. For an approximate polynomial,
one needs a bound at both references and targets. If the discrepancy is
at most δ uniformly, a sufficient bound is Gₖ(ε + δ) + δ, before other
errors. No measured δ, ε, gross-error count, target coverage, deadline or
thermal stability follows from the archive.

## Computation and checks

Use rational coordinates exactly as specified, including the 10⁻⁷ pixel
rounding of the released reference **positions**. Resolution is not
accuracy. Treat the coordinates as fixed. Test rank after every allowed
deletion. If it fails, return the retained rows and a nonzero vanishing
field. Otherwise the slab intersection is compact. A linear objective at
each target has an extremizing vertex, determined by as many independent
active rows as coefficients and corresponding signs. Enumerate every
such row basis and sign pattern up to simultaneous sign reversal. Count
the other rows within ±1. A vertex is eligible at every k for which
at least 9 − k rows obey the bound. This reuses work without omitting
any extremizer.

At each eligible vertex check all four corners, stationary points on
the four edges and any unique interior stationary point. A stationary
line reaches a boundary. Retain an exact maximizing polynomial, target,
usable rows and ratio for each finite case. Independently verify the
nominal maxima with a rational solver and a separate polynomial extremum
routine. Check sign symmetry, row permutations, uniform shifts, a peak
between samples, deliberate corruption, deficient rows and a known
unbounded case. Check witnesses on every realized layout. Withhold any
conclusion whose certificate fails.

## Design and evaluation split

Compare the two [existing grids](../calibration-transfer/CHALLENGE.md)
against one synthetic set. For the latter, search up to 12,288 trials
with Python Random seed 17018. Draw integer coordinates independently
from 4 through 60, divide by 64 and require separation at least 18/64.
Allow 128 proposed points per trial to complete nine. Screen on the worst
quadratic interpolation error gain across **all 84 six-point subsets**
at the nine targets in {0, 1/2, 1}². Discard singular numerical candidates
and keep the smallest screen value, first in case of equality. Freeze the
integer pattern and screen record. Independently certify the whole square.
The search omits possible layouts and may miss maxima. A finite exhibit
is sufficient to refute a claim that nine cannot work.

For each of the three patterns repeat the nearest-eligible-reference
choice from ADR-017 with exact squared distances and identical tie and
border rules. Never borrow a scored star. Verify that the two previously
chosen layouts agree with ADR-017. Record complete layouts, vacancies,
rank failures and all finite gains, separately for engineering and later
cells. Report paired comparisons only for common available cells. A
missing pattern cannot count as a win. Use no measured offsets. An
improvement on the ideal k = 3 quadratic criterion alone does not select
the pattern for real use. Keep the stronger affine assumption visible.

## Prior methods and limits

* Fawzi, Tabuada and Diggavi, [Proposition 2, pp. 9–10](https://arxiv.org/pdf/1205.5073#page=9),
  characterize exact error correction by the support of observation
  differences. We use the static one-observation case for unreliable
  measurements, then include bounded errors and known absences.
* Ettehad and Foucart, [§2, optimal recovery with observation errors](https://arxiv.org/pdf/2004.00192#page=3),
  formulate recovery through centres of feasible quantities. For a single
  target and coordinate the smallest enclosing interval is sufficient.
* Briani et al., [§1, computing Fekete and Lebesgue points](https://www.math.unipd.it/~alvise/PAPERS/ComputingFeketeAndLebesguePoints.pdf#page=2),
  explain why unique polynomial interpolation can still amplify errors
  severely. Our comparison includes every surviving row set.

This is an application of established mathematical ideas to the CARTAN
service question. No general algorithmic novelty, fault rate or observatory
accuracy is asserted.
