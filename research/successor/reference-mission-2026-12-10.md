# CPR-0: selected mission and first discriminating study

10 December 2026. Research design revision **CPR-0 / 0.1**, selected by the CARTAN
research lead under Daniel's explicit delegation. Governing decision:
[ADR-008](../decisions/ADR-008.md). Status: **reference design selected; hardware
unacquired; study unexecuted; not preregistered**.

## 1. Selection, owner and scope

**Mission reference:** a persistent, uncrewed civilian instrument host in low
Earth orbit, whose processing capability can be upgraded while its optical instrument,
communications and spacecraft core remain in service. The initial product
hypothesis is a replaceable processing cassette and the means to establish the
effect of a permitted change. Owning the whole orbital platform is a later option.

**Requirement authority:** CARTAN's internal reference program, under Daniel's
delegation; requirements below are selected research objectives. There is no
external customer's acceptance. The lead can choose and revise the reference
without asking Daniel to identify a host. An actual unit's serial/revision and
physical limits must still be measured or documented rather than invented.

**First ground host:** a two-payload carrier design. One replaceable computing
cassette shares defined electrical supply, thermal rejection and data resources
with a second, unchanged instrument-workload channel. This host represents the
coupling relevant to the study; it does not reproduce orbit, launch or vacuum.
The processing cassette includes its carrier, processor, storage and heat spreader.
The service boundary is the whole cassette, not insertion of a bare processor
board by a robot.

