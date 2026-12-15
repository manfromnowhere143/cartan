# Challenge after the first comparison

15 December 2026 · [ADR-016](../../decisions/ADR-016.md) · exploratory extension.
The [first computation](results.json) is frozen at SHA-256
`8d9d16866799ba7b124aa8e946504223838f1801c47ff931c488f5264f2763d0`.
This follow-up uses its results to choose two more questions. Do not pool the
two searches or suppress the failed tolerance. Retain the original [protocol](PROTOCOL.md).

## Missed peak

The first grid search failed its gap target for chip 2, Y, degree 2.
The continuous check found a witness at (93/1024, 327/1024) away from the
active grid sites. The gap of 0.00001752 pixel exceeds 0.00001. The limiting
axis across chips was elsewhere. Repeat **only** this case from a fresh
17 × 17 grid. Add the continuous verifier's actual worst sampled point at each
refinement alongside the existing neighbours. Use the same cap of 16 solves,
moment checks and stopping tolerances. Keep a separate certificate. A narrower
interval does not make the original search a success.

## Does the extra curvature term earn its sensitivity?

The nine noiseless points favored the quadratic. Its error amplification
was also greater. The largest residuals of the two fits occur at corners.
At a fixed point p, the worst component error given unknown perturbations
of magnitude at most ε per reading and shared bias at most c is exactly

```math
|f(p)-q(p)| + \varepsilon\sum_i |h_i(p)| + c .
```

Choose the individual signs and bias to add to the residual. When a single
point attains both the global absolute residual maximum and the global
amplification, the sum of the separate bounds is sharp for every ε ≥ 0.
Verify this coincidence using the actual witness and exact rational upper
bounds. Compare the two resulting lines and retain the exact tie if it
exists. Otherwise give only enclosures. Do not assume the same coincidence
after losing a reference.

As a practical challenge, retain the count of nine and move the outer rows
and columns from 1/8 to **1/16** of a side from the edge, keeping the centre
fixed. Halving the margin reduces extrapolation but may make usable features
harder to obtain. Test the same full, missing upper-right and missing top-row
patterns for both affine and quadratic fits. Recompute identifiability,
noiseless maximum and gain. No further placement tuning. This is a hypothetical
choice of features. Count neither its availability nor its mission cost as known.

Keep an exact conditional comparison separate from any suggestion of an
operational decision. All inputs, software boundaries, error controls and
resource limits in the original decision remain in force.
