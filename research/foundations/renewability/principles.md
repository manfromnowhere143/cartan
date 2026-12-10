# Physical transformation with continuing obligations

10 December 2026, under [ADR-013](../../decisions/ADR-013.md). This investigation
does not assume a spacecraft body, modular interface, thermal domain or permanent
core. Spacecraft are an application. Results below are established mathematics,
elementary derivations and restricted constructions, not a newly discovered law.
Read the [source and novelty ledger](sources.md) alongside the claims.

## 1. Define what persists before deciding what stays

Specify an engineered system by its physical organization `G`, continuous state
`x`, resource inventories `r`, installation/degradation history `h`, and functional
obligations `O`. State spaces may have different dimensions for different `G`.
The physical state lies in a disjoint union of configuration-specific spaces;
adding a module is not necessarily a switch between two equal-length vectors.

An obligation specifies useful output, integrity, timing and permitted interruption,
not a preferred component identity. It also specifies which future transformations
must remain possible, by when, and under which demand/environment/supply family.
Without that boundary, “ability to change again” is too weak: a machine able only
to toggle a harmless switch could satisfy it indefinitely.

A transformation needs an actual path: preparation, support, access, manipulation,
connection, commissioning and any required recovery. Include the machinery,
fixtures, power, thermal rejection, controls, memory and observations enabling that
path. Distinguish ingredients from functioning tools: raw copper plus energy is
not an available motor without a manufacturing process that can make one.

External supplies and helpers are legitimate design variables. Specify their
capacity, timing, reach and complete cost. Drawing a bigger system boundary can
move a dependency outside the picture without removing it from the physics.
Self-contained renewal is not inherently better than exchanging service between
platforms. Architecture follows the cheapest feasible paths at the required service.

## 2. Energy consistency is necessary; usable work and entropy also matter

For a suitable finite-dimensional port-Hamiltonian subsystem with fixed stored
energy function `H`, skew-symmetric `J`, positive-semidefinite `R` and output
`y = B^T grad H`,

`xdot = (J-R) grad H + B u`

implies `Hdot = -(grad H)^T R grad H + y^T u <= y^T u`.

The inequality describes the selected energy account. If dissipation heats a
material, total energy including that material has not vanished. Ordinary energy
dissipation structure alone does not establish thermodynamic consistency when
thermal states are explicit. Irreversible/exergetic formulations distinguish
conserved total energy, entropy production and destruction of available work.
Their assumptions and reference environment must be stated; no general modeling
language is needed to write the balances for the current question.

For a closed system of fixed composition and volume exchanging heat with a
reference environment at `T0`, with `(U0,S0)` the equilibrium reference under
the same constraints, an availability function is
`B = U-U0-T0(S-S0)`, with all other relevant energy forms included in `U`.
Open material, pressure-volume and multiple-reservoir processes require the
corresponding terms and boundary accounting; this simplified expression is not
silently extended to them. For a consistently defined whole-system exergy balance,

`B(T)-B(0) = X_in-X_out-W_export-T0 Sigma`, with `Sigma >= 0`.

Here `X_in/out` are cumulative exergy flows at the chosen ports and `W_export` is
useful work exported, not internal actuator work counted again. Internal renewal
work can become stored energy, heat or other losses; do not add it a second time
to the whole-system balance. For an electrical buffer subsystem, separate service,
actuator and loss powers do belong in that buffer's balance.

If no exergy enters, exported work/exergy are nonnegative, `B >= 0`, and each required transformation destroys at least
`b > 0` of exergy, then `N b <= B(0)` is necessary, even before exported service
work is charged. The positive lower bound `b` must be established for the specified
process, deadline and environment. There is no universal positive cost per arbitrary
“change” supplied by this argument; reversible limits and energy recovery matter.
Replenishment may remove this finite-stock bound while leaving access or timing
impossible. Total energy alone cannot order transformation capability.

Thermodynamic reversal, operational rollback and degradation are different paths.
Do not estimate a physical reverse-transition probability using an unrelated failure
rate. The self-replication literature and its critique make this distinction explicit;
neither supplies a calibrated bound for spacecraft renewal.

## 3. Changing equations does not make physical transfer free

A configuration change needs a reset relation `x_plus in R_a(x_minus, incoming)`
or resolved transfer dynamics. Check mass, charge, momentum and energy, including
exported material, heat and service impulses. If `H` depends explicitly on time or
an externally moved parameter, its derivative has an additional work term. The
fixed-mode dissipation inequality cannot erase that term or certify a reset.

Example: connect isolated capacitors `C1,C2 > 0`, initially at voltages `V1,V2`,
through a resistive equalizing path, with no external work or charge loss. Charge
conservation gives

`Vf = (C1 V1 + C2 V2)/(C1+C2)`.

The electrical energy converted into heat is

`DeltaE = (1/2) C1 C2/(C1+C2) (V1-V2)^2`.

Expanding the initial and final quadratic stored energies gives this identity.
Instantly joining two ports at incompatible efforts cannot be treated as a free
graph edit. The ideal zero-resistance limit conceals the current transient; a
converter/reversible transfer is a different physical procedure. These are standard
circuit facts, used to reject an invalid abstraction rather than claim a new bound.
Mechanical capture similarly needs momentum/impulse and deformation accounting.

Passivity is also insufficient for service: a passive store can discharge to a
stable zero-energy state while required output ceases. A stable configuration may
have no accessible renewal path. Dynamics, obligations and executable changes must
therefore be tested jointly.

## 4. A dependency impossibility result, with its existing name

