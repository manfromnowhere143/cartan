# Independent research decision: executable renewal

10 December 2026. Branch `research/foundations`. Status: selected for this
bounded analytical investigation; proposed for reviewed integration. This is not
a shared architecture ADR or acceptance of a physical design.

## Question and prior state

Can the fraction of renewable dependencies classify indefinite renewal? If not,
what missing physical constraint gives a decisive counterexample and a useful
architecture requirement? ADR-009 sets the broad capability-evolution mission;
ADR-013 already distinguishes dependency closure, balances and causal execution.
Its two-provider lifetime condition is retained within its ideal assumptions.
This investigation tests a different obstruction: competition among renewal
operations for an exclusive physical resource and hard service deadlines.

## Alternatives and selection

- A random-network phase transition requires a specified ensemble, asymptotic
  size and probability model. It cannot classify arbitrary engineered networks.
- A stoichiometric or Petri-net balance captures consumption and replenishment;
  a balanced cycle need not be enabled or timely.
- A general hybrid viability model can express the physical question but is too
  broad to solve or validate before choosing physical primitives.
- A unit-duration recurring-maintenance model isolates temporal incompatibility
  with an elementary proof. Select this as a necessary subproblem and use
  established pinwheel scheduling, without claiming a new scheduling theorem.

The analytical witness is `(2,3,M)`: one exclusive resource; task A in every two
slots, B in every three, and a third recurring task C within M slots. An interior
C forces A on both sides, producing `A C A`, which violates B's three-slot
obligation. The same argument excludes even one interior idle or upgrade slot.
For M=12 the density is 11/12, equal to the feasible instance `(2,4,6)` with
repeating `A B A C`. This refutes average load and renewable fraction as complete
classifiers. It does not refute restricted sufficient density bounds.

## Boundaries and interfaces

Durations and deadlines are dimensionless mathematical witnesses, not measured
spacecraft parameters. An action represents a complete, independently executable
operation whose necessary access, support, isolation, energy, matter, observation
and recommissioning guards are stipulated valid. Each action occupies an entire
slot. Concurrent, preempted or shortened actions are excluded in this witness.
All required physical service must remain acceptable throughout each action.

The finite model state records time since each task's last completion. Missing a
deadline is failure of the declared service obligation, not an assertion that a
component physically dies at an invented time. The model assumes known state,
deterministic complete restoration, adequate external flows, no faults and no
hidden wear. Those assumptions strengthen the impossibility result; they prevent
a feasible schedule from serving as a hardware qualification result.

Inputs to the checker: integer periods, optional finite initial age states, and
action sets. Outputs: finite safe-state graph, greatest set with a safe successor,
cycle witnesses when present, and independent circular-window validation of
explicit schedules. No canonical contracts or UI consume these provisional files.

## Verification and falsification

Write the analytical argument before the checker. Verify only the decisive
witnesses and assumption-relaxation controls. Use exact integer/rational
arithmetic and two formulations: backwards elimination of dead states and a
separate directed-cycle search; check reported words directly against every
circular deadline window. No random hazards, fitted probabilities or parameter
sweep presented as physics. Do not reproduce the large computation underlying
the published 5/6 theorem; the small obstruction does not depend on it.

An admissible infinite single-resource schedule for `(2,3,M)` would falsify the
theorem. A valid interior non-A/non-B slot satisfying both adjacent two-slot
windows and the spanning three-slot window would invalidate its local proof.
Successful overlapping, shorter, preempted or externally supported operations
would invalidate application of its assumptions to that hardware, not the
mathematical implication. Feasible controls must include `(2,4,6)`, the pair
`(2,3)` and a second independent service resource.

## Resources and ownership

One local process, Python standard library, at most 30 seconds and 256 MiB
observed peak RSS for this checker; no dependency installation or parallel build.
Source retrieval remains under the initialization checkpoint's bounds. No
hardware operation, paid computation, external message or publication.

Own only this directory and `memory/checkpoints/foundations-*`. Preserve all
earlier negative results. Integration must consider the concurrent architecture
lane's current work without silently importing or overwriting its pending ADRs.
