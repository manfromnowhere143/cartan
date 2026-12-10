# Physical architecture trade: formulation and ECA-3 protocol

10 December 2026. Written before implementation under [ADR-011](../decisions/ADR-011.md).
Exploratory mathematical model; all numerical design values below are constructed,
not measured spacecraft, radiator, heat-switch or Jetson properties.

## What is being optimized

For architecture `a`, initial physical/evidence history `h`, horizon `H`, external
service opportunities `O`, uncertainty family `W` and resource budget `B`, define

`R_a(h,H,O,B) = {c : there exists a causal observation-based policy pi such that,
for every compatible w in W, required path services and constraints hold, every
declared interruption admits the stipulated recovery policy, and useful capability
at least c is commissioned by H within B}`.

This is a proposed specification using existing robust control/reachability ideas,
not a new theorem or an implemented general solver. Compatible histories include
installation, exposure and evidence provenance. Policies act on observed histories,
not hidden truth. Recovery is required only for the explicitly modeled interruption
set; arbitrary destructive events cannot all be recoverable. A final capability
must persist over a stated service interval, not merely occur at an instant.

Compare capability vectors (quality, throughput, availability, latency, coverage),
resource vectors and lifecycle cost. Keep nondominated alternatives when preference
weights or demand probabilities are unknown. A thermal power envelope is only an
outer constraint on this set: `R_full` is contained in `R_thermal`, not equal to it.
No measured conversion from watts to useful imaging output is available here.

Two elementary counterexamples constrain the formulation. Duplicating names for an
identical configuration increases graph degree without adding capability. Also,
two indistinguishable worlds requiring opposite first actions can each admit a
successful plan while no common causal first action succeeds. Thus `for all w,
there exists pi_w` is weaker than `there exists pi, for all w`. A finite list of
endpoint designs or independent world-specific paths does not establish `R_a`.

The design objective is useful capability under change, not maximum options at any
cost. Include the no-change design. Closed finite stocks cannot support unbounded
positive consumption indefinitely. External material, energy, disposal and service
opportunities must enter any sustained-renewal claim.

## Conservation and physical boundaries

Within a fixed configuration, the reduced two-node thermal model is

`C_i dT_i/dt = q_i - A_i f_i(T_i) + K(T_j - T_i)`,

`f_i(T) = epsilon_i sigma (T^4 - T_space^4) - b_i`.

Temperatures are absolute kelvin, `C` J/K, `q` W, `A` m², `K` W/K, `b` absorbed
environmental W/m², and `sigma = 5.670374419e-8 W/(m² K⁴)`. `A` is effective
unobstructed emitting area with unity view to the stipulated sink; it is not panel
footprint. Conductive transfer is equal and opposite and cancels from total energy.
At separation, stored energy travels with the material; there is no temperature
reset merely because a component identifier changes.

This model neglects temperature gradients within each node, component-to-radiator
resistance, heat pipes/fluid dynamics, temperature-dependent properties, mutual
radiation, eclipse/attitude variation and deformation. Those omissions restrict
its use. For real geometry, surface view factors obey reciprocity and enclosure
constraints; adding area that sees another warm radiator does not add its ideal
deep-space rejection. External solar, albedo and planetary infrared flux must be
derived from orientation/orbit, absorptivity and exposure. The bounded `b` here
is an assumption in place of that calculation, not a measured environment.

Other simultaneous obligations remain explicit:

- Electrical storage: `dE/dt = P_generated - P_load - P_loss`; conversion losses,
  storage chemistry, transient bus voltages and inrush are separate from steady
  power balance. Dissipation `q` needs a measured or justified workload map.
- Data inventory: `dD/dt = r_produced - r_delivered`, bounded by storage and the
  mission's latency requirements. Buffering cannot replace required real-time output.
- Momentum/structure: incoming mass and momentum enter handover balance; changed
  inertia, joint stiffness and flexible modes change pointing/control feasibility.
  A thermal connector does not establish structural or electrical isolation.
- D additionally needs link availability/throughput/energy, timing, orbit/formation
  dynamics and collision/propellant budgets. No fractionated mission is simulated.