**Selected electronics reference:** two prepared cassette variants using the
NVIDIA P3768-0000 reference carrier design: an Orin Nano 8 GB production module
P3767-0003 and an Orin NX 16 GB production module P3767-0000. The published
[r36.5 compatibility table](https://docs.nvidia.com/jetson/archives/r36.5/DeveloperGuide/IN/QuickStart.html)
lists both combinations. This selects identifiable components for design; it does
not identify a purchased board revision or flight hardware. No supplier stock,
price, performance or availability was promised.

Choose this pair because a common documented carrier family permits a meaningful
functional upgrade without simultaneously inventing the computing interface.
Selecting the newest processor is not the research contribution. Device-specific
images, power modes, storage and cooling must be pinned for the actual study.
Use r36.5 as the inspected compatibility reference, not a claim that it is the
latest software or an instruction to install it on Daniel's Mac.

## 2. Useful function and competing routes

The reference task is **processing and losslessly compressing instrument imagery
before downlink**. Useful output is correctly processed input data completed by
its deadline, with lossless round-trip integrity and an explicit downstream data
budget. Operations per second and model size alone are not success metrics.

First establish whether processing is actually the limiting resource for the
selected camera stream and contact schedule. If the existing cassette already
meets the requirement, a faster module is not necessary for this mission. If
downlink or sensing dominates, change the mission requirement or reject this
upgrade; do not force the bottleneck into compute after seeing results.

Keep workload semantics and output-quality checks fixed across hardware. Allow
both devices competent optimization under equal engineering time, then freeze
the workload, code, library/compiler versions, settings, input corpus and outputs
before validation. A matched test uses identical workloads; an additional test may
ask which new workload fits the enlarged envelope. These answer different questions.
The [design screen](design-screen-2026-12-10.md) selects CCSDS-123 issue-2
lossless semantics for the initial calibration workload. Code, corpus and
performance remain unestablished. That screen rejects a compression-only
replacement product: an existing onboard accelerator can be reprogrammed.
The reference mission is selected; commercial necessity of a physical upgrade
remains a hypothesis.

The commercial comparison includes these legitimate routes:

- Retain the present hardware and improve software/settings.
- Reprogram an existing accelerator or provide sufficient hardware headroom at launch.
- Use a conventional prepared replacement and ordinary change review.
- Use the candidate physical/evidence design.
- Replace the entire host, or procure a different hosted service, for the same
  useful output and availability.

NVIDIA documents software-only Super-mode improvements and additional power and
thermal demands. Include the applicable software route before crediting a hardware
swap. [Vendor FAQ](https://developer.nvidia.com/embedded/faq). No high-power mode
is approved here. A nominal processor power mode is not total cassette demand.

## 3. Chosen objectives and still-open physical limits

These are **prospective internal design targets**, chosen now to make the research
discriminating. They are not observed performance or a market-derived business case.

| ID | Selected objective | Evidence/qualification needed |
|---|---|---|
| R-FUNCTION | Target at least 2× deadline-compliant useful throughput versus the optimized original cassette, at identical output quality, within a declared host resource allocation | Pilot measures the actual limiting resource; held-out workload then tests the frozen target. A miss is retained. |
| R-NEIGHBOR | The unchanged channel continues to meet its original throughput, integrity and latency requirements after commissioning | Establish its absolute requirements before test; do not replace them with “no crash.” Planned service interruption is counted separately. |
| R-BURDEN | Target at least 30% lower incremental engineering labor than competent conventional review; upfront premium must pay back within five permitted changes | Internal investment screen, not customer acceptance. Report sensitivity to change count and include preparation/calibration/contract repair. |
| R-DECISION | No held-out false acceptance is tolerated as a success result; unresolved and invalid cases are reported separately | This is a study go/no-go rule, not a claimed zero-risk rate. Confidence requires representative trials and justified dependence assumptions. |
| R-RESOURCES | Each accepted operating mode meets its power, electrical transient, temperature, bandwidth and timing allocations | Numeric physical limits require the selected controlled component documents, fixture design and uncertainty budget. Unknown today; no operation authorized by these targets. |
| R-REUSE | Every reused evidence item names why the change does not invalidate its scope | Verify installed state, history and common dependencies. A matching module ID alone is insufficient. |

Targets cannot be relaxed after seeing validation outcomes. A later revision can
change them before a new evaluation, with the reason and old result preserved.
Neither twofold throughput nor 30% less labor alone establishes the combined thesis.

## 4. Experimental factor and fair baselines

**Selected physical factor to investigate:** a dedicated, characterized heat return
from each cassette to the host rejection boundary, compared with an ordinary
shared baseplate design. The hypothesis is that it reduces uncertain cross-heating
enough to reuse unchanged-channel evidence. The treatment includes the complete
heat-path assembly; any altered preload, geometry or sensor placement is recorded.
The conventional design must be properly engineered, not intentionally overheated.

Dedicated returns do not eliminate the shared radiator or sink. Measure the
cross-response from changed-port dissipation to unchanged-port temperature under
specified boundary conditions; count the remaining shared rejection limit globally.
If that common limit dominates, H1 may provide no useful reduction in assessment
work. This is a central falsifier, not a defect to hide by holding the sink ideal.

This is established thermal engineering used to test a new application hypothesis,
not a claim to invent thermal isolation. A separate-radiator design may lose on
mass or volume. The powered, transient system still has global limits even if this
thermal factor helps. No machining drawing or hardware performance bound exists yet.

| Hardware | Conventional assessment | Candidate incremental assessment |
|---|---|---|
| H0: ordinary shared thermal design | A: engineer uses measured models, legitimate margins and similarity evidence | B: candidate receives the same measurements, limits and calibration |
| H1: characterized dedicated returns | C: engineer receives all H1 measurements and specifications | D: candidate receives exactly the same H1 information |

B0 includes operating limits and normal commissioning procedures. B1 is competent
engineer review, including heritage reuse. B2 includes simpler additional sensing
and passive improvements. H1 is itself a possible B2 winner. Do not call `D < A`
an algorithm benefit. Compare `B−A`, `C−A`, `D−C` and interaction `D−C−B+A` on a
declared burden scale. If C explains the gain, develop the physical solution.

Initially use frozen workloads, commissioning sequence and paired recordings.
If the candidate later chooses its measurements adaptively, compare prospective
policies with equal test-time authority. A replay of one policy's recording is
not the counterfactual outcome of another policy.

## 5. Measurements, applicability and independent adjudication

| Obligation | Ordinary information | Independent reference / principal uncertainty |
|---|---|---|
| Identity and history | Manifest, observable module/firmware identity, installation record | Independent inspection/readback; stale or mismatched records remain unresolved |
| Power and bus effects | Time-aligned port voltage/current and commanded mode | Calibrated external logger, applied-input timing; common supply/clock errors assessed |
| Heat transfer | Cassette, interface and neighbor temperatures; workload and boundary history | Independent calibrated temperature channels and heat-balance characterization; contact resistance and sensor placement dominate possible discrepancy |
| Useful output and timing | Completed products, queue/deadline logs, mode/throttling history | Independent input/output integrity and timing capture; include drops, restarts and missing records |
| Reuse validity | Model residuals and change dependencies | Withheld installations/days; adjudication includes a gray zone from reference uncertainty |

Map every signal to its physical location and acquisition time. Device-reported
temperature need not bound every component's junction temperature. A sensor pair
sharing calibration, placement or software is not automatically independent.
Thermal steady state cannot adjudicate transient limits, and an air-cooled test
cannot establish vacuum heat rejection. Never use the same fitted model as both
the decision method and physical truth.

The error budget must allocate instrument uncertainty, spatial gradients, lag,
timing, contact/reinstallation variation, environmental boundary variation and
model discrepancy. Use justified sets or distributions with their scope stated.
Missing error bounds cannot be filled with attractive percentages. ADR-008's
thermal equations identify the measurement question; they are not calibration.

## 6. Change catalog and stopping rules

Proposed development sequence: original cassette → upgraded cassette → original
reinstalled → upgraded reinstalled, plus unchanged and sham-handling controls.
Include software-only changes and an out-of-envelope request. Freeze a separate
held-out order and installations after the pilot; counterbalance architecture,
unit and day to address wear and thermal history. Repeated samples within an
installation are not independent trials. Physical sample size follows pilot
variation and the decision/error objectives, not a decorative round number.

Study stale identity, missing observations, exhausted shared budgets, degraded
contact and history-dependent reuse first as analytical/software cases. Do not
introduce physical faults without the later qualified fixture envelope. Report
every attempted installation, abort and exclusion. “Commissioning rejected the
upgrade correctly” and “the upgrade produced useful output” are distinct results.

Stop or redirect if:

- Software alone meets the useful requirement at lower total cost.
- Reprogrammable acceleration or initial headroom makes the physical change unnecessary.
- The unchanged channel cannot retain its requirements within reasonable resources.
- Ordinary design/assessment matches the candidate after all preparation is counted.
- Better passive hardware alone explains the improvement.
- Physical uncertainty prevents useful decisions, or model error exceeds the
  assigned margin under withheld conditions.
- Whole-host replacement dominates the feasible upgrade over the intended change
  cadence, availability and useful lifetime.

## 7. Work completed and next bounded engineering action

Completed: mission selection, named electronics reference, internal requirement
ownership, functional benefit target, physical factor, comparators, observation
roles, algebraic coupling obligation and falsifiers. No physical result or
economic advantage has been obtained. Astrobee remains a public reference.

The next bounded work is a **CPR-0 design closure packet**, owned by this lane:
select/review the workload artifacts; read controlled electrical/thermal module
documents; specify the two thermal assemblies and port measurements; close the
resource/error budget or document why it cannot close; estimate both architectures'
complete burden. Keep this a desk design before procurement. The initial scope is
two payloads and two cassette variants, no custom robot, new connector, training
run, spacecraft simulator or cloud service.

Only then prepare the contained physical pilot with qualified fixture review and
applicable limits. That requirement comes from the assigned research prompt, not
an extra permission request for ordinary research. There is no reason to ask
Daniel again which mission to choose. External acceptance and measurements remain
facts to obtain, not an unresolved choice delegated back to him.
