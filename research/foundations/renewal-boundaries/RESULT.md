# Renewable dependencies do not imply executable renewal

10 December 2026 · independent foundations lane · analytical result, proposed for
integration. No hardware, flight, novelty or comparative-performance claim.

**Result:** an unweighted fraction of renewable dependencies cannot classify
indefinite renewal in the class considered here. Even a network whose represented
internal dependencies are all renewable, with individually executable operations
and adequate supplies, can have no
schedule that renews its transformation-support infrastructure. Individual minimum
maintenance rates can sum to less than available capacity while every sustained
schedule leaves no slot for an additional transformation.

The decisive obstruction below is an independently reconstructed application of
established pinwheel scheduling. It is not a new scheduling theorem. Its useful
consequence for CARTAN is to require an executable recurring service schedule,
including servicing the servicer, before accepting a dependency-closure argument.
The original scientific direction remains open: co-design those physical
operations and service obligations so that the required schedule exists.

## 1. The hypothesis being rejected

Fix the system boundary, required services, environmental contract and dependency
representation. Let D be a finite set of represented dependency obligations. Mark
an obligation renewable if a declared primitive can restore its supporting
capability in some admissible context. Let rho be the renewable count divided by
|D|. This is potential local restorability, not an assumption of global perpetual
executability. Defining every obligation as already indefinitely renewable would
make the proposed classifier circular.

The rejected claim is that a constant threshold on rho is necessary and sufficient
for indefinite service-preserving renewal across these systems. In fact **no
function of rho alone** can make that classification: section 2 gives opposite
answers at the same rho=1. There can still be useful necessary conditions,
restricted sufficient thresholds, or ensemble-specific phase transitions. Nor is
there a claim that no scalar could encode the answer: an indicator of the actual
viability set trivially could.

A simpler structural pair illustrates the role of essentiality. Take renewable
capability R and finite-life, unrestorable capability F. With identical R renewal
primitives, service `R AND F` must fail after F expires. Service `R OR F` can
continue through R alone under its stipulated recurring renewal contract. Both
count one renewable and one fixed capability; only the first makes F essential.
Including an unused optional branch can alter rho without altering the service
problem. Conversely, splitting one represented capability into several bookkeeping
nodes changes an unweighted fraction without adding a physical transformation.
Any useful statistic therefore needs a fixed representation and service semantics.

The all-renewable example below avoids this optional-component objection entirely.
Both examples use the same explicit, adequate external-flow contract; neither
claims autonomy from the environment or renewability of an unmodeled supplier.

## 2. A temporal obstruction with adequate nominal capacity

Consider three recurring operations A, B and C. C may restore a tool, reference
fixture or other capability needed for future transformations. Each operation
takes one complete slot on a shared exclusive physical resource. Its physical
prerequisites and service continuity during the operation are stipulated valid.
No failures, supply shortages or hidden degradation are needed for the result.
All three operations are locally repeatable and renewable.

A period p means that every p consecutive slots must contain that operation.
It is a maximum gap, not a request for one operation in each separately aligned
calendar block. Completing at a deadline is allowed. An idle slot is permitted
when the obligations allow it. Simultaneous operations, preemption, changing slot
length and service interruption are outside this specific model.

### Proposition 1: no interior transformation slot

If A must occur in every two slots and B in every three, a schedule meeting both
requirements cannot contain any other action at an interior position.

**Proof.** Put another action X at position t. The windows `(t-1,t)` and
`(t,t+1)` each require A. Since X is not A, positions t-1 and t+1 must both be A.
The three-slot window is therefore `A X A`. It contains no B, a contradiction.
This also holds when X is idle. QED.

