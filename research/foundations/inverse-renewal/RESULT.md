# Which physical changes can remove a renewal obstruction?

10 December 2026 · independent foundations research · conditional analytical result.
No new general theorem, physical validation, minimum-cost spacecraft or advantage
over existing engineering methods is established.

**Result.** When every available renewal operation fails to increase a particular
weighted account of usable support capacity, but every required useful change
consumes that account, no finite reserve or finite external intervention permits
unbounded useful changes. An architectural modification must alter that specific
restoration/consumption relation, or provide a continuing external contribution.
Improving other hardware cannot resolve this obstruction.

The derivation below makes this an inverse-design exclusion test and accounts for
the added support's own renewal. It is an application of established resource
balances, linear duality and positive-matrix theory. The discovery that those
methods already provide the underlying mathematics is a retained negative novelty
result. The unresolved scientific opportunity is a sound physical operation model
that makes the exclusion and a feasible competing design consequential in hardware.
See [the source comparison](SOURCES.md), especially MCROSS and control co-design.

## 1. The inverse problem needs more than a new optimization expression

Fix required useful services/changes, initial information, environmental and supply
contracts, and a catalogue of physically realizable modifications. For a design d,
let K_d be admissible physical states and V_d its robust renewal viability set.
An intervention and subsequent policy must obey

$$
 \exists(d,\pi)\ \forall w:\quad x_{d,\pi,w}(t)\in K_d,
 \quad x_{d,\pi,w}(T)\in\mathcal V_d.
$$

The policy must be causal under the actual observations. V_d includes the continuing
renewal of tools, interfaces, references, controllers and support introduced by d,
plus the declared recurring useful obligations. It is not a set of merely working
endpoint configurations. Startup/installation must itself be reachable and safe;
nonempty V_d alone does not establish that.

Minimize complete burden only after specifying its meaning. Mass, energy, heat
rejection, time, consumables, logistics, uncertainty and cost are not interchangeable
without mission-supported constraints or weights. Retain a Pareto set when those
weights are absent. Finite-mission reliability and indefinite deterministic renewal
are different requirements; an inexpensive finite-life design may be the correct
finite-mission choice. The current evidence selects neither a cost function nor a
physical modification as globally minimum.

Making architecture a decision variable is established control co-design and
supportability optimization, not itself a scientific contribution. The useful
subproblem here is to eliminate modifications that provably cannot work before
paying for a detailed controller, schedule or apparatus.

## 2. A cumulative physical balance that does not assume a schedule

Let q_i >= 0 represent a bounded, physically justified usable-capacity account:
for example, remaining permitted contact cycles on a particular retained surface,
remaining tool-use capacity, or a material inventory. Each coordinate has its own
units. This is not a universal scalar definition of health, energy or information.
A voltage, probability of failure or signed pose error cannot be inserted as a
consumable credit without deriving a valid bound.

Let n_j be the cumulative number of completed renewal operations of type j, and N
the number of completed *required useful transformations*. Assume the following
componentwise optimistic upper bound holds at their accounting endpoints for every
admissible execution:

$$
 0\le q\le q_0+S n-gN+E,\qquad n\ge0.                 \tag{1}
$$

Column S_j bounds the net capacity created and consumed by the complete operation,
including access, inspection, commissioning, support wear and required recovery.
g >= 0 is a lower bound on consumption per required useful transformation. E >= 0
bounds extra capacity supplied outside those counted operations. All repeatedly
available replenishment routes belong in S or an explicit ongoing E contract.
Finite incoming stocks belong in q_0/E; do not also count their use as an unlimited
restoration route. Combined operations that both perform useful work and restore
support must appear with their full net effect; no separate positive consumption
g may be imposed if that contradicts such an available route. If operation duration matters, unfinished actions and path
constraints need separate accounting. Equation (1) is only a necessary projection
of that fuller physical model.

The bound is deliberately optimistic for an impossibility test: maximum justified
restoration and minimum justified consumption. Failing it excludes the actual
system only if every physically available alternative obeys it. State-dependent
processes can use a uniform envelope over the declared admissible region; if that
envelope is unavailable, this certificate is unavailable too.

### Proposition: finite useful-transformation bound

Suppose there is a nonzero weight vector w >= 0 with

$$
 w^T S\le0,\qquad w^T g>0.                            \tag{2}
$$

Weights convert each coordinate into the common units of this mathematical account;
they are not asserted to be economic prices. If w^T E <= B for a finite B, then

$$
 N\le {w^Tq_0+B\over w^Tg}.                           \tag{3}
$$

**Proof.** Multiply (1) by w. Its left side is nonnegative. Since n >= 0, the
term w^T S n is nonpositive, so `0 <= w^T q_0 - (w^T g) N + B`.
Rearrangement gives (3). The bound holds for any ordering, policy, durations and
observations satisfying (1). No stochastic independence or stationary rate is
assumed. QED.

This is a linear potential/dual certificate, closely related to Petri-net resource
invariants and Farkas' alternative. It is not a new conservation law. Different
units or subdivisions of an account require consistent transformation of S, g and
w; the conclusion does not depend on counting represented components.