## Bounds that discriminate architectures

Let `f_star = epsilon sigma (T_max^4 - T_space^4) - b > 0` for identical boundaries.
At a steady state with both nodes at or below `T_max`, total heat necessarily obeys
`q_1 + q_2 <= A_total f_star`. No internal cross-tie can evade this bound. If
`f_star <= 0`, positive steady dissipation cannot be rejected under this ceiling.

Perfect pooling attains the bound in the ideal isothermal model. Independent
domains require `A_i >= q_i/f_star`. For two symmetric possible future demands
`(q_H,q_L)` and `(q_L,q_H)`, a fixed independent allocation must satisfy
`A_total >= 2 q_H/f_star`; equal areas attain this minimum. Ideal pooling needs
only `(q_H+q_L)/f_star`. This is a continuous allocation result, not an unfair
comparison to one arbitrarily chosen split.

For equal areas `a=A_total/2` and finite passive coupling, put the hotter node at
`T_max`. Solve the strictly increasing cold-node equation

`a f(T_c) + K(T_c - T_max) = q_L`.

Then `q_H,max = a f_star + K(T_max-T_c)`. Search total area between the pooling
lower bound and the independent upper bound to obtain the required symmetric
candidate area. This is not a proof that every finite-coupling geometry has been
globally optimized. At `K=0` and in the ideal pooled limit it recovers the bounds.

For the successive configuration `(q_H,q_H)`, every architecture again needs
`2 q_H/f_star`. Pooling's first-upgrade area saving is not retained after both loads
increase. One architecture can support a choice of either first upgrade without
supporting the cumulative sequence. Growth requires additional effective area,
lower heat, changed allowable temperature or another real heat-rejection route.

For fractionated identical-boundary units with per-unit link heat `q_link >= 0`,
the corresponding independent area floor is `2(q_H+q_link)/f_star`. This is a
restricted thermal comparison, not a whole-mission dominance theorem: changed
geometry, pointing or coverage can alter D's value and must be costed fairly for
attached alternatives as well.

## Renewal, commissioning and recovery

Common utility withdrawal with no temporary rejection gives exact hold time
`tau_shared = C_total (T_max-T_entry)/(q_idle+q_service)` in the isothermal model.
If a temporary radiator is available, its guaranteed area and environmental
conditions enter the same radiation equation. Do not force B to fail without one.

For a local withdrawal, keep the survivor's rejection path and a finite off-state
coupling `K_off`. Provided `A_survivor f_star >= q_service`, the survivor cannot
cross `T_max` while the withdrawn node is below it. That node has the conservative
comparison equation `C dT/dt <= q_idle + K_off(T_max-T)` and a guaranteed hold time

`tau_local >= (C/K_off) log(1 + K_off (T_max-T_entry)/q_idle)`.

Use its continuous limit `C deltaT/q_idle` at zero coupling. This bound deliberately
allows the survivor to be at its ceiling, so it does not depend on a favorable
nominal temperature difference. Finite leakage reduces the guaranteed window;
an off command does not prove the conductance bound. Capacity minima, entry
temperature maxima, idle heat maxima and off-conductance maxima give the stated
conservative scalar bound. A parameter grid is not its proof.

ECA-3 also integrates the actual two-node equations through a 1000 s withdrawal,
reattachment and cooldown to 300 K for commissioning; an alternative branch
reserves 200 s for return of the old path. Both branches restart from the withdrawal
endpoint, not from each other's final state. Essential surviving heat is 80 W;
the serviced node idles at 10 W. No instantaneous restoration of temperature is
allowed. Report thermal violation if it occurs before commissioning, even if later
cooling restores the endpoint. A failed new path must not be silently treated as a
successful commissioning. Nonthermal budgets remain those needed for a future
coupled design; ECA-3 does not certify them by omitting them.

## Frozen exploratory inputs and comparisons

