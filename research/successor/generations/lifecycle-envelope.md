# Lifecycle comparison without invented economics

10 December 2026. Analytical frontier under [ADR-012](../../decisions/ADR-012.md).
No currency prices, event probabilities, demand forecasts, discount rate, failure
rates or payback claim are supplied without evidence. A symbolic boundary is a
decision requirement, not a calibrated business case.

## Equal mission, information and accounting

For each architecture `a`, compare feasible design/policy pairs `(d,pi)` against the
same demand family `Omega`, useful-output quality/deadlines, service horizon,
environment and external resource opportunities. `pi` is causal. At each revealed
demand, the competing policies receive the same information at the same time.
No competitor may be forced to use a deliberately weak fixed procedure.

| Alternative | Optimization it is allowed | Costs and limits that remain charged |
|---|---|---|
| Existing platform/software | Software, operating modes, compression/processing, scheduling and useful-output allocation within the same quality/deadline rules | Engineering, power/heat, data, integration and any lost service |
| Initial headroom | Size the original power, thermal, compute, data and structure against the same future family | Initial mass/volume, development, exposure, idle burden and stranded capacity |
| Staged deployment | Add independent capacity when demand becomes observable | Delivery time, orbit/integration, support infrastructure and interim service |
| Whole-host replacement | Use current technology and overlap old/new service where physically possible | Full replacement, launch/delivery, commissioning, service handover and disposal |
| Shared renewable utility | Segment, temporarily bridge or overlap a common resource | Common dependencies, temporary hardware, deployment/access and service visit |
| Renewable domains | Isolate or renew local support; add sharing only where justified | Duplicate/stranded resources, contact wear, sensing, controls and qualification |
| Fractionated service | Exploit independent geometry, pointing, coverage and replacement | Separate buses, links, timing, navigation, propulsion, disposal and operations |

All alternatives may use external servicing when the same physical opportunity
exists and its full attributable cost is charged. A module delivered to orbit is
not automatically delivered to an accessible, commissioned host interface.

For a demand history, write cost as

`J = C_initial + sum_i beta_i (C_hardware,i + C_delivery,i + C_service,i +
C_engineering,i + C_recovery,i) + C_operations + C_lost_output - beta_H V_terminal`.

`beta_i` is a declared nonnegative discount factor, if used; `V_terminal` is an evidenced
residual/disposal value, not assumed salvage. Lost output is priced only if its
value is supported; otherwise retain it as a separate physical quantity.
Violating an essential service requirement is inadmissibility, not a cheap finite
penalty that an optimizer may elect to pay. Uncertain reliability stays bounded or
unresolved without inventing a failure distribution.

Launch/delivery cost is a function of mass, volume, destination, timing, integration
and contract. Do not silently approximate it as a universal dollar-per-kilogram
rate. Include the servicer, bridge, temporary power/cooling, checkout, metrology,
operator time, consumables, qualification and disposal at the chosen allocation
boundary. A shared third-party asset requires an explicit cost allocation; it is
not free because CARTAN does not own it.

## Exact break-even surface

Compare evolution `E` with a feasible optimized comparator `j` on the same history.
Let `B = C_initial,E - C_initial,j`. Let `s_i` be comparator event cost minus E's
event cost after applying the identical accounting boundary. Let
`L = (C_operations,E - C_operations,j) + (C_lost_output,E - C_lost_output,j)
     - beta_H (V_terminal,E - V_terminal,j)`.

Then the exact accounting identity is

`Delta J_Ej = B + L - sum_i beta_i s_i`.

The break-even surface is `B + L = sum_i beta_i s_i`; E is cheaper on the side
with greater discounted savings, provided both options meet the service envelope.
This surface is the lifecycle frontier deliverable at the present evidence level.
Its coefficients are measurement/quotation requirements, not filled-in estimates.

For the restricted case of equal undiscounted net savings `s > 0` per change
and `B+L` held fixed as the event count varies,
`Delta J = B + L - n s`. If `B+L >= 0`, strict savings begin at
`n_min = floor((B+L)/s) + 1`. At equality the result is a tie. If `s <= 0` and
`B+L >= 0`, additional changes do not repay the premium. Constant savings are not
assumed for the actual spacecraft: later utility growth, degradation and service
complexity can make `s_i` smaller or negative.

With regular event spacing and per-event discount factor `0 < q < 1`, constant
event savings yield

`sum_(i=1..n) q^i s = s q (1-q^n)/(1-q)`.

Holding `B+L` fixed again, if `B+L >= s q/(1-q)` with `s > 0`, no finite number of such events
provides strict payback. This follows from the geometric-series upper bound.
It is a conditional analytic limit, not a selected discount rate or prediction
that infinitely many service events are physically possible.

## Robust preference, uncertainty and no-change counterexample

If the design family includes no growth event, positive initial evolvability cost
and no compensating operating or terminal benefit, the evolving design loses that
scenario. Therefore it cannot claim uniform economic superiority over initial
headroom or replacement merely because some future changes are valuable.

For bounded credible parameter set `Theta`, a robust cost advantage against `j`
requires `sup_(theta in Theta) Delta J_Ej(theta) < 0`, as well as physical
admissibility for the same scenarios. If even the infimum is positive, E loses
throughout the set. If the interval straddles zero, preference is unresolved.
Retain parameter correlations; shared launch/energy prices must not be assigned
contradictory values for opposing architectures to manufacture an advantage.

For rectangular independent coefficient bounds and fixed discount factors, a conservative sufficient condition is
`B_upper + L_upper < sum_i beta_i s_i,lower`. A failed sufficient inequality does
not prove E loses. Correlations or nonrectangular constraints require the joint
optimization. Measuring a parameter is consequential if it can move the feasible
comparison across this boundary. Without a justified probability model, do not
call that an expected value of information.

Optimize designs/policies before comparing families. A possible decision rule is
`inf_(d,pi causal) sup_(omega in Omega) J_a(d,pi,omega)`, but minimax is a selected
attitude to uncertainty, not an objective law. Where prices/preferences are unknown,
retain a Pareto set over mass, useful output, disruption, recovery and engineering
burden. A hindsight-optimal route may serve as an explicitly labeled lower bound;
it must not be presented as an executable non-clairvoyant comparator.

## Frontier sensitivities and the required data

| Quantity | Effect on the comparison | Required evidence |
|---|---|---|
| Initial interface/reserve premium `B` | Raises the event savings needed for payback | Measured mass/volume, parts and engineering effort at equal useful service |
| Event savings `s_i` | Positive values help E; negative later renewals can erase earlier gains | Complete visit, delivery, checkout, recovery and replacement accounts |
| Time to commission | Can violate physical/service feasibility before cost matters | Measured preparation/transfer/readiness plus supported delivery opportunity |
| Demand sequence | Determines whether optional capability is used and when | Admitted family and disclosed sequence; no mission probability inferred from test randomization |
| Old-platform degradation | Can favor replacement even when modules are renewable | Applicable exposure, repeated-installation and host condition evidence |
| Shared bridge/servicer utilization | Changes attributable cost and availability | Supported schedule, capacity and allocation; no free infinite availability |
| Terminal state | Can preserve or consume remaining capability and disposal obligations | Explicit end state and feasible future/recovery obligations |

ECA-3's partial area/conductance frontier is not substituted for this lifecycle
surface. The former is a physical constraint calculation; neither one supplies
the missing economic coefficients. A full cost ranking remains unresolved.
