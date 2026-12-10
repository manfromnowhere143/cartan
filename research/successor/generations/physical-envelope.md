# Physical envelope for renewal across generations

10 December 2026. Analytical specification under [ADR-012](../../decisions/ADR-012.md).
These are elementary conservation, robust-control and scheduling arguments, not
claimed new mathematics or a complete spacecraft viability calculation.

## 1. Future requirements and the information boundary

Retain ADR-011's causal-policy formulation. A design `d` fixes physical resources,
access geometry and allowed interfaces. History `h_t` contains observations,
committed requirements, installation/exposure history, resources already consumed
and external offers actually available by time `t`. A policy is `a_t = pi(h_t)`.
Two scenarios with identical available histories must receive identical actions
until an observation distinguishes them. A policy is not a precomputed route with
access to future demand or hidden physical state.

Let `Omega` be the declared family of demand, environment, degradation and delivery
histories. For horizon `H`, define attainable capability guarantees as vectors `c`
for which **one causal policy** maintains required path services and physical
constraints for every compatible scenario, commissions at least `c` by its stated
deadline, and retains the specified recovery options. The full state includes
resource inventories and commissioning status; endpoints alone are insufficient.
Use the same `Omega` and observations for every competitor.

Unknown future requirements can mean the exact member of a bounded family is
unknown. It cannot mean a guarantee for arbitrary power, mass, geometry, data rate
or instantaneous demand. A held-out workload tests adaptation within the declared
family; it is not evidence of universal compatibility with unforeseen technology.
Outside-family events retain the established service if possible and produce an
unresolved expansion request, not an automatic authorization to grow.

## 2. A demand and replenishment limit

Consider one non-bufferable resource, such as instantaneous bus capacity for an
essential load. Let current demand be `D0`, available capacity before expansion be
`C`, a possible immediate demand step be at most `Delta`, subsequent increase at
most `rho` per unit time, and worst detection-to-commissioning delay be `tau`.
Assume these bounds can occur together and every demand must be served immediately.

The necessary condition is

`C - D0 >= Delta + rho tau`.

Proof: the compatible demand trajectory `D0 + Delta + rho t` reaches the right
side at commissioning. Existing capacity must cover it at every earlier instant.
If the step and rate extremes cannot co-occur, use the joint scenario envelope,
not an artificial combination of independent worst cases. This bound alone is
not sufficient: voltage, thermal state, geometry and other resources must also hold.

If `rho > 0`, finite headroom and unbounded delivery/commissioning delay cannot
guarantee service for this family. If arbitrary instantaneous demand is permitted,
no finite initial capacity can provide the guarantee. These statements do not
prohibit useful evolution: new discretionary capability may wait for its utility
to be commissioned, while established essential services remain protected.

For a bufferable resource, use inventory dynamics and deadline constraints.
Storage can absorb a rate imbalance temporarily; it cannot satisfy a requirement
for timely useful output merely by accumulating unfinished work.

## 3. Conservation across a temporarily interrupted path

For a retained thermal domain with stored energy `U`, sum component balances:

`dU/dt = Q_generated + Q_imported - Q_rejected - Q_exported`.

Internal heat transfers cancel. During a utility cut, if net input is bounded
below by `p_min > 0`, then safe duration necessarily satisfies

`tau <= (U_max - U_entry) / p_min`.

Integrating the differential inequality proves the result. For time-varying bounds,
replace `p_min tau` with the integral of the lower bound. This is a necessary
aggregate condition; a local component can exceed its temperature limit before
the aggregate energy limit is reached. Spatial gradients and joint resistance
therefore cannot be eliminated by a single heat-capacity number.

Conversely, an upper net-input bound integrated within **every relevant local**
energy/temperature margin can be sufficient for a restricted model when its other
assumptions are met. Failure of that conservative check is unresolved. To claim
all admissible physical cases fail, a lower deficit bound must exceed even the
largest admissible reserve. A single compatible counterexample instead refutes a
universal service guarantee; it does not prove that every case fails. Do not
interchange these quantifiers.

The analogous electrical balance is `dE/dt = P_supply - P_load - P_loss`, with
voltage/current/dynamic limits as additional constraints. The data balance is
`dB/dt = r_arrival - r_completed`, with memory and latency limits. These inventories
have different units and cannot be summed into a universal resource score.
Each completion and recovery branch must fit its own cumulative deficits.

## 4. Geometry and transport are part of the capacity

A thermal path through a spreader, two demountable contacts and a strap has

`R_path = R_spreader + R_contact,1 + L/(kappa A_cross) + R_contact,2 + R_sink`,

under the one-dimensional, steady, series-resistance approximation. Its conductance
is `G_path = 1/R_path`. Bulk conductivity alone does not establish end-to-end
conductance. Joint preload, surface condition, installation cycles, harnesses and
parallel parasitic paths must be represented or measured. Measured temperature
differences must bracket the path actually being claimed.

For radiation, component `i` obeys an energy balance with emitted/absorbed radiation,
view factors, electrical heat and conductive contacts. In the restricted unobstructed
model, `Q <= epsilon sigma A (T_limit^4 - T_sink^4) - A b` is a necessary steady
rejection condition. `sigma = 5.670374419e-8 W m^-2 K^-4`; all other quantities
need an applicable source or measurement. ECA-3 remains the scoped calculation.

