# Minimum generation demonstrator: physical design and falsification protocol

Revision 0, 10 December 2026. Proposed physical study under
[ADR-012](../../decisions/ADR-012.md), not built, purchased, energized or preregistered.
This is a source-backed topology and requirements design. Dimensions, actual units,
ratings and metrology must close the [parameter budget](measurement-budget.md)
before it becomes a released build design. No hardware access is assumed.

## The hypothesis that earns this apparatus

Within a declared demand/environment/service family, can an accessible renewable
utility arrangement support two useful functional changes and replacement or
expansion of a limiting utility while maintaining an established service, at a
lower total burden than competent conventional alternatives?

Separate two outcomes. **Physical possibility** requires the complete sequence and
service/recovery conditions to hold within the measurement uncertainty. **Advantage**
requires a positive comparison after all extra hardware, measurement, preparation,
operator, engineering and service costs are counted. The first can hold while the
second is null or negative. No novelty claim follows from either alone.

## Physical layout

Use two useful service channels, `A` and `B`, in independently retained prepared
cassettes. B supplies the protected, deadline-constrained service. A is the mutable
functional channel. Each has a heat spreader with accessible external attachment
faces and independently protected power entry paths. The cassette includes its
carrier, processing/storage hardware and local spreader; never treat a bare compute
module as a qualified live-mating interface.

The existing CPR-0 Nano/NX carrier-family comparison remains a possible first
functional change, not a purchased hardware specification. Choose the second
change from a frozen admissible family after the initial physical design is frozen:
for example, a processing-capability expansion or data-handling change whose useful
effect can be tested at the same output-quality/deadline boundary. Do not force a
storage expansion to count as higher throughput if it merely postpones a backlog.
If the measured workload has no useful second physical upgrade, retain that result.

The thermal utility consists of removable source-to-sink paths, not a notional
conductance label. A path includes actual contact faces, attachment/preload,
flexible conductor or other documented transport, and a characterized rejection
boundary. Provide room to attach a temporary path while the original is retained.
The new path may replace a degraded one or add capacity, but its support must be
established under load before the old path is irrecoverable.

The electrical utility has separately protected old/new or temporary supply paths
to the protected load. Source combining, inrush limitation, bidirectional isolation,
stored energy and fault isolation are distinct functions. Independent readout
measures the load rail and relevant currents. A ground test can use isolated,
current-limited laboratory supplies; their availability is not assumed and their
support is counted. It does not require a battery or a robot to answer the first
continuity question.

All attachment faces, fasteners, connectors and measurement points remain accessible
after each functional change. The layout must demonstrate the required tool/module
swept volumes and the ability to support the removed mass. Neither a flexible
strap nor an electrical lead provides mechanical retention. Temporary fixtures,
harnesses, instruments and access clearance count toward the comparison.

Use manual execution for the first physical discriminator, with recorded procedure
and operator time. This isolates the architecture question from an unneeded robotics
development. Automation and orbital manipulation are subsequent requirements;
manual success does not establish autonomous servicing.

## Source-to-mechanism trace

| Mechanism | Existing physical precedent/documentation | What remains to establish for this design |
|---|---|---|
| Repeated functional and support-system renewal | Hubble servicing; NASA ISAM inventory | CARTAN's specific service continuity, access and lifecycle conditions; no assumption of uninterrupted Hubble science during servicing |
| Demountable mechanical/power/data/thermal interfaces | HOTDOCK/SIROM and prior MOSAR review | Actual compatible unit, permissible loads, contact/transport behavior, wear, insertion and recovery; inventory ratings are not integration evidence |
| Flexible thermal path with removable contact blocks | NASA 2026 thermal-control chapter and its cited hardware | End-to-end conductance, preload/history, residual heat paths and structural interaction |
| Controlled power insertion | TI LM5069 Rev. G as a documented ground technology example | Actual MOSFET safe operating area, fault response, load sequencing, transient bus limits and assembled test evidence |
| Combining old/new power sources | ADI LTC4359 Rev. F as a documented ground technology example | Backfeed, reverse recovery, source sharing and full isolation. A single-device shutdown can leave the MOSFET body-diode path conducting. |

These named parts establish available engineering mechanisms, not a selected BOM
or a proposal to combine their example circuits without design analysis. No part
is assumed space-qualified. A common interface label does not make its mechanical,
thermal, electrical and data acceptance conditions interchangeable.

## Sequence and causal demand disclosure

Freeze the initial architecture and admitted future demand family before revealing
the held-out sequence. Every comparator receives the same disclosures, deadlines,
external support opportunities and total-resource accounting. Randomized order can
control learning/order effects; its sampling distribution is not a spacecraft demand
forecast. No algorithm may read unrevealed demands or hidden component truth.

| Stage | Physical/functional purpose | Evidence required before advancing |
|---|---|---|
| C0: calibrated reference | Both channels meet their baseline useful services; characterize normal and admitted disturbance envelopes | Frozen limits, output integrity/latency, resource map and metrology |
| C1: first useful change | Install/commission the first A capability while B maintains its established service | Useful gain is real at the output boundary; all transition and neighbor constraints hold |
| U1: limiting-utility change | Replace or expand an actual limiting thermal or power path, using overlap/reserve as needed | Old/temporary support during installation, new-path-only support before irreversible removal, and a measured recovery branch |
| C2: second useful change | Respond to the next disclosed demand using the renewed capacity and remaining access | Additional useful capability, with both established service obligations and next-renewal conditions preserved |
| R: restoration/return | Exercise an admitted failed-commissioning or interrupted-transfer branch | Actual return to an accepted service state; history/calibration are reassessed rather than reset by part number |