Represent functioning prerequisite capabilities as places in an ordinary Petri
net. A transition requires its input capabilities and produces its output ones;
retained catalysts use input/output self-loops. Do not represent unavailable tools
as available simply because their ingredients are present.

Let `D` be a nonempty set of capability places such that every modeled transition
producing a capability in `D` requires at least one capability already in `D`.
If all of `D` are absent, no such transition is enabled. Induction over firings
shows that `D` stays empty unless an external action violates this premise.
This is the standard **empty-siphon invariant**, not a CARTAN theorem.

For example, if making tool A requires functioning tool B and making B requires
functioning A, losing both prevents internal recovery within that action catalogue.
More stored energy or better planning does not supply the missing prerequisite.
An external tool or another physically realizable manufacturing route can change
the conclusion. One external seed may break this particular obstruction; that
does not establish adequate power, material, access, timing or all other tools.

Scope matters. A nonempty siphon is not a general sufficiency certificate. Petri-net
liveness equivalences hold for specified classes, not every hybrid physical system.
Boolean forward closure is optimistic when resources are consumed or operations
compete. Abstract “available” must have a justified physical meaning throughout
an operation. Unknown manufacturing routes prevent a global impossibility claim;
the result is relative to the declared catalogue.

## 5. Continuing feasibility is a policy property

Let `b` contain the physical states and histories consistent with available evidence.
For `n` outstanding renewal obligations, a recursive specification is

`K_(n+1) = {b: there exists one causal operation policy which, for every compatible
disturbance/observation branch, preserves path obligations, completes the required
operation by its deadline, and ends in K_n}`.

The terminal set `K_0` includes the declared remaining service and reserve obligations.
This is robust viability/reach-avoid reasoning with explicit progress, not a new
reachability theory. Existential policies come before the universal uncertainty
quantifier. Choosing a different action for each hidden truth is clairvoyance.

If the acceptable first actions for indistinguishable states have empty intersection,
no common immediate action can meet the requirement. Measurement, delay or physical
redesign can resolve this only when its own time, resource and support requirements
fit. A controller or sensor being renewed is part of these dependencies.

Safety without progress is insufficient: a do-nothing policy does not satisfy a
renewal deadline. Arbitrarily many finite-horizon solutions do not automatically
prove one non-Zeno infinite-horizon policy for a general continuous system. State
growth, model changes, degradation, supplies and compactness assumptions matter.
The MPC paper reviewed here establishes scoped sufficient conditions; it does not
grant recursive feasibility to an arbitrary changing spacecraft model.

## 6. A permanent component is not forced by dependency logic

Consider a deliberately restricted alternating-renewal model:

- Two functional providers A and B can each supply the entire protected service
  and support the other's renewal. This mutual-support primitive is an assumption
  requiring physical demonstration, including structure, control and interfaces.
- Renewing A takes `d_A > 0`, during which A is unavailable and B alone must serve;
  conversely for B. No storage, idle recovery, external service provider or third
  working provider is allowed. Fresh replacement material/units and energy are
  delivered when required and charged outside this availability subproblem.
- A fresh A has supported available-service lifetime `L_A`; B has `L_B`. Age
  grows while serving during the other's renewal. A completed replacement is a
  genuinely fresh, characterized unit, not a part-number reset of old degradation.
- Transfers meet the service requirement and all other physical limits by the
  assumed primitive. The calculation does not prove those assumptions.

Starting from two fresh units, both can be renewed repeatedly in this model **iff**

`L_A >= d_B` and `L_B >= d_A`.

Necessity: even a fresh sole supporter must last through the other's whole renewal.
Sufficiency: renew A using B, then B using fresh A, and alternate. After each pair,
the available ages return to the same pattern, though the physical unit identities
have changed. Positive durations prevent infinitely many operations in finite time.
Equality has zero lifetime margin and is not an engineering release.

Thus logical functional continuity need not mean permanent physical identity.
Two working positions are sufficient under the strong primitive; spare material
and incoming units are additional inventory, not hidden inside that count. A single
provider cannot remain the sole non-bufferable service source while it is unavailable.
Storage, an external helper or overlapping new installation changes that boundary.

This is a restricted redundancy/scheduling construction, not a claim that two
arbitrary machines can replace every part of themselves. Shared backbones, bearings,
fixtures or controllers that cannot be renewed invalidate the primitive. Finite
supplies bound the number of iterations; indefinite availability in the abstract
model assumes indefinite supplies and does not establish physical immortality.
The [exact check](README.md) compares the condition with finite-state cycle analysis.

## 7. Architectural consequence and the next discriminator

The present defensible conclusion is conditional: repeated transformation requires
an executable supply of future transformations, not merely conserved energy or a
stable endpoint. Functional support can migrate between changing physical providers.
Energy, prerequisite closure, geometry, information and timed service constraints
each exclude trajectories; none of the checks above alone is a universal certificate.

Compare fixed cores, alternating conventional redundancy, temporary support,
external servicing, distributed service handover and construction from supplied
parts. Do not choose a body boundary or favor self-reproduction before this comparison.
Keep the same information, service, supply and lifecycle-cost boundary for every option.

The consequential physical discriminator is a change to **the previously relied-upon
renewal support itself**, followed by another useful change. Inventory every remaining
fixed dependency. Retain the ADR-012 apparatus only if its measurements can resolve
this question; otherwise redesign it. First determine which support function is
actually limiting and whether ordinary handover can renew it. This phase selects
no new hardware and creates no requirement for a general-purpose autonomous factory.

No universal new physical principle or original mathematical result is established.
The candidate contribution is a specific, independently reviewable bound or physical
construction that remains useful after the strongest known alternatives are applied.