## 3. What the certificate says an intervention must change

For a changed design d, express retained physical accounts in the same units and
include every new action in S_d. Added states may be projected onto those retained
accounts; ignoring their own wear is optimistic for exclusion, not acceptance.
If the same w still obeys `w^T S_d <= 0`, `w^T g_d > 0`, and external contribution
remains finite, (3) still applies. Hence:

- Extra initial stock or a larger finite reserve increases the finite bound. It
  cannot make the number of required changes unbounded under the same relations.
- Longer life of a component outside the weighted account is irrelevant **if** its
  modification changes none of the projected restoration/consumption bounds.
  Indirect effects must be checked; physical components are not independent merely
  because their names differ.
- A new sensor, path or helper that leaves every available action nonpositive in
  this account cannot remove this particular obstruction. It may improve another
  requirement or the finite-mission cost.
- A successful modification must break at least one premise: enable positive net
  restoration in this account, remove the necessary consumption, or establish a
  continuing external supply. Breaking one certificate is necessary, not sufficient;
  another resource, deadline, reference or reachability obstruction may remain.

A finite external visit can install a modification that changes S permanently, or
seed a previously unreachable viable operating regime. Such a visit can matter
indefinitely. The impossibility concerns finite added capacity *without* changing
the persistent balance. In a fully observed exact transition model, finite help
followed by unaided continuation succeeds precisely when the assisted safe path
reaches the unaided viability set. That is standard capture-basin reasoning.
A temporary fixture used repeatedly is recurring support, not a finite intervention.

### An inverse lower bound, rather than an invented optimum

For target N, the maximum weighted capacity the modified execution can contribute
through renewal and external support must be at least
`(w^T g_d) N - w^T q_0`. If a candidate cannot supply that quantity, reject it even
if its nominal cost is small. For unbounded N the contribution must grow, or the
required consumption must vanish. Any catalogue-based minimum-cost search may use
these exclusions, but it must then prove executable causal continuation for its
survivors. Linear/MILP dual cuts and viability-constrained co-design already provide
the relevant optimization machinery. An exclusion test does not find an unseen
physical invention or prove minimum complete cost.

## 4. When support consumes support: an explicit feedback boundary

For a restricted balance model, scale the accounts by declared capacity units.
Suppose restoring one unit of account j consumes A_ij units of account i, with
A >= 0. Its net restoration matrix is `I-A`. Let b >= 0 be the required capacity
consumption rate. A continuous, divisible, unlimited-rate **balance relaxation** is

$$
 z\ge Az+b,\qquad z\ge0.                              \tag{4}
$$

Restoration rates z are not automatically executable discrete operations. For an
irreducible A and nonzero b, finite z satisfying (4) exists **iff** rho(A)<1.

**Necessity.** Let w>0 be a left Perron vector: `w^T A=rho(A) w^T`.
Multiplication gives `(1-rho(A)) w^T z >= w^T b > 0`. Thus rho(A)<1.
This same w supplies (2) when rho(A)>=1.

**Sufficiency for the relaxation only.** If rho(A)<1, the nonnegative series
`z_* = sum_(k>=0) A^k b = (I-A)^(-1)b` converges and satisfies equality in (4).
Every feasible z dominates every partial sum, hence z >= z_*. This is the familiar
productive input-output/positive-matrix result, not new renewal theory.

For reducible A, analyze only demand-activated dependencies: the indices reachable
in the direction of consumption from supp(b), equivalently the support of
`b + A b + A^2 b + ...`. Every strongly connected block in that induced system
must have spectral radius below one. To see necessity, a demand-activated block
receives a nonzero direct or propagated demand; its positive left Perron vector
gives the same contradiction as above. For sufficiency, order the active blocks
triangularly: their radii bound the active matrix radius below one, so its Neumann
series converges. A disconnected, unused bad block does not
prevent the demanded service. Improving a block outside an activated failing block
cannot repair that block while its internal coefficients and positive induced demand
remain unchanged. Removing the demand path is a different architectural intervention.

Rate bounds add another necessary constraint, such as `tau^T z_* <= 1` for one
exclusive resource with action durations tau. Even this does not certify a schedule:
the retained `(2,3,12)` counterexample has positive nominal spare workload and no
sustained single-resource schedule. Do not replace the earlier temporal result with
this balance relaxation.

## 5. Added support must pass its own balance

Partition a candidate's consumption matrix between primary and helper accounts:

$$
 A_d=\begin{pmatrix}P&B\\C&D\end{pmatrix},\qquad
 b_d=\begin{pmatrix}b_p\\b_h\end{pmatrix}.
$$

P describes primary consumption **after** the proposed intervention. It may improve
on the original design. C is helper capacity consumed by primary restoration;
B is primary capacity consumed by helper restoration; D is the helper's own
internal consumption. For rho(D)<1, elimination of helper demand gives

$$
 h=(I-D)^{-1}(b_h+Cp),\qquad
 p\ge [P+B(I-D)^{-1}C]p+b_p+B(I-D)^{-1}b_h.            \tag{5}
$$

