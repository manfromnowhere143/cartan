# Can one substitute reference make a difference?

15 December 2026 · Separate engineering follow-up to [ADR-018](../../decisions/ADR-018.md).
The original [loss comparison](PROTOCOL.md) and [exposure test](../exposure-replay/PROTOCOL.md)
retain their own decisions.

## Design before later measurements

The geometry search on the ideal square produced a finite worst-case
quadratic gain of 108.61 at k = 3. In the engineering images, selecting
the nearest stars gave a median of 285.09 on 11 complete cells. The
ordinary wider layout gave 306.19 on 12 cells. On shared cases the new
pattern helped six times and hurt five. We use those results to ask a
different question. With the actual reference positions known, is there
a better way to spend the same nine reports?

Joshi and Boyd, [Sensor Selection via Convex Optimization, §III.E](https://stanford.edu/~boyd/papers/pdf/sensor_selection.pdf#page=4),
describe local improvement by exchanging selected and unselected sensors.
Here the objective concerns a deterministic bound under reference failures.
We do not import their probability model or optimality bound. Competing
choices are to keep all present references, change the polynomial family,
or retain the original wide selection.

1. Start with the ADR-017 wider design in each chip. If it is incomplete,
   retain the failure. Use the same prequalified, non-held, non-edge pool.
   The pool already required matching and image-quality checks. This is
   a constraint on the final correction fit only.
2. Form single substitutions from the remaining pool in ascending ID
   order. Cap at 256 alternatives per slot. Rank on the finite mesh used
   in the nominal search, across every six-row subset, using no displacement
   measurements. Break numerical ties by outgoing slot then incoming ID.
   A singular screen value is infinite. Keep the first six finite candidates.
3. In rank order, compute exact continuous quadratic gains for each candidate.
   Accept the first with strictly smaller G₃ and no larger G₀, G₁ or G₂.
   Treat unbounded as above every finite value. If none qualifies, keep
   the initial set. Stop after at most one substitution. Save the shortlist,
   exact tested gains, selected identities and a new certificate when
   changed. The search may miss qualifying substitutions. No probability
   of hardware success or claim of optimal design follows.
4. Seal the identity ledger before evaluating its ordinary least-squares
   errors. Compare the fresh quadratic with the original wider quadratic
   on the same withheld rows in every complete later ADR-017 cell, including
   unchanged choices. Separately report the changed cases. Show the number
   improved, tied and degraded in measured maximum and measured 90th
   percentile at the original tie tolerance. Retain paired differences and
   per-program medians. Use the second linear solver to check the result.
   Report numerical gains for the conditional model separately. A single
   larger measured maximum refutes a guarantee of better observed maxima.
   The gain test is a feasibility criterion for an assumed class. It
   provides no observational guarantee on fields outside that class.

## Can the guarantee actually be attained?

Implement the midpoint estimator for one scalar target given a known
nonnegative rational error bound, nine exact positions, at most one
marked absence and up to one unmarked unreliable report. For each possible
excluded identity, intersect the remaining slabs. Enumerate the vertices
to find the smallest and largest possible target values. Pool extrema
across feasible exclusions. Return their midpoint and radius. Reject a
claim of complete recovery if any plausible survivor geometry has a free
mode. An insufficient rank check may conservatively abstain even when the
specific data or target could rule out that mode. Return distinct outcomes
for unknown precision, deficient geometry and inconsistent reports.

Use a fixed synthetic unit error and the exact opposite-world witnesses
from the three nominal layouts for all k through three, testing k = 2 with
one unknown unreliable report and k = 3 with one additional absence. Check
that the computed radius equals the lower bound whenever finite. Include
zero error, a constant bias, an inconsistent record and unqualified
precision. Do not submit the archive to an estimator whose hypotheses have
yet to be established.
## Test correction before later images · 20:39 UTC

Two synthetic expected outcomes were wrong. The initial test treated an
unbounded worst case over **all** reports as if every particular record
had unbounded radius. It also expected two equal nonzero corner readings
among zeros to be inconsistent with one bad report. On {0, 1/2, 1}² the
quadratic

```math
h(x,y)=1-3x-3y+2x^2+2xy+2y^2
```

equals one at opposite corners (0,0) and (1,1), vanishes at the six
off-diagonal sites and equals −1/2 at the centre. Only the centre must
be unreliable. With (0,0) missing and all remaining values nine except
a reading of 9 − M at (1,1), both the constant nine and 9 − M h explain
the record with zero ordinary error and one unreliable report. At
(1/4, 1/2) the values differ by 3M/8. No fixed radius works for every M.
Yet for each finite record, every possible seven-row survivor matrix is
full rank and the local radius is finite.

Keep both revealing fixtures. For the unbounded nominal cases check
scaled ambiguity at factors one and 100 against the finite local interval.
Test rank abstention on a line and inconsistency with unequal opposite
corners. The gain theorem, selector, image cuts and decision rules are
unchanged.
