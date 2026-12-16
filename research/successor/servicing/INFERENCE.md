# Checking an ordering under common catalogue errors

16 December 2026 · Numerical details fixed before computing calibration
scores. The [protocol](PROTOCOL.md) fixes the decisions. The first
exposure has already been extracted to check the image reader.

For an unweighted affine fit let R and H be the design matrices at
reference and withheld detector positions. The fit predicts W times
the catalogue coordinates of the references, with W = H R⁺. The signed
residual before taking maxima is predicted minus withheld position.
A shift in the check star therefore enters with a coefficient of −1.
The same catalogue shift enters both plate solutions. It cancels in
a difference at **one** check star. It need not cancel when the largest
discrepancy moves to a different star, sign or coordinate.

For any given signed row of the better fit, use an epigraph for the
largest opposing signed residual. Subtract that epigraph variable from
the selected row and maximize. The [linear programming interface](https://docs.scipy.org/doc/scipy/reference/optimize.linprog-highs.html)
reports derivatives with respect to right-hand sides. Negate its
inequality marginals, remove negative roundoff and normalize to get a
candidate convex combination for the upper check. Evaluate both witnesses
directly. The solver's success flag alone is insufficient. A single
opposing row also gives a valid upper bound, so a failed optimization
can leave a conservative bound intact. Stop searching on an explicit
reversal. Bounds need only resolve the sign.

## Even numbers of comparisons

A field median can change sign without any individual sign changing.
For example, averaging the middle values −2 and +1 gives a different
decision from averaging −1 and +2. Check both the individual signs and
the field medians. For a simple simultaneous enclosure, let d be the
largest over paired signed rows of their absolute nominal difference
plus the sum of absolute coefficient differences. The two maxima can
differ by at most d in either direction. Tighten the appropriate endpoint
using the reversal upper bound. A nominal tie retains [−d, d]. Take the
median of the lower endpoints and separately of the upper endpoints.
Monotonicity encloses any median even when stars recur across exposures.
Require the whole median interval to favour the same shape in each field.
An inconclusive interval is not evidence that a reversal is attainable.
The outer and 90th percentile gates use their nominal paired medians only.

These boxes use projected marginal standard errors as scales. No statistical
independence between stars, confidence level or guarantee on unmodelled
bias is inferred. Perturbations in different exposures need not represent
one physically consistent catalogue trajectory. A single-exposure witness
can falsify local stability. It cannot by itself reverse a whole mission.