Consequently `(2,3,M)` is unschedulable for every finite positive integer M:
recurring C must eventually occur at an interior position of an infinite run.
At startup, a specially supplied initial state can admit one early C. That does
not permit recurring C. For a bi-infinite schedule there is no boundary exception.
The obstruction is given in the pinwheel literature; see
[Kawamura, accepted 2026 version, introduction](https://arxiv.org/pdf/2606.27104v2).

For n slots, task i requires at least floor(n/p_i) executions. Because at most
one operation occupies each slot, dividing by n and taking n to infinity gives
the necessary load condition

```math
 D=\sum_i 1/p_i\leq 1.
```

This is a lower bound on workload, not a realizable schedule. For A and B alone
D=5/6, but their timing forces the resource to remain occupied. The nominal
1/6 remainder is not an actual idle-time allocation.

### Corollary: identical fraction and density, opposite answers

| Obligations | Renewable fraction | Nominal load | Sustained schedule |
|---|---:|---:|---|
| `(2,3,12)` | 1 | 11/12 | Impossible, by Proposition 1 |
| `(2,4,6)` | 1 | 11/12 | Repeat `A B A C` |

In the second row A has gap 2, B gap 4, C gap 4; each respects its bound. The
number of tasks, exclusive-resource topology and local renewable labels can be
identical. Only the deadline allocation changes. Thus topology alone is also
insufficient when physical times are omitted. Feasibility of the second row is
conditional on the stipulated primitives; it is not a demonstrated spacecraft.

Increasing C's lifetime to any finite M cannot solve the first system. Relaxing
B's period from 3 to 4 permits `A B A C` for any M>=4. A truly independent second
resource permits the repeat `(A+C), B` for the original periods. These are changes
to assumptions, not exceptions to the proof. They identify which physical changes
could matter: a longer service reserve for B, shorter operations, genuine
concurrency, or temporary external support. Merely making C more durable does not
create an execution window under the original constraints.

This does not contradict the restricted pinwheel theorem that D<=5/6 is a
sufficient condition for integer unit-time instances. That theorem is a uniform
guarantee within a specified model, not a necessary-and-sufficient classifier
above its bound. Its large computer-assisted proof was read but not reproduced
here. It must not be transferred to variable-duration spacecraft work.

### Exact checks and a finite-demonstration trap

[check.py](check.py) constructs the entire age-state graph for the five declared
cases. Backward deletion of states without a surviving successor agrees with an
independent reachable-cycle test from every state. Reported cyclic schedules are
also checked directly against every circular deadline window. A separate
three-symbol enumeration checks the local contradiction; explicit schedules check
the relaxed assumptions. See [results.json](results.json) and
[verification.json](verification.json).

With all three ages initially zero, `(2,3,12)` has no viable state yet permits a
13-slot safe prefix, for example `C A B A B A B A B A B A C`. No fourteenth action
can extend that word safely: A and B are both due. The checker independently finds
a longest prefix of length 13. This is computational verification for one exact
instance, not the proof for arbitrary M. It demonstrates why finite successful
renewal trials alone cannot establish indefinite renewability.

## 3. The smallest adequate physical formulation

Use established hybrid control and viability concepts. A dependency graph is a
projection of this model, not a replacement for it. A physical state x contains
configuration and access geometry, active service paths, material stocks, stored
energy, temperatures, mechanical momentum, component damage and remaining life,
tool condition, and clocks for obligations. These coordinates are included only
where the chosen primitive requires them; this is not a proposed universal schema.

Between events, dynamics have the form `dx/dt in F_q(x,u,w)`, where q is the
configuration, u the applied control and w bounded uncertainty. A transformation
has a guard, positive duration, a controlled trajectory and an end-state relation.
Releasing a connector is not an instantaneous magic reset of a component's age,
energy or accessibility. Support, isolation and essential service constraints must
hold along the trajectory, including required abort and recommissioning paths.
Replacement resets only the damage coordinates actually restored.

Observations `y=h(x,v)` differ from x; a command is not evidence of execution.
The controller uses observation history or its compatible-state set B. A missing
observation is not zero damage. A state known only to be in B cannot be treated
as whichever member makes the preferred action executable.

Conservation imposes constraints before scheduling. For material inventories m,
internal conversion S and rates r, `dm/dt=S r + b_in-b_out`; every relevant
conservation vector l obeys `l^T S=0`, with boundary flows accounted separately.
Energy balances include storage, work, heat and transported matter. Linear and
angular momentum balances include external force, torque and boundary momentum
flux; relocating a mass does not silently reset attitude. Available energy and
heat-rejection rates both matter. An adequate energy integral need not satisfy an
instantaneous power limit. These are physical constraints, not quantities inferred
from renewable-node counts.

Let K encode acceptable service and physical limits, including finite deadlines
for required renewals. In an **exact finite-state**, fully observed deterministic
abstraction, define

```math
 P(V)=\{x\in K:\exists a,\ \text{the complete action is admissible and stays in K,
 and its successor belongs to V}\}.
```

Starting at V_0=K, repeatedly set V_(n+1)=P(V_n). The stabilized set V_* is the
set from which an infinite safe action sequence exists. One direction follows by
retaining a successor in V_* forever; the other follows because deletion at round
n rules out an n-step continuation. Positive minimum action duration excludes
infinitely many actions in finite physical time. Equivalently, a finite graph
must reach a directed cycle. This is standard viability/graph reasoning, not an
original theorem or a proof that a finite abstraction of hardware is sound.

Bounded renewal clocks make perpetual safety imply recurring maintenance. Without
such clocks or an explicit recurrence condition, a safe idle self-loop could be
misreported as renewal. A cycle in configuration alone is insufficient when
stock, damage or reference error changes on each traversal.

For uncertainty, action selection precedes the disturbance: the corresponding
condition is `exists admissible policy, for every allowed disturbance`, with all
resulting trajectories safe and successors retained. With partial observation,
use implementable observation-based policies and all compatible physical states.
An existential favorable realization is not robust viability. Infinite-dimensional
hybrid models need additional regularity and non-Zeno conditions; finite pruning
does not establish their kernels. [Aubin et al. (2002)](https://people.eecs.berkeley.edu/~sastry/pubs/PDFs%20of%20Pubs2000-2005/Pdfs%20of%20Misc.Others/Aubin/Aubin%2CLygerosImpulseDifferential2002.pdf)
is a governing reference; its distinctions and assumptions matter.

For a proposed upgrade g, require an admissible path that completes g and returns
to the viability set for the **resulting** obligations. This is stronger than
demonstrating g once. A larger set of useful attainable service objectives can
represent evolvability, but additional load can shrink future options. Expansion
must be proved against specified objectives, resources and environments; it is
not automatic from adding modules.

## 4. Other counterexamples that the formulation must retain

Each construction is a conditional mathematical witness, not an empirical rate
estimate. The favorable comparison changes only the stated obstruction.

| Missing distinction | Counterexample and consequence |
|---|---|
| Essential versus optional fixed dependency | `R AND F` versus `R OR F` in section 1: the same count can hide a finite-life cut in all service paths. |
| Alternative physical pathways | With both tools A and B failed, the primitives “A repairs B” and “B repairs A” form a closed graph but neither is enabled. A separate, accessible manual or external starter path changes reachability without repairing the original cycle argument. |
| Finite consumable inventory | Every required renewal consumes at least c>0 of an unreplenished stock s. After n renewals, `s_n<=s_0-n c`; at most floor(s_0/c) can complete. A recyclable material loop is not subject to this bound unless its irrecoverable loss is bounded below. |
| Degradation of the renewal tool | A payload replacement requires tool life d>0. Tool life is H and no enabled action restores it. At most floor(H/d) such replacements can complete, even if payload replacements are unlimited. Declaring a tool-repair edge does not help when the tool must outlive its own unavailable repair. |
| Inaccessible interfaces | In configuration q, every route to replace an essential wear item requires opening a boundary whose load-bearing or isolation prerequisite is false. The action's guard is empty in the reachable set. A line on a dependency graph does not produce access. |
| Incompatible deadlines | Proposition 1, even with unlimited replenishment and independently valid primitives. |
| Common-cause loss | Two nominal service paths share the only supply/reference whose loss disables both. If that loss is an allowed disturbance and there is no recovery before the service deadline, robust viability fails. No independent-failure probability multiplication is justified. |
| Renewal-induced failure | Servicing A has an allowed outcome that disables the sole supporting B before A is restored. If no timely abort or third support exists, that action is not robustly admissible even when its nominal outcome closes a cycle. |
| Insufficient energy or matter | A complete operation requires E while storage plus deliverable energy before its deadline is less than E; or an essential element has no remaining source. No ordering repairs that deficit. A heat or power rate bound can rule out an operation despite an adequate total energy budget. |
| Insufficient information | Indistinguishable states x1,x2 require incompatible immediate actions a1,a2 to preserve service; all other actions, including waiting, miss the deadline. Each state is viable when observed, but their shared observation admits no safe policy. This is a constructive observability obstruction, not a numerical uncertainty penalty. |
| Physically unavailable recovery | A target state satisfies the balance equation, but all transitions into it require an unavailable seed tool. In Petri-net form, `X -> Y` and `Y -> X` have balanced firing vector (1,1), yet marking (0,0) enables neither transition. A transition invariant does not prove execution. |
| Limited external infrastructure | Imported parts arrive only up to finite time T; thereafter inventory is finite and the consumable bound applies. Alternatively an outage exceeds every local hold-up interval. Reclassifying the provider as “external” does not remove the dependency; it changes the boundary contract. |

An infinite supply is always an explicit open-system idealization. No result here
claims physically isolated perpetual renewal. Conversely, no fixed loss per
renewal is deduced from the second law alone: any positive loss bound must be
justified for the chosen process. The prior resource-budget negative results
remain operative.

## 5. Reliability, recovery, renewal and evolution are different questions

For specified service S and a validated stochastic model, reliability over horizon
H is the probability of satisfying S throughout [0,H]. Availability permits
specified downtime and is different again. Recoverability asks whether a failed
or degraded state can reach an acceptable state under admissible actions, costs
and deadlines. Renewability asks whether degradation of the required capabilities,
including renewal infrastructure, can repeatedly be reversed while meeting the
service and environmental contract. Evolvability concerns acquiring additional
useful attainable capabilities while preserving whatever future obligations are
required. None of these implies all the others.

A perfect-repair stochastic renewal process is a modeling assumption about
post-repair condition and inter-event times. It is not evidence that repair
tools, power supplies, stocks or calibrated references can themselves be renewed.
Imperfect repair needs a damage/virtual-age model supported by observations; do
not force an exponential hazard or reset every state coordinate to zero.

There is also a simple infinite-horizon caution. Let S_n be survival through n
required renewals. If, conditional on every surviving history, the next renewal
has irrecoverable-failure probability at least p>0, then

```math
 P(S_n)\leq(1-p)^n\longrightarrow0.
```

**Proof:** conditional survival is at most 1-p; apply conditional expectation and
iterate. Independence is unnecessary. This is a conditional analytical bound,
not a measured CARTAN failure probability. If there is no uniform lower bound,
the conclusion does not follow from “each risk is nonzero” alone. A deterministic
infinite safe trajectory and finite-horizon stochastic reliability must therefore
remain separate deliverables.

## 6. What has been contributed, and what would break it

| Candidate | Existing theory and present finding | Falsification and consequence |
|---|---|---|
| Universal renewable-fraction threshold | Refuted as a complete classifier by equal-fraction counterexamples. Ensemble RAF thresholds address a different, specified probability model. No general scalar impossibility is claimed. | A definition restricting the class enough to exclude these counterexamples requires a new, explicitly narrower theorem; it does not rescue the universal claim. |
| Spare nominal load guarantees another renewal | Refuted by a known scheduling obstruction, independently proved and checked here. Equal-load witnesses expose the specific missing variable: temporal executability. | A valid infinite `(2,3,M)` schedule under the stated rules would contradict the proof. Physical batching, preemption or concurrency instead falsifies its applicability to that design. |
| A recurring physical execution contract as the design criterion | Established viability, timed scheduling and resource games are adequate conceptual foundations. The unresolved contribution is a validated mapping from co-renewing hardware to these models. | Missing guards, unmodeled wear, inaccurate durations or unsound abstraction invalidate a hardware guarantee. A finite state count does not repair such omissions. |

No novel foundational theorem has been established. The decisive refutation is
the outcome of this investigation; it redirects research from counting renewable
parts toward physically executable renewal under coupled timing and resource
constraints. Calling this a newly discovered phase transition would be false.

The mathematical result favors no permanent core, single spacecraft body or
centralized tool. Distributed maintenance paths, exchanged roles and temporary
external support are possible ways to alter an exclusive resource constraint.
They also add transport, coordination, common-cause and supply obligations.
Redundancy helps only if it creates an executable path when the original support
is unavailable. Local lifetime improvement should target the obligation blocking
that path, which need not be the least durable renewal tool.

### Smallest decisive physical investigation, proposed only

Use two continuously required low-energy service loads with measured local
hold-up, and one removable item needed for subsequent servicing. Compare a shared
exclusive servicing fixture with a physically independent temporary support path.
Hold delivered service, inventories and available energy fixed except for the
explicit support-path difference. First measure isolation, access, removal,
replacement, reconnection, inspection, recommissioning and abort times, and the
support consumed during each. Include the support item's own renewal.

Build the smallest continuous-time model from those measurements. Do not force
real equipment into the integers 2 and 3 or impose artificial slotting to obtain
the desired answer. If overlapping, shorter or preemptible operations are
physically possible, include them. Preregister service limits, uncertainty bounds,
initial ages/charge, permitted external help and the minimum remaining resources
needed for the next renewal before executing a test.

Use a competent conventional procedure/interlocked controller (B0), then assess
trained operator assistance (B1) and simpler additional sensing or passive
support/interlocks (B2), retaining the meanings in
[the existing protocol](../../protocol.md). Give any proposed controller the
same information and permitted actions as B0; charge additional hardware and
external assistance to the relevant comparison. B1 needs a real human study to
support human-performance claims. Ordinary recovery or a passive reserve may
solve the problem. No controller advantage or catastrophic baseline failure is
required, and no such comparative experiment has been run.

The discriminating observation is whether the support item can be renewed while
both services remain within limits **and** the measured final state admits the
next required renewal. A merely reconnected item or completed first exchange is
insufficient. Compare the same unfavorable initial states for both arrangements.
An observed safe shared-fixture route outside the model invalidates the model's
exclusion; failure of the independent arrangement challenges its proposed guard
or support budget. A finite success supports the primitive and its local model,
not indefinite reliability or flight readiness. No equipment or physical operation
was authorized or performed here.

The next analytical problem is to bound the temporary independent support needed
to escape the maintenance obstruction under measured variable durations and
partial observation. Existing timed viability methods may suffice. Originality,
tractable certificates and a useful physical realization remain unresolved.

## Relation to retained CARTAN findings

ADR-009's broad physical-evolution mission and ADR-013's dependency/balance/causal
distinctions survive this investigation. The two-provider result remains valid
under its premises; it does not cover a third competing obligation. ECA-1's ties,
ECA-2's complete commissioning/abort budgets, ECA-3's late-area loss and successful
conventional bypass, and the earlier retry/park null result are not superseded.
No overall spacecraft advantage follows from this packet.

The active architecture lane's uncommitted ADR-014 and service-overlap note were
observed read-only at initialization. Their reference/geometry argument is a
separate proposed constraint; this result neither relies on nor integrates those
mutable files. Shared decisions and contracts await coordinated review.
