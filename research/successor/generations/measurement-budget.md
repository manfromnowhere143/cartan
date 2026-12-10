# Parameter, uncertainty and critical measurement budget

10 December 2026. Required input to the [physical envelope](physical-envelope.md)
and [demonstrator](demonstrator.md). Hardware is unacquired. `Unknown` below means
no applicable value is admitted; it does not mean zero or a broad guessed interval.
The ECA-3 numerical inputs remain constructed examples and are not transferred here.

## Parameter admission

Every admitted quantity needs a unit, physical boundary, applicable hardware/revision,
source or calibration, operating domain, installation/exposure history and uncertainty
description. Distinguish a supplier limit, a selected requirement, a measurement,
a fitted parameter and an illustrative assumption. A typical value is not a
guaranteed bound. Component evidence does not automatically establish assembled
system performance. Source-specific limitations are in [the ledger](sources.md).

| ID / parameter | Units | Present state | How its bound is established |
|---|---|---|---|
| P01 useful output, integrity and service deadlines | completed valid bytes/s or frames/s; s | CPR-0 defines semantics; absolute workload/deadlines unknown | Freeze corpus, quality, request sequence and per-channel acceptance before the physical comparison. |
| P02 workload-to-resource map | W, A, bytes/s, J/job | Unknown for actual cassette/settings | Measure full cassette input, transient/inrush and useful output together; include carrier, storage, conversion and cooling. |
| P03 component/assembly limits | K, V, A, N, N·m | Actual unit revisions/controlled limits unknown | Applicable manufacturer limits plus assembled-system constraints; do not substitute processor mode labels or catalogue interface ratings. |
| P04 thermal transport after installation | W/K | Unknown | Path-level calorimetry and paired temperature measurements, over relevant preload, temperature, orientation and repeated installation. |
| P05 isolated and parasitic heat transfer | W; W/K where linear approximation holds | Unknown | Measure conduction through mounts, harnesses, sensors, air and radiation; do not infer zero from removing the intended strap. |
| P06 usable thermal reserve | J with local K constraints | Unknown | Identify retained masses/heat capacities and temperature field; include gradients and the limiting local node. Removed material carries its enthalpy away. |
| P07 effective emitting geometry/environment | m², dimensionless view factors/emissivity, W/m² | Unknown for spacecraft layout | Geometry and thermal model with reciprocity/visibility; relevant-environment surface data and uncertainty over exposure. |
| P08 useful electrical reserve and handover | J, V, A, s | Unknown | Measure voltage/current trajectories through source transfer, limiting load and admitted faults; usable energy ends at a violated load limit, not at nominal battery capacity. |
| P09 electrical isolation/backfeed | V, A, J | Unknown for every actual interface path | Identify all power, data, shield, ground and stored-energy paths; independently measure the claimed boundaries. |
| P10 latency, buffering and output gaps | s, bytes | Unknown | Independent source/sink timestamps with clock-error bounds; distinguish on-time completion, delayed work, loss and incorrect output. |
| P11 preparation, commissioning and recovery duration | s | Unknown | Time complete procedures and both branches, including diagnosis, reconnect, cooldown, checkout and restoration of reserves. |
| P12 access and mechanical effects | m, rad, N, N·m, kg·m², Hz | Unknown | Dimensioned swept-volume/clearance analysis, actual retention/contact characterization and disturbance transfer to the protected channel. |
| P13 delivery and external support | s, kg, m³; supported service opportunities | No access or availability assumed | Identify a feasible logistics/service arrangement and its delay bounds. Laboratory placement time is not orbital delivery time. |
| P14 wear/degradation and evidence applicability | installation count, exposure, physical parameter bounds | Unknown | Retain every installation and environmental history; remeasure limiting properties instead of resetting them by part identity. |
| P15 lifecycle coefficients `B`, `s_i`, `L` | declared currency/time/resource vector | Unknown | Measured mass, integration and operator effort; attributable service/launch costs or dated quotations; explicit disposal and terminal state. |
| P16 instruments and sampling | K, V, A, s; bandwidth/range | No apparatus admitted | Calibration, sensor placement, timing, saturation and noise records; bandwidth adequate for the feature whose maximum/minimum is claimed. |

