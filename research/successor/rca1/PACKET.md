# RCA-1: public-reference requirements and calibration packet

6 December 2026. Status: **desk-research proposal with a bounded analytical
exercise**. [ADR-007](../../decisions/ADR-007.md) controls this block. No physical
data is admitted. This packet develops G0/G1; it does not declare either physical
gate passed. Results and commands are in [README.md](README.md).

## Reference host and proposed change

Select the Astrobee guest-science payload architecture as a concrete public
engineering reference. The proposed research scenario is replacement/reinstallation
of a civilian sensor payload with unchanged external mounting envelope but changed
mass distribution. It is a CARTAN study proposal, **not a reported NASA modification,
scheduled mission, customer engagement or promise of access**. No installed unit,
payload serial, approved requirement owner or flight configuration is identified.

Pin mechanical document `A9SP-1500-M501`, revision A, drawing initial release
29 August 2017, in NASA/TP-2017-220020. The NTRS catalog publication date is
1 August 2017; the drawing date is distinct. Pin inspected software to public
commit `bf43a42d5f89bf0679e51ab25e7a9b7800313e9c` (2 December 2025).
Neither is asserted to be the latest controlled hardware or deployed software.
The 2026 overview supplies context, not automatic applicability to that pairing.

## Source and applicability ledger

Accessed 6 December 2026. [Source receipts](sources.json) retain byte hashes;
downloaded material stays outside Git. Read scope below is deliberately narrower
than “reviewed the Astrobee system.” No external source code was executed.

