# Physical renewal: formulations, bounds and a discriminating calculation

10 December 2026. Specification written before ECA-2 execution; exploratory
parameters and analytical witnesses, not preregistration or physical evidence.
Decision: [ADR-010](../decisions/ADR-010.md). Final numerical outcomes belong in
[ECA-2](eca2/README.md), separate from this specification.

## Define evolution without hiding its constraints

Use `z=(c,x,h,B,e,r)` where `c` includes physical/functional topology and governing
model identity; `x` is continuous physical/resource state; `h` is installation,
exposure and degradation history; `B` is a compatible model/state set; `e` is the
available evidence; and `r` is the current authorized requirement set. External
resource flows and service opportunities are inputs, not invisible parts of `B`.
Different configurations may have state spaces of different dimension. A change
therefore needs a state-transfer relation, not necessarily a square reset matrix.

Between changes, use physical dynamics `xdot=f_c(x,u,w;theta)`. At a change, use
`(x+,h+) in J_a(x-,h-,w)` with observed identity and applicable guards. If thermal
masses join, the transfer must account for their incoming enthalpy; if a body
detaches, momentum and removed mass cannot disappear from the accounting.
Transport evidence as in ADR-009, with invalidation when a model's domain changes.

For a required service set `K`, a robust predecessor of a recovery/operating set
`V` consists of states from which an admissible **causal** policy keeps the full
trajectory in `K` and reaches `V` for all disturbances/models in the declared
set. This is a specification, not a claim to have computed a spacecraft viability
kernel. An endpoint graph is a projection of this richer problem; an edge needs
duration, resource, information and recovery evidence.

Three meanings of continued evolution must be separated: repeated maintenance
preserving capability; successive useful capabilities within finite envelopes;
and renewal/expansion of those envelopes. They need different success measures.
A closed consumable stock `b0`, minimum retained stock `bmin`, and per-change
irreversible consumption at least `delta>0` allow at most
`floor((b0-bmin)/delta)` changes. This elementary bound does not apply unchanged
when replenishment occurs or no positive lower consumption bound exists.
Solar input is an external energy flow, not a finite battery stock. Unbounded
time, unbounded capability and survival of the original hardware are different
propositions; none follows from modularity.

## Conservation before a solver

For a thermal node with constant heat capacity `C_i`, a representative balance is

\[
C_i\dot T_i=Q_i+Q_{ext,i}-\sum_j K_{ij}(T_i-T_j)-Q_{rad,i}(T,\text{geometry}).
\]

For an isolated gray surface to an effective environment, a simplified radiative
term is `epsilon sigma A (T_i^4-T_env^4)`; interacting surfaces need view factors,
reflection and enclosure balances. Use absolute kelvin in radiation. A fixed
conductance to a fixed sink is a reduced model, not the vacuum environment.
Electrical reserve obeys a separate balance with conversion losses and power
limits; buffer inventory obeys arrival minus completed departure. Heat dissipation
is not universally equal to electrical input, and bytes processed are not
necessarily useful bytes delivered.

Two useful limiting results prevent unnecessary machinery:

- For a fixed-capacitance passive linear thermal network `C xdot=-K_s x` with
  symmetric `K_s >= kappa I > 0` in every mode, the same quadratic functional
  `V=x^T C x/2` gives `Vdot=-x^T K_s x`. It establishes uniform decay under
  arbitrary switching in this restricted homogeneous model. `V` is a weighted
  norm, not physical thermal energy. Changed capacities, introduced heat,
  disconnected sinks, state transfers and nonlinear radiation require additional
  analysis. Do not invoke generic switched-system instability where physical
  structure already supplies a simpler result.
- With finite storage, a persistent positive average deficit in energy or data
  service eventually exhausts the reserve or fills the buffer. A bigger battery
  or buffer delays that outcome; it does not correct the long-term imbalance.
  Reconfiguration must change the balance or the required service, or replenish
  the relevant resource.

## A concrete service operation

During renewal of a heat-return utility, keep an essential service dissipating
`Q` watts while payload processing is paused. Let `theta` be a lumped base
temperature above a fixed sink, `C` its heat capacity, and `G` the available
return conductance in that mode:

\[
C\dot\theta=Q-G\theta.
\]

For constant parameters over duration `d`,

\[
\theta(d)=\begin{cases}
\theta_0+Qd/C,&G=0,\\
Q/G+(\theta_0-Q/G)e^{-Gd/C},&G>0.
\end{cases}
\]

The trajectory is monotone toward its equilibrium, so the maximum is the larger
of its initial and final temperatures. At `G=0`, a ceiling `L` permits
`d_th=C(L-theta0)/Q` for positive `Q` and an initially admissible state. At `G>0`,
if `Q/G<=L` the upper thermal limit alone imposes no finite duration; otherwise
`d_th=(C/G) log((Q/G-theta0)/(Q/G-L))`. Infinite thermal duration does not mean
infinite service duration. With positive net electrical deficit `p` and data
arrival `a`, additional bounds are `d_E=E_available/p` and `d_B=B_free/a`.
Zero/nonpositive deficits require their own cases, not division by zero.

Restore a utility before enabling the higher load. A new payload can require a
lower allowable base temperature because of its private heat-path rise. If the
idle equilibrium `Q/G_new` is below the commissioning threshold `L_ready` and
the entry temperature exceeds it, the required idle cooldown is

\[
d_{cool}=\frac{C}{G_{new}}\log\frac{\theta_{entry}-Q/G_{new}}{L_{ready}-Q/G_{new}}.
\]