The Stefan–Boltzmann constant is fixed in the physical derivation. Everything else
above is a requirement for data, not a list of newly invented design numbers.
CPR-0's earlier prospective improvement targets remain historical research targets;
they are not measured values or automatic acceptance thresholds for this new sequence.

## Which measurements come first

1. **Useful-output/resource bottleneck.** If optimized existing hardware already
   meets the revealed mission needs, a physical upgrade has no demonstrated need.
   Determine the limiting resource before buying a more capable cassette or adding
   cooling. Retain this null result if it occurs.
2. **Path capacity and continuity.** Establish repeated-contact thermal transport,
   actual power transfer/backfeed, and the complete commissioning/return duration.
   If these cannot meet the conditional envelope, economic refinement cannot rescue
   that implementation.
3. **Geometry, access and protected-service effects.** Establish that an accepted
   functional change leaves the next renewal physically accessible and does not
   violate the unchanged channel's requirements.
4. **Total burden and comparison boundary.** Measure the overheads that determine
   the sign of `B + L - sum beta_i s_i`. Refine only quantities that can change the
   architecture decision or the feasibility classification.

This ordering is a causal dependency, not a probability-based expected-value score.
It can change when an already available measurement closes an earlier question.
Do not request broad data collection simply because additional sensors are possible.

## Decision resolution from measurements

For a steady conductive path, let measured transferred heat be `Q_m`, measured
temperature difference `DeltaT_m > 0`, and justified absolute error bounds be
`u_Q`, `u_T`. If `Q_m > u_Q` and `DeltaT_m > u_T`, a conservative interval is

`G_lower = (Q_m-u_Q)/(DeltaT_m+u_T)`

`G_upper = (Q_m+u_Q)/(DeltaT_m-u_T)`.

If those sign/resolution conditions do not hold, do not report a meaningful
positive conductance interval from this estimator. Common-mode temperature error,
sensor separation, time lag and drift require a joint error treatment. Obtain heat
flow by an energy balance including storage and parasitic loss, or calibrated
calorimetry; electrical heater power alone is not path heat flow.

For a simplified steady path with an allocated temperature drop `DeltaT_allow > 0`,
`G_required = Q_required,upper / DeltaT_allow`. Establish sufficient transport only
when `G_lower` exceeds the requirement with the selected physical margin. If
`G_upper < G_required` and the stated upper load is an admissible required case,
the tested path cannot guarantee that case. This does not establish failure at
every lower load. Otherwise the decision is unresolved. The allowable drop must
already deduct spreader/junction/other path drops; no double-counted margin.

For outage duration `tau`, compare lower usable reserves with upper cumulative
deficits for **each local constraint and each completion/recovery branch**. If a
record lacks the fastest electrical transient or the limiting temperature location,
it cannot close that constraint even if slower telemetry looks nominal.

For service performance, record accepted requests and correctly completed outputs
at both boundaries. A reset, delayed completion or silent error is not hidden by
averaging throughput. Demonstrated service is the set of intervals for which all
declared rate, integrity, latency and gap requirements are established within the
measurement uncertainty.

For economics, use the lifecycle surface with jointly credible coefficient bounds.
Where the comparison straddles zero, identify the coefficient and required precision
that would resolve it. An unknown market/service price is not fixed by a laboratory
thermal test; keep that conclusion conditional.

## Minimum retained record and acceptance freeze

Before a physical comparison: retain unit revisions, drawings/interfaces, calibration,
workload/corpus/code/settings, admitted demand family, limits and margins, instrument
sampling, allowed faults, branch/stop rules, comparator designs and cost boundary.
Separate design/calibration runs from held-out comparison runs. Freeze thresholds
before seeing comparison results; retain any amendment with its reason and scope.

During a run: preserve raw time series, commands, observations, useful outputs,
state estimates, missing/saturated channels, intervention, installation history,
resource flow and complete completion/abort events. An independently calibrated
measurement channel can test the model; another copy of the same inference is
not independent truth. Do not infer physical state from an acknowledgment.

After a run: retain failures, ties, ambiguous results and rejected upgrades. Report
intervals and measurement limits, not only point estimates. Select repeat counts
from the required decision precision and observed pilot variation; a convenient
round number is not a reliability argument. Without executed physical runs there
is no empirical uncertainty interval, wear life or probability of safe renewal.