| Quantity | Nominal | Sensitivity/uncertainty |
|---|---:|---|
| Node ceiling / entry / ready | 320 / 300 / 300 K | Entry up to 305 K in hold-bound sensitivity |
| Sink | 3 K | Stipulated constant boundary |
| Emissivity | 0.85 | 0.75, 0.85, 0.95; robust endpoint uses 0.75 |
| Absorbed flux | 100 W/m² | 60, 100, 140; robust endpoint uses 140 |
| Future heat demands | (80,80), (160,80), (80,160), (160,160) W | No useful-throughput interpretation assigned |
| On conductance | 0, 1, 2, 5, 10 W/K, ideal pooled limit | Design variables, not available parts |
| Off conductance | 0.02 W/K | 0, 0.02, 0.2, 2; not assumed equal to on value |
| Node capacity | 2000 J/K | 1600–2400 in conservative hold bound |
| Renewal heat | (10,80) W | Idle maximum 12 W in conservative bound |
| Transient total area | 0.6 and 0.8 m² | Equal split for domain cases |
| Shared bypass area | 0, 0.15, 0.3 m² | Available only during withdrawal; adds real hardware/access cost |
| Fractionated link heat | 0, 5, 20 W per unit | All other bus burdens unresolved |

Future states are workload states in this reduced model, not physical hardware
upgrade dossiers. A nominal useful service is stipulated to require the 80 W
surviving load. Preparation establishes 300 K entry by assumption; its duration,
energy and lost output are **not** computed, so reported renewal durations begin
at withdrawal and cannot be called full lifecycle disruption.

The robust equilibrium area bound uses the lowest emissivity and highest absorbed
flux. Radiation rejection increases with emissivity for `T > T_space` and decreases
with flux. The shared minimum and independent minimum therefore admit continuous
box bounds. Coupled-case numerical sensitivity alone is not promoted into a
validated spacecraft uncertainty enclosure.

## Overhead and Pareto interpretation

Account for `M = mu_A A + M_transport + M_switch + M_structure + M_power +
M_sensing + M_data + M_access + M_replacement/logistics`. The terms include pumps,
fluid inventory, harnesses, shielding, deployment and control infrastructure where
applicable. Lifecycle cost includes development/qualification, launched mass and
volume, service visits, operations, downtime/lost output, failure/recovery and
disposal. Financing, service prices and event probabilities are presently unknown.

For a tie against independent domains, an area saving `deltaA` buys at most
`mu_A deltaA` of extra dry mass before other differences. A stricter economic
comparison requires the full cost difference, not this necessary mass condition.
For a shared bypass, price its area, transport, deployment, stored resources and
visit availability. For initial headroom, price its mass and idle/lifecycle costs;
for whole replacement, price the replacement and overlap service. Do not set any
unknown term to zero or choose fictitious market prices to manufacture a winner.

The numerical Pareto output is explicitly a **partial design frontier** in area
and required on-conductance at fixed first-upgrade load; each nondominated point
buys area by demanding more transfer. It is not a full spacecraft mass/cost frontier.
The second-upgrade bound and renewal window are reported alongside it. If unknown
overheads can reverse the ranking, the final architecture preference is conditional.

## Verification and falsification criteria

- Analytic balance and scalar monotone solve residual below 1e-7 W; separate
  two-variable Newton equilibrium temperatures within 1e-6 K on declared cases.
- RK4 integration at 2/1 s plus independent Heun integration at 0.25 s agree within
  0.02 K on selected transients; halving-step error is recorded, not called a
  rigorous interval proof. Root-search resolution is reported separately.
- Conductive terms cancel; insulated-node energy matches the exact linear result;
  equal-load solution is independent of coupling; nonpositive rejection is rejected.
- Preserve loss of first-upgrade gain at the second upgrade, failure under adverse
  radiative boundaries, and conventional shared-bypass successes. No catastrophic
  baseline failure is required for the candidate to be worth investigating.
- Run twice and compare retained deterministic output. Independent algorithms are
  written in this same session; this is reproducible numerical verification, not
  independent external review or physical validation.

Reject implementation errors before interpreting results. Retain unsuccessful
checks and corrections. Do not expand the finite model into a whole-architecture
ranking, new formal-methods platform or physical release claim.