For any feasible inequalities, h is at least the displayed quantity, proving the
necessary primary inequality. Conversely a feasible primary p, together with that
minimal h, satisfies both original balance inequalities. Thus elimination is exact
for this relaxation. The Schur-complement term is the full repeated consumption
feedback; replacing it by BC alone omits the helper's repeated internal renewal.
Demand-inactive helper blocks need the qualification in section 4.

For one primary and one helper account, denote the four entries by alpha, beta, gamma,
and delta, and assume both are demand-activated. Then finite positive balance is
possible precisely when

$$
 \alpha<1,\quad\delta<1,\quad
 \beta\gamma<(1-\alpha)(1-\delta).                         \tag{6}
$$

This follows by applying (5): `alpha + beta*gamma/(1-delta) < 1`.
A helper may make alpha<1 while the combined design still fails (6). Conversely reducing
the wear incurred while renewing the helper, beta or delta, can cross the boundary
without improving the primary unit's own lifetime. This is a nonlocal design lever,
but the boundary belongs to a specified physical balance model, not a universal
phase transition. Equality is excluded for positive demand; finite reserves only
postpone exhaustion there.

The entries in (5) are induced by physical design choices, not independent free
knobs. Changing one interface may change several entries, units and constraints;
recompute the whole model rather than varying one coefficient without justification.

No lower complete cost for temporary support is established. Recurring transport,
setup, access, reference transfer, wear and the helper's own replacement belong in
its comparison against permanent redundancy, migration and a fixed backbone.
The standard Schur complement is doing the mathematical work here; claiming its
invention or a new general inverse-design algorithm would be false.

## 6. A physical architectural consequence that can be tested

Consider a repeatedly used retained mating surface or fixture interface. Suppose
each required change consumes at least epsilon>0 of its finite usable capacity Q,
and the permitted operations restore none of that surface. Projection onto that
one account yields `N <= (Q+B)/epsilon`. A longer-lived removable tool, better
planning, and a finite visiting helper cannot remove that bound if every route
still uses the same retained surface. This statement needs a validated consumption
bound; no positive universal wear per operation is assumed.

The inverse physical choices are consequently quite specific:

1. Move the consumed surface into a replaceable wear insert/cartridge, **and** prove
   an accessible supported path for replacing the insert's own seating/support.
2. Provide a genuinely different load/connection route that avoids the consumption
   account, charging its new interfaces and support.
3. Replenish/recondition the retained surface by a physically executable process.
4. Accept the finite bound if it meets the mission more economically.

Replaceable wear parts, sacrificial interfaces, redundant paths and reconditioning
are conventional engineering. The result gives no preference to a distributed robot
or elaborate modular structure over a passive insert. It says which physical account
a candidate must affect, not that existing spacecraft never address it. A new
architecture claim requires evidence of a case where the strongest conventional
choice fails or incurs demonstrably higher complete burden.

The smallest useful investigation is a **paired interface-renewal study**: renew the
useful module and then the support/contact carrier that enabled that renewal; finish
another required useful operation. Catalogue every contact and access path. Measure
or bound the capacity consumed/restored in both directions, complete durations,
service interruption, reference error and commissioning/abort requirements. Fit no
arbitrary failure probability and impose no artificial scheduling slots.

The current architecture lane can use the certificate to choose which carrier or
contact must be included in its ADR-014 support/reference comparison. Its geometric
and calibration constraints remain independent. This is a proposed experimental
question, not a selected apparatus or permission to operate it.

## 7. Falsification, sufficiency and contribution status

| Statement | What would invalidate it or its application |
|---|---|
| Bound (3) | An admissible execution obeying (1) and (2) but exceeding (3); algebraically impossible if the premises hold. |
| Physical exclusion | An omitted reconditioning/bypass operation, wrong sign or bound on consumption, double-counted stock, or support replenishment not accounted in E/S. |
| Irrelevant intervention | Evidence that the modification actually changes a weighted row, enables a new positive-net action, removes required demand or changes the supply contract. |
| Helper boundary (6) | A nonnegative finite balance solution violating (6) under its active-demand premises; compare full equations with independent block elimination. |
| Executable architecture | Passing balance while failing access, reference accuracy, conservation, deadline, stock, partial-observation or recovery constraints. Balance alone never certified this. |
| Novelty/advantage | The closest existing methods already derive the same mathematics; no physical comparator has been beaten. This negative finding is retained. |

A robust claim uses one implementable causal policy for every allowed disturbance,
not a separately optimized schedule for each hidden state. For exclusion, an
optimistic physically sound envelope is sufficient. For acceptance, sound lower
restoration/upper-consumption guarantees and all path obligations are needed.
The existence of a favorable stationary balance is neither of these physical proofs.

**Present contribution:** a derived inverse-design exclusion and exact support-feedback
boundary for a stated relaxation, plus a falsifiable physical intervention question.
**Not established:** an original general theorem, complete viability certificate,
minimum-cost physically realizable modification, spacecraft advantage or experimental
result. The conventional mathematics wins the balance subproblem. The next decision
requires an actual candidate's operation/consumption bounds and competing physical
paths; more arbitrary scheduling or matrix cases cannot supply those facts.
