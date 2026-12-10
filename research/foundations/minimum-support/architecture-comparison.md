# Architectures that transfer useful service through renewal

10 December 2026. Competing hypotheses under ADR-014, not released designs. The
founding mission is unchanged. [Analytical constraints](service-overlap.md) reopen
the power-cassette-first assumption without selecting a new spacecraft platform.

## Four questions for each hypothesis

The inadequacy below belongs to the specified comparator class, not to all existing
technology. Existing work already enables modular construction, reconfiguration,
service migration and calibration. No row establishes an original invention.

| Hypothesis | What the restricted alternative cannot enable | Different physical organization | What prior art already covers / remaining question | Discriminator |
|---|---|---|---|---|
| Fixed backbone with replaceable instruments | Renewal of the indispensable backbone while its unique support/reference is required | Retain backbone; allow declared downtime or complete replacement | Standard spacecraft/ORU approach; may be best when backbone life and initial headroom suffice | Same useful-output horizon and lifetime; optimized headroom and replacement cost |
| Distributed overlapping support and reference carriers | A sole removed support or unobservable handover cannot preserve the required function | Install and establish overlapping load/resource paths and spatial references before retirement; distribute carriers across actual loss domains | ARMADAS, registration and reconfigurable structures are substantial precedent; continuous specified service through renewal of the support/reference carriers remains the comparison to execute | Power/thermal/structural envelope **and** task-error bound across every withdrawal, then another useful change |
| Whole-service migration between autonomous assemblies | A payload tied to one irreplaceable attachment cannot renew that attachment in place | Duplicate the useful function temporarily, transfer workload and reference, retire the old assembly | Conventional redundancy, distributed observatories and handover; may avoid a difficult common interface | Calibrated output continuity and complete duplication burden, with equivalent demand information |
| External support or mobile servicing | An internally unsupported cut cannot be crossed | Bring independent power, mechanical support, metrology or an entire service provider | ISS jumpers/robotic servicing and external fixtures; substantial established engineering | Include travel, availability, docking/access, commissioning, failed intervention and recovery; never grant free external support |

Distribution is not intrinsically better. Whole-service migration is the strongest
baseline for escaping a common load connection; it may eliminate the rationale for
a special renewable bridge. All organizations can use conventional calibration.
The candidate contribution would be a **measured joint advantage** in support,
reference transfer and subsequent capability acquisition under the same obligations.
No gap in all relevant prior art has been proved.

## Conditional physical primitive

Investigate an active measurement service carried by replaceable structural and
resource supports. Two functional assemblies overlap temporarily; each can produce
the declared minimum useful output. References needed to cross-calibrate their
outputs are carried on separately replaceable supports. Before withdrawing a
support, the remaining observations must constrain the service-relevant quantities
and the next installation operation to their required tolerance. Acquire any new
reference while enough old geometry remains visible; then retire its predecessor.

This is **functional handover with physical overlap**, using established methods.
It does not assume a new connector, self-reproducing robot, fixed chassis, monolithic
body or free-flying swarm. The layout is decided by measured geometry, load transfer,
error and access. The ordinary migration baseline receives the same sensors,
calibration algorithm, references and operator information.

For the full 3-D point-measurement subcase, at least four independently replaceable
noncollinear-reference points are present to retain three through one withdrawal;
five are needed if one additional point loss must also be tolerated. These are
conditional counts, not a camera specification. A normal monocular camera does
not supply 3-D correspondences automatically. Shared carriers/cameras and imperfect
rigidity can invalidate the count. Do not purchase parts based on it.

## Smallest discriminating experimental sequence

The apparatus is **unbuilt and undimensioned**. A laboratory measurement workload
is a scientific instrument, not the company's mission or a new selected payload.
Before execution, freeze the measured quantity, minimum cadence, error envelope,
allowed service gaps, capabilities added, and reference truth system. An operation
counts only when its useful output meets these limits. Powered hardware alone does
not count. Truth measurements must be separated from the online information given
to every comparator; both are charged to the appropriate experimental boundary.

| Generation | Required observation | Failure that must remain reportable |
|---|---|---|
| G0 | Establish calibrated useful output and remaining support/reference margins | Initial uncertainty already exceeds the service budget |
| G1 | Add useful coverage, baseline or sensing function; cross-calibrate while old service remains | More hardware produces no valid new capability |
| G2 | Withdraw and replace a supporting structure/resource path while retaining service | Release deformation, electrical transient, thermal drift or occlusion defeats it |
| G3 | Replace the support/reference carrier used to enable G2; retain a valid next-operation estimate | Reference transfer is unobservable, biased or depends on an undisclosed fixed carrier |
| G4 | Use the renewed support/reference to make another useful change | Successful G3 did not preserve executable future work |
| Restoration | Re-establish the prior service after a rejected change where physically possible | Restored part identity fails to restore calibration or access |

Test harmful geometry, nearly collinear overlap, lost measurements, shared-carrier
loss, withheld calibration and benign failed checkout deliberately. Do not create
hazardous faults to satisfy a research narrative. Numerical injections are labeled
as such and do not substitute for physical interface/deformation evidence.

## Measurements that decide whether to build this primitive

| Unknown | Required bound or observation | Decision it can reverse |
|---|---|---|
| Useful workload and allowable interruption | Task quantity, cadence, accuracy and value of each new capability | A task invariant to the missing reference may need no added metrology |
| Access and geometry during release | Actual field of view, point correspondence, swept volume, carrier grouping, service-map sensitivity | Reject overlapping layout if accessible surviving geometry has insufficient margin |
| Mechanical transfer | Load paths, stiffness/deflection, preload, release transients, repeatability and remaining strength | Rigid-registration abstraction may be invalid; extra frame may cost more than migration |
| Electrical and thermal support | Complete return paths, switching/isolation behavior, transient demand, thermal drift and checkout energy/time | Shared-cut obstruction or commissioning burden may dominate |
| Information transfer | Valid uncertainty bounds including bias, calibration history, synchronization, sensor changes and deformation | Repeated fresh hardware may still exhaust the error budget |
| Induced failure and recovery | Exposure and operation denominators, cause, benign checkout failures, service loss, lost future access | Failure containment can be preferable to more redundant modules |
| Complete burden | Mass, volume, energy, compute, instrumentation, engineering effort, spares, external support and downtime | A fixed backbone, external servicer or whole-service replacement may dominate |

These quantities remain **unmeasured**. No illustrative values fill the gaps. A
laboratory support table, metrology camera, supplied power, human operator, software
reference and target are explicit external anchors. Renewing selected internal
carriers is not renewal of those external anchors. Their necessity and renewability
must be treated separately before extending the claim to orbital infrastructure.

The next phase must either close a source-backed joint feasibility envelope for
this primitive or reject it in favor of a conventional organization. A broader
simulator, more architecture vocabulary or an invented reliability distribution
does not resolve that decision.