For real diffuse surfaces, use a radiosity model and the relations
`A_i F_ij = A_j F_ji` and `sum_j F_ij = 1` for an appropriately closed enclosure.
Growing an array can obstruct its own view or change absorbed solar/planetary
flux. Gross panel area is not effective heat-rejection area. Added solar power
also produces waste heat; increasing one utility is not an independent improvement.

For every required exchange, the tool and module swept volumes must avoid occupied
geometry and retain clearance under uncertainty. Contact/retention loads, structural
stiffness, flexible modes, mass properties and imparted momentum remain constraints.
In orbit, incoming/outgoing material and service impulses must enter momentum and
attitude budgets. A benchtop fixture does not establish those budgets.

**Access is a consumable design opportunity:** a functional upgrade that occupies
the only route for a required future utility change can remove that change from
the attainable set, even when its power/thermal endpoint is feasible. Preserve
an alternative access route or charge the relocation needed to create one.

## 5. Restricted constructive sufficient condition

For one prescribed renewal and declared disturbance family, a service-preserving
procedure exists if all of the following are established together:

1. The old or temporary path can support every required service during preparation
   and the longest admitted completion/recovery interval.
2. The new utility can be installed, tested and commissioned without violating
   those services; its geometry, transients and shared-resource demands are bounded.
3. The observations distinguish the states required by each decision, or a common
   action is valid for every compatible state. Command acknowledgment is insufficient.
4. New-path support is established under the required load before the old path
   becomes irrecoverable. Any transfer gap fits measured reserves and deadlines.
5. Until the last reversible point, loss or rejection of the new path has an
   attainable recovery branch. After that point, the stated fault tolerance must
   be supplied by the new configuration; the removed old path cannot be counted.
6. The terminal configuration restores the required reserve/access conditions for
   the next admitted event or reaches a declared resupply opportunity in time.

Construction: keep the established path; install the new path within its bounded
preparation envelope; test using permitted reserve; transfer only after the
new-path predicate is established; recover or withhold when it is not; remove the
old utility only after the new configuration meets its terminal conditions.
The hypotheses establish every interval and transition of this procedure.

The construction must use the same observation-based rule for indistinguishable
histories across the admitted family; separate hindsight procedures for each
scenario do not establish one causal policy.

Repeated application gives a finite sequence guarantee by induction **only while
the hypotheses are re-established at each generation**. It does not prove infinite
lifetime, arbitrary failure recovery or unlimited growth. Closed finite resources
cannot fund indefinite positive consumption. Replenishment timing, wear, exposure
and changes in the physical model must remain in the induction hypotheses.

This is a constructive sufficient argument for a restricted procedure, not a
necessary condition for every architecture. Storage-supported interruption or a
whole replacement with functional handover can succeed without utility overlap.

## 6. The renewal mechanism can become the next limit

Suppose a utility is fully unavailable during its replacement, and the temporary
path can sustain at most `P_bridge` of the required non-bufferable service load.
If that load after `k` accepted additions is `P0 + k DeltaP`, with `DeltaP > 0`,
then renewal requires

`P0 + k DeltaP <= P_bridge`.

If `P_bridge >= P0`, at most
`floor((P_bridge-P0)/DeltaP)` such additions can precede a supported renewal using
that fixed bridge. If `P_bridge < P0`, even the initial renewal lacks this support.
This is a capacity bound, not a predicted number of spacecraft generations.
Bufferable interruption instead uses the duration/reserve inequalities above.
If load growth is bounded or can pause without violating established services,
the corresponding demand envelope replaces this linear example.

Thus a successful first utility exchange does not establish that its service
mechanism scales. Expand the bridge, partition the renewed load, preserve another
path, replenish reserves, or hand over service to a replacement platform. Charge
each option. For separately renewable domains, the bridge need cover only the
affected service cut if all other domains remain supported; it need not cover the
whole spacecraft. That advantage disappears when a common upstream utility is
the item being replaced and its loss crosses every domain.

For a non-bufferable resource, deleting the paths unavailable during replacement
must leave enough capacity across every source-to-essential-load cut. The
max-flow/min-cut condition is necessary and sufficient only for an ideal static
single-commodity flow network with independent capacities and unconstrained routing.
Real electrical voltage, thermal temperature gradients, coupled commodities,
geometry, transients and control observability impose further constraints. Do
not treat a graph connectivity calculation as a spacecraft feasibility proof.

The bridge's supply, carrier, attachment faces, backbone, control and access route
are also possible renewal targets. If replacing one removes every support path
for a non-bufferable essential service, in-place service-preserving renewal is
impossible within that boundary. An independent external support or whole-service
handover changes the boundary and may restore feasibility. A fixed permanent
core must therefore be declared with its lifetime/obsolescence limit; it cannot
quietly disappear from a claim of generational infrastructure renewal.

## 7. What follows for the architecture

Retain enough physical opportunity to renew limiting utilities: attachment/access,
controllable support paths, attainable commissioning and bounded reserve. The
opportunity may be implemented with a temporary bridge instead of permanent
duplicate infrastructure. Compare its lifecycle cost; do not make overlap a dogma.

An accepted change must not spend a reserve or access route already required for
the next admitted obligation. “Next” is defined by the demand/service family and
horizon, not by an invented probability of limitless upgrades. If the family is
revised, the reachable-set and lifecycle claims must be revised too.

These arguments establish conditional limits and a construction. No measured
parameter box has yet been shown to satisfy the joint physical envelope. The
[measurement specification](measurement-budget.md) identifies what closes it;
the [demonstrator](demonstrator.md) can falsify a restricted implementation.