| ID | Primary source and read scope | Evidence and limitation |
|---|---|---|
| P1 | [Mechanical Payload ICD](https://ntrs.nasa.gov/citations/20190034039); cover and rendered drawing sheet 1, PDF p. 5 | Identifies mounting/alignment features and alternative quick-release/captive-fastener approaches. The drawing itself requires current-revision verification before fabrication. It supplies no admitted unit-specific stiffness, retained-load or reinstallation uncertainty for this study. No fabrication values are selected here. |
| P2 | [Guest Science Interface](https://ntrs.nasa.gov/citations/20190002595), ISSR&D 2018; both pages extracted, main first page visually checked | Historical guidance describes approximately 12 × 15 × 10 cm bays, normal operation up to 1 kg of guest payload mass, and case-specific evaluation for larger payloads. These are contextual design statements, not inertia limits or current CARTAN operating permission. The presentation distinguishes quick attachment from stronger bolted attachment. |
| P3 | [Astrobee: Free-Flying Robots for the ISS](https://ntrs.nasa.gov/citations/20260001396), catalog publication 2 March 2026 | Read introduction, payload hardware §III-G and Fig. 12, control §IV-G, and selected guest-science integration stages; rendered p. 12 inspected. Documents three guest-accessible bays, swappable hardware, separated control/allocation and staged engineering/operations review. No current calibration certificate, engineering-hour baseline or available flight slot follows. Entire 46-page paper not reviewed. |
| P4 | [Pinned ISS configuration](https://github.com/nasa/astrobee/blob/bf43a42d5f89bf0679e51ab25e7a9b7800313e9c/astrobee/config/worlds/iss.config), inertia and flight-mode sections | A comment scopes default inertial values to no payloads and four batteries. A configured value is not a calibrated uncertainty interval or valid post-swap model. Mode limits are planner constraints; this review does not treat them as independently established actuator capacity. No values are imported into the constructed calculation. |
| P5 | [Pinned choreographer](https://github.com/nasa/astrobee/blob/bf43a42d5f89bf0679e51ab25e7a9b7800313e9c/mobility/choreographer/src/choreographer_nodelet.cc), initialization, inertia callback and limit checks; [service definition](https://github.com/nasa/astrobee/blob/bf43a42d5f89bf0679e51ab25e7a9b7800313e9c/communications/ff_msgs/srv/SetInertia.srv) | Existing software already accepts/publishes new inertial information. The inspected callback's success response confirms a software update, not measured physical correctness. This is not an audit of upstream validation, deployed safeguards or flight safety, and establishes no defect in the overall operational process. |
| P6 | [JCGM 100:2008](https://www.bipm.org/documents/20126/2071204/JCGM_100_2008_E.pdf), corrected 2010; §§5.1.2–5.1.6 and 5.2.1 through hosted text | Correlations and significant nonlinearities matter in uncertainty propagation. RCA-1 uses deterministic feasible sets, not a probability distribution or GUM compliance claim; standard uncertainties cannot silently become hard interval bounds. Full guide not reviewed. |
| P7 | [Guest Science Guide, IRG-FF029](https://ntrs.nasa.gov/citations/20170011683), 31 August 2017 | Located; local response exceeded the 16 MiB bound and was discarded. Earlier indexed excerpts locate the mechanical document, but no full guide reading or latest-version determination is claimed. This is not an implemented dependency. |

## Requirements and evidence roles

| Proposed requirement | Needed quantities and evidence | Present disposition |
|---|---|---|
| R1: commanded motion stays within a specified performance envelope | Identified input/output dynamics, command bounds, sensor/timebase errors, disturbance description and controller version. Absolute inertia is needed only if the decision varies within the behaviorally equivalent parameter family. | Owner's performance threshold and applicable error bounds UNKNOWN. Mathematical distinction established in MATH.md. |
| R2: an absolute actuator/shaft or interface-load requirement is met | Requirement-specific load path and capacity, physical-scale reference, external loads, structural model and margins. Whole-body torque is not automatically payload-interface torque. | Unit-specific loads/capacity and reference UNKNOWN. RCA-1's simple shaft-torque example is not an Astrobee interface analysis. |
| R3: reused evidence remains applicable after a change | Installed identity, mounting and calibration epochs, firmware/controller, thermal/battery state, input-to-force map, model discrepancy and change dependencies. | No repeated-change records admitted. Reinstalling the same item does not establish identical calibration. |
| R4: modification provides a useful capability at lower total burden | Actual payload function, baseline engineering effort, integration/calibration costs, allowed downtime and useful-effect threshold. | No customer or cost data. An inertia perturbation alone does not demonstrate new mission capability. |

Separate intended configuration, observed installed configuration, ordinary input
and motion records, reference-only metrology, derived parameter sets and requirement
decisions. Preserve units, coordinate frames, timestamps/acquisition epochs and
revision provenance. A configured inertia or successful command is not installation
confirmation. Nothing here grants motion or release authority.

## Calibration choices and strong comparators

| Route | What it can establish | Burden/failure to measure |
|---|---|---|
| B0: existing configuration/change review and ordinary procedures | Whether the existing qualified envelope already covers the change. | Actual accepted envelope and workflow are missing; do not impose unnecessary full requalification. |
| B1: conventional behavioral identification and review | Input/output requirements within a validated operating envelope. | Excitation sufficiency, nuisance dynamics, bias, disturbance coverage and review effort. |
| B2a: independently characterized mass properties/reference change | Absolute scale when change amount and gain relationship are sufficiently known. | Reference inertia uncertainty, reinstallation, alignment, gain drift, added test time and calibration applicability. |
| B2b: independent torque/force sensing or passive constraints | A different route to scale or smaller nuisance uncertainty. | Sensor/load-path errors, common causes, mass/power/integration and recurring calibration. |
| C: proposed configuration-aware evidence handling | Potential reduction in invalid reuse or manual work. | Same physical data and baseline methods; no inherent informational advantage and no new estimator selected. |

## Error-budget structure

For the illustrative reference-change calculation, define pre/post response gains
`a0, a1`, positive known inertia increment `delta`, and gain ratio `r = k1/k0`.
Numerical bounds for real hardware remain unknown. The derivation is conditional
on a rigid, isolated axis with applicable nuisance compensation.

| Term | Needed measurement/record | Treatment |
|---|---|---|
| Angular response and timebase | Encoder/IMU calibration, sampling versus arrival times, applied input history and sufficient excitation | Bound response error including bias, timing, quantization and model discrepancy; samples are not independent replications. |
| Reference increment | Mass/geometry or independent inertia measurement, assembly frame and mounting uncertainty | Preserve shared errors and parallel-axis contributions; do not substitute total mass for inertia. |
| Across-change gain ratio | Repeated calibration under relevant power, temperature, actuation and mounting conditions | Use a measured bounded relationship or leave it unknown. Hardware identity alone does not imply `r = 1`. |
| Friction, offsets and flexible modes | Baseline/reference tests in the applicable envelope | Include a justified discrepancy bound or exclude the rigid-model claim; never simply assign zero because unavailable. |
| Correlation | Shared sensor, calibration, geometry and timing dependencies | Rectangular intervals enclose all combinations only if valid bounds exist; dependent evidence may require a joint set. No independent-Gaussian assumption is made. |
| Reference adjudication | Independently supported parameter/performance range withheld from decision methods | Keep uncertain reference outcomes unresolved; never score against the same estimator's output. |

The toy calculation turns a proposed inertia requirement into a necessary
gain-repeatability target under its assumptions. This is a design allocation,
not evidence that an interface achieves the target. Close the loop by comparing
the measured cost of reaching that target against direct sensing and conventional
behavioral assessment. First determine whether the actual requirement needs scale.

## Change catalog and next evidence

Propose C0 baseline, C1 same-envelope changed distribution, C2 a further permitted
change, return to C1 and a sham reinstall. Freeze controller, mounting architecture
and calibration policy for the initial comparison. These are study labels with no
physical units or traces attached. The separate illustrative manifest tests algebra
and counterexamples; it is not this physical catalog or a four-arm benchmark.

The highest-value missing input is a **single accepted host/payload change dossier**:
current mechanical/software/installed revisions, the exact requirement and owner,
actual conventional workflow, complete ordinary logs, reference metrology and
measured calibration repeatability. No request has been sent. Until supplied,
continue only desk work whose claims remain conditional; do not declare physical
G0/G1 complete, design a flight adapter or start a hardware test.