Charge preparation and cooldown against energy, buffer and interruption budgets.
Keeping the old return connected during preparation may cool the base; after the
break, a specified abort return must remain available. A conditional abort
calculation is not proof a connector can be reattached or an old unit will work.

## Bounded uncertainty without probability invention

For nonnegative temperature offsets, independent interval bounds define an outer
uncertainty set. A pointwise upper derivative is

`max_C (Q_upper - G_lower theta)/C`.

Choose `C_lower` when the numerator is nonnegative and `C_upper` when it is
negative. Starting from `theta0_upper`, this scalar comparison system bounds
all constant-parameter trajectories in the box. It stays on one side of its
own equilibrium, so its closed-form propagation is immediate. Compose these
upper bounds at each mode boundary. This may be conservative because the
bounding path can use different capacity extremes across modes, whereas an
actual unit may have constant capacity. It is an enclosure, not a claim that
those artificial capacity changes are physically realizable.

Use lower available reserves, upper deficits/arrival and lower conductances.
Distinguish supported bounds, bounds that do not establish support, and actual
singleton-model violations. Parameter boxes require calibration before physical
use. A continuous comparison argument establishes the enclosure; a grid checks
the implementation and illustrates sensitivity, not its universal validity.

## ECA-2 executable specification and trade criteria

Nominal constructed inputs: `C=100 J/K`, `Q=2 W`, initial offset `9.5 K`, service
ceiling `10 K`, commissioning ceiling `8 K`, old/new return `1 W/K`; exchange
duration `60 s`; abort reconnection allowance `20 s`. During all paused phases,
electrical deficit is `1 W`, usable reserve `120 J`, ingress `1 data-unit/s`,
free buffer `80 data-units`. These are illustrative, not a Jetson/flight budget.

Compare break/reconnect (`G=0`), temporary returns `G=0.2,0.4,0.8 W/K`, and retaining
the old `1 W/K` path until handover. For each, use ordinary preparation sufficient
to survive the exchange **plus** abort allowance, then separately evaluate:
completion with cooldown to 8 K, and worst stipulated abort with the old 10 K
readiness condition. Total paused duration must fit both resource budgets for
both branches. Do not add abort and successful cooldown as if both must occur;
do reserve each alternative branch before committing to the transition.

Uncertain inputs: `C in [80,120]`, `Q in [1.5,2.5]`, initial offset `[9.2,9.8]`;
temporary return in `[0.8,1.2]` times its nominal value. Old/new return remains
exactly 1 in this constructed comparison. Other uncertainty sources are not
silently represented by this box. Repeat with usable energy reserve `20 J` to
test a nonthermal bottleneck. Explore buffer budgets `60,80,100,140` and exchange
durations `20,40,60,80 s` without treating the grid as reliability evidence.

Metrics: completion/abort envelope established or not, preparation/cooldown,
worst paused time, peak temperature, consumed reserve and buffer occupancy.
Report conductance demand as a physical design requirement; do not assign mass
or monetary price to it without hardware evidence. Retain Pareto alternatives
in added infrastructure versus interruption rather than inventing a cost winner.
These comparisons establish no useful-output gain from the new payload.

Checks before accepting results: analytic propagation versus a separately written
RK4 integrator; heat balance including an insulated constant heater; monotonic
extrema and zero-load limits; continuous-box upper enclosure against sampled
parameters; abort reserve and commissioning included; an energy bottleneck cannot
be fixed by unlimited thermal conductance; two identical final outputs.

The [source review](renewal-sources-2026-12-10.md) records a printed discretization
inconsistency found by the insulated-heater check. Use the conservation-derived
equations here, not an unexamined copied numerical update. No controller or flight
simulator is implemented. Physical identification, spatial gradients, variable
radiation, electrical transients, mechanics and independent review remain needed
before using this model to decide a real upgrade.

## Post-calculation interpretation: a requirement, not a preferred part

The executed comparison motivates a direct interface requirement. If preparation
takes `p`, exchange takes `d`, and the total allowable pause is `D`, commissioning
has at most `s=D-p-d` seconds. For `s>=0` and `Q/G_new<L_ready`, successful idle
cooldown is equivalent in the singleton model to

\[
\theta_{exchange}\le Q/G_{new}+
(L_{ready}-Q/G_{new})\exp(G_{new}s/C).
\]

This inequality and the separate abort envelope constrain the required service
conductance. Neither fixes a universal conductance value. The uncertain calculation
uses the derived upper propagation and slow cooldown bound instead. A real design
also needs positive resource margins and physically justified parameter bounds.

The nominal ordinary procedure is not weakened by omitting arbitrary additional
precooling. In the specific family studied (`G_old=G_new=g0`, constant `Q,C`,
`theta0>Q/g0`, `0<=G_service<=g0`), write `q0=Q/g0`, `tau=C/g0` and
`theta_exchange-q0=A+B exp(-p/tau)`, where `A>=0` and `B>=0`. For positive service
conductance, `A=(Q/G_service-q0)(1-exp(-G_service d/C))`; at zero conductance,
`A=Qd/C`. During a positive final cooldown,

`d(completion time)/dp = A/(A+B exp(-p/tau)) >= 0`.

Once no final cooldown is needed, that derivative is one. Abort time also increases
with `p`. Thus the minimum preparation satisfying the abort constraint minimizes
both branch times within this nominal procedure family. This does not optimize
workload scheduling, partial operation, uncertain-model policies or every possible
service sequence. Those alternatives remain legitimate conventional comparators.
