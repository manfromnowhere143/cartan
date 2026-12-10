# Foundations for cumulative spacecraft evolution

10 December 2026. Research specification supporting [ADR-009](../decisions/ADR-009.md).
These are proposed definitions and elementary deductions, not claims of a new
theory. The [source review](evolution-sources-2026-12-10.md) identifies established
contract, uncertainty and experimental-design methods. No physical observations
are introduced here.

## What evolves

Let a configuration `c` specify hardware, software, connections and operating
modes. Let `h` be installation, exposure, wear, calibration and intervention
history. Physical state `x`, parameters `theta`, external conditions `w`, commands
`u` and observations `y` are separate. A possible dynamics/observation model is

\[
\dot x=f_{c,h}(x,u,w;\theta),\qquad y=g_{c,h}(x,w;\theta)+\eta.
\]

This notation is a modeling obligation, not a selected simulator. Dynamics may
be hybrid, delayed or stochastic. The observation model includes acquisition
time, location, calibration, missingness and discrepancy. Commanded power is not
measured dissipation; a latched flag is not measured load capacity.

Mission requirements `r_j(x,u,w,c,h) <= 0` include useful capability and operating
limits. A physical interface defines admissible interaction variables and modes,
not merely a pinout. Effort/flow descriptions can enforce power balance for
appropriate ports; storage and dissipation do not by themselves enforce peak
temperature, pointing, latency or actuator limits. Model each relevant domain
at the resolution the decision requires.

## Two different feasibility questions

For evidence `E`, let `B(c,h,E)` contain the physical models/states compatible with
the declared information and discrepancy bounds. A configuration is supported
for a specified operating profile only when every member satisfies its applicable
requirements. If all members violate at least one required condition, the
configuration is contradicted within this model. A mixture is unresolved. Empty
or inapplicable sets are invalid, never a vacuous guarantee.

An upgrade also requires a transition policy `pi`. It is admissible only if every
compatible transition trace preserves its transient requirements and terminates
in a permitted operating or recovery set. Its excitation, contact, inrush, control
handover, isolation and interruption behavior belong to this trace. Endpoint
compatibility alone cannot establish transition admissibility. The finite model
below checks only a specified intermediate steady load, not a transient or a
full hybrid transition.

Define the future options of `(c,h,E)` as the configurations reachable through
admissible, evidence-supported transitions with available resources and service
opportunities. A count of part numbers is not a useful option metric. Compare the
capability vectors, interruption, resource consumption and lifecycle cost of those
reachable configurations. A new capability may improve one mission and harm
another; no ungrounded scalar intelligence score is used.

## Evidence must cross a physical change explicitly

For a change `a`, describe an admissible parameter/history transition relation
`T_a`. If it is valid, the post-change information set before new measurement is

\[
B^-_{k+1}=\{z':\exists z\in B_k,\ (z,z')\in T_a\},\qquad
B_{k+1}=B^-_{k+1}\cap O_{k+1},
\]

where `z` includes the relevant state, parameters and history, and `O` is the
new observation-consistency set. An identity relation is appropriate only for
quantities established to remain unchanged. Reusing old data as a direct
constraint on a changed contact or sensor offset is generally wrong. Unknown
transition behavior requires a broader model or unresolved status, not an
invented narrow prior. Common calibration errors stay correlated.

A certificate therefore names its requirement, physical/model revision,
installation epoch, operating domain, assumptions, evidence dependencies and
invalidation conditions. Retain the old observation and its validity history;
do not rewrite it as a current observation. Restoration is another transition.
The same installed identity can have a different `h` and different performance.

Within one justified epoch, new consistent information can shrink a feasible set.
Across changes it can expand, split or require a different model. Algorithms whose
proofs require nested uncertainty sets cannot be carried across that boundary
unchanged. For probabilistic coverage, distinguish prior credibility from measured
coverage and simultaneous from pointwise statements. If conditional failure bounds
`alpha_k` are actually justified at each adaptive step, a union bound gives
`P(any coverage failure by N) <= sum(alpha_k)`, without independence. It does not
establish the `alpha_k`, bound unmodeled faults or permit indefinite reuse of a
fixed per-change confidence statement. A permanent monitoring program would need
its own sequential-validity analysis; none is implemented here.

## Locality must be a physical result

For a linear steady network `G theta = q`, where `theta` is temperature above a
specified sink, the exact perturbation identity in ADR-008 is

\[
\Delta\theta=(G+\Delta G)^{-1}(\Delta q-\Delta G\theta).
\]

Even sparse `G` generally has a dense inverse. Few connector edges do not imply
few affected temperatures. A retained limit at node `j` requires a bound on both
changed dissipation and changed conductance, including shared sink conditions.
In a valid linear regime, if known bounds give
`|Delta theta_j| <= sum_i b_ji |Delta q_i| + d_j`, evidence reuse requires this
quantity to fit the available margin, with simultaneous applicability. The
coefficients and discrepancy `d_j` require characterization; choosing small
numbers in software does not create physical containment.