The exact order of U1 versus C2 follows the frozen demand and physical envelope;
it is not adjusted after outcomes to protect the hypothesis. If no utility is a
limiting resource, do not artificially throttle it to claim an expansion advantage.
A deliberate restriction can test a fault mechanism only when labeled as such.

At least one U1 case must replace a utility **actually supporting the protected
active service**, not only an idle spare or an already disconnected payload. This
is the discriminating condition. Overlap adds resources and may couple faults;
its complete burden and admissible fault set must be retained.

The new path is commissioned under the needed load while an old/temporary return
is still physically attainable. Disconnect/withdraw the old path only after its
removal conditions and terminal reserve conditions are established. If observations
remain ambiguous, withhold the irreversible action. Returning a command success
code or matching a part identifier is not a substitute for those observations.

## Required challenges and rejection conditions

| Challenge | What it tests | Required interpretation |
|---|---|---|
| No useful demand growth | Cost of unused evolvability | Initial headroom/no change may win; keep the result |
| Either first upgrade versus both successive demands | Difference between optional flexibility and cumulative growth | Reproduce the ECA-3 limitation with actual applicable data, not its invented numerical inputs |
| Reduced new-path capability within controlled test limits | Whether admission detects inadequate support | Reject/withhold activation; do not create hazardous damage to obtain a baseline failure |
| Missing/stale or contradictory path evidence | Decision under unresolved physical state | Preserve the protected service and record unresolved status |
| Interrupted handover or failed commissioning | Whether the reserved return is attainable in time | Count complete recovery and lost output; old support cannot be assumed after physical removal |
| Repeated installation/restoration | Contact drift, wear and evidence applicability | Remeasure where needed; previous evidence survives only under supported assumptions |
| Later module obstructs access | Whether endpoint success destroys future renewability | Reject the sequence or charge the required relocation/redesign |
| Unavailable/delayed external support | Dependence on actual delivery opportunities | Bound the guarantee; never hide an external support deficit in an idealized bridge |

No catastrophic failure by a baseline is required. A conventional temporary bridge
that meets the same conditions can tie or win. A successful safe abort establishes
recovery, not acquisition of the requested new capability. A violation of a frozen
service condition refutes that run's service-preserving claim. Unresolved metrology
does not turn into either a successful run or proof of physical impossibility.

## Measurement, comparison and stop rules

Track deadline-compliant useful output, integrity, gaps, local temperatures, heat
flow, voltages/currents, storage, actual path/retention evidence, complete procedure
time, consumed materials and operator/engineering effort. Include commissioning,
cooldown, fault handling, restoration and replenishing reserves. Neither a single
peak value nor average throughput establishes the whole service envelope.

The [measurement budget](measurement-budget.md) defines required uncertainty and
resolution. Freeze component limits, minimum useful benefit, allowed service gaps,
economic allocation and precision targets before comparison. Until actual units
and instruments support those values, this protocol is not executable. Do not
invent them to make the design appear ready.

Compare the best feasible conventional configurations from the lifecycle study.
Allow adequate initial headroom, software optimization, temporary bypasses and
overlapping whole replacement. Use paired disclosed demands; separate calibration
from held-out evaluation. Charge one-time and recurring burden explicitly. A
physical comparison can measure resources and labor without inventing market prices.
If economic coefficients remain unknown, publish the break-even surface, not a
claimed payback period.

Stop expanding the apparatus when the decisive uncertainty belongs to unmeasured
geometry, useful workload, component limits or external service access. Close that
uncertainty first. The first permitted future physical action is an instrumented
path/load characterization after apparatus and physical authority exist; none is
performed or authorized by this document alone.

## Remaining fixed dependencies

Revision 0 does not replace every supporting element. Its cassette carrier,
spreader faces, mechanical frame, source connections and instrument references
remain fixed unless explicitly included in a run. Record those dependencies and
their service/capacity limits. Do not call the entire architecture renewable after
only a strap or supply-path exchange.

The temporary bridge must support the affected established load at each generation.
The [fixed-bridge bound](physical-envelope.md) can reject a later renewal even when
the first succeeds. A stronger future study must renew a common support or the
bridge itself using an independently attainable path, or compare whole-service
handover. That extension earns additional apparatus only when the present study's
measurements show this dependency determines the architecture decision.

## Laboratory-to-space boundary

A controlled conductive sink and measured parasitic losses can test utility
handover, repeated contact, resource accounting and useful-service continuity on
the ground. It cannot validate orbital radiator area, eclipse/attitude effects,
vacuum contact behavior, radiation aging, flexible spacecraft dynamics or rendezvous.
An uncontrolled air-cooled tabletop test cannot stand in for radiative rejection.

Claims about orbital thermal growth require relevant-environment work with actual
radiative geometry, surface properties, view factors, sink/incident-flux conditions
and calibrated thermal-vacuum measurements. Spacecraft electrical, structural,
pointing, communications and logistics constraints require their own relevant
evidence. No facility access, slot, flight opportunity or measured advantage is
assumed. The laboratory is the first discriminating instrument for the founding
mission; it is not the boundary of that mission.