For a shared thermal return, `T_B = T_s + R_B Q_B + R_s(Q_A+Q_B)`.
If `R_s > 0`, every increase in `Q_A` raises `T_B` at fixed other parameters.
Changing only A's private resistance cannot eliminate that term. Reducing shared
resistance, adding rejection capacity, changing scheduling or separating utilities
are distinct physical alternatives with costs. Similar obligations arise for bus
impedance, total energy, queue congestion, inertial growth and flexible modes.
Local certificates never exempt these global limits.

Assume-guarantee reasoning can encode such bounds. Its premise must be established
for the connected system: two subsystems cannot justify each other's assumptions
through a circular claim without an applicable composition rule. A formally sound
proof over an inaccurate abstraction remains an inaccurate physical assessment.

## Measurements serve decisions and must be admissible

Choose among experiments by how their possible observations affect the actual
requirement decision, including cost, interruption and admissibility for all
currently compatible states. Reducing parameter error is not always necessary;
maximizing immediate information gain is not generally minimum-cost sequential
decision making. When no admissible measurement resolves the ambiguity, retain
unresolved, change the physical design or collect information under a different
accepted service condition. Do not activate the proposed load merely to discover
whether that load was permissible.

The simplest suitable comparator receives the same calibrated observations and
physical model. If ordinary reasoning chooses the same experiment and reaches
the same decision, a complex planner adds no demonstrated value.

An elementary impossibility condition helps direct physical design. Suppose two
compatible worlds have opposite answers to the target requirement but identical
observations under every admissible measurement policy within the available
budget. No policy using only that information can always distinguish their
answers: it receives the same history, so it must return the same answer in both.
Randomization cannot provide an always-correct conclusive answer either. A method
must retain unresolved for that history, change the information available or change
the physical/operating design. This is a standard indistinguishability argument,
not a CARTAN theorem of novelty. It applies only to the declared experiment and
observation class; a newly available sensor can invalidate its premise.

ECA-1 contains a concrete budget-limited witness. At the zero-A-load probe,
`(R_s,T_s)=(1/4,1)` and `(3/4,0)`, both with `R_B=1`, yield the same B observation,
3.5 K above reference. At the 6 W target, B reaches 5 K and 8 K respectively,
on opposite sides of its limit. A 1 W probe separates them in the noiseless model,
but exceeds the one-unit budget. The obstruction is information under constraints,
not inadequate intelligence or an unavailable advanced algorithm.

## ECA-1: executable falsification specification

ECA-1 is an **exploratory exact finite-model calculation**. Its analytical witness
examples were chosen before execution; it is not a blinded or preregistered
physical experiment. Implementation is confined to `research/successor/eca1/`.

Two heat sources A and B connect through private resistances to a shared base,
which connects through `R_s` to a fixed sink. Use exact rational arithmetic:

`Q_B=2 W`, `R_A=1 K/W`, `R_B in {1,2,3} K/W`,
`R_s in {1/4,3/4} K/W`, `T_s in {0,1} K` relative to an arbitrary reference.
The temperatures are offsets, not absolute kelvin near zero. Limits are offsets
`T_A <= 10 K`, `T_B <= 11/2 K`. All numbers are constructed, not Jetson ratings.
Outputs follow the two-node formula above; an independent evaluator solves the
three-node heat-balance equations including the base node.

Evaluate all 72 combinations with `Q_A in {0,1,2,4,6,14} W`. Enumerate all 15
nonempty subsets of the four-world decision catalogue (`R_B=1` with both sink and
shared-resistance values) at targets `Q_A in {2,4,6}`: 45 decisions. Compare exact
classification and model/measurement logic against the separate balance solver.

Use original `Q_A=2`, first change `4`, second change `6`, and restoration `2`.
Test a shared-path change, a restoration with `R_B=3`, and an intermediate
service stage at steady `Q_A=14`. Lower shared resistance is a constructed alternative, not a measured
isolation technology. Useful-output scaling is deliberately absent; thermal
admissibility alone cannot choose a product.
The contact-change witness supposes a restoration path disturbs B's contact.
Whether a specific cassette exchange can cause that change, and its magnitude,
requires physical characterization; this fixture does not establish either.

Measurements return exact `T_B` at probes `Q_A=0,1,2`, at assumed costs 1, 2, 3
units respectively. A probe is available only if all current worlds satisfy both
limits. It may be used once. Enumerate outcome branches, updating the world set
by observation equality; select the policy minimizing worst-case total cost.
Unknown cost and actual sensor error are outside this miniature model.
Compare a competent conventional policy that uses the known separating 1 W probe
and a fixed cheap-first policy; a tie with the competent comparator is expected
and must be retained. A one-unit measurement budget must be allowed to terminate
unresolved. Empty sets, impossible observations and an out-of-catalogue physical
world are explicit controls.

Required checks: independent balance agreement, no supported decision containing
a modeled violating world, ambiguity preserved, no inadmissible probe selected,
restoration not accepted using stale epoch evidence, endpoint/intermediate-stage distinction,
and deterministic replay. Record witnesses, all statuses and costs. No inference
about physical reliability, optimal continuous control, real measurement cost,
novelty, labor savings or economics follows from passing these checks.
