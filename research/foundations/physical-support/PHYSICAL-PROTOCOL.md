# Physical operation, complete burden and decisive experiment

10 December 2026 · proposed only. No apparatus purchased, assembled or operated.

## Geometry and actual competing mechanisms

![Dimensioned organization, separate from fabrication or collision qualification](geometry.svg)

The drawing reserves a 350 mm front extraction opening and a side corridor for
the helper. A 100 mm free thermal span with 30 mm end-clamp allowances gives a
160 mm envelope, 150 mm wide, with a 10 mm maximum sheet stack. The 500 mm
mechanical span represents an inaccessible nearby structural attachment. These
are explicit restrictions on this comparison, not inevitable spacecraft dimensions.
The alternate cold port must actually reach an independent heat-rejection path
around the carrier. A label saying “cold port” cannot establish that path.

The fixed comparator uses four 100 mm local structural bypasses and four short
thermal straps, permanently available, with no robot interface required for normal
support. It pays for carrier access, side attachment, isolation and eventual bypass
renewal. It may have much cheaper bolts and end fittings than a removable robot
fixture. The shared candidate pays for retrieval, positioning, clamping, stowage
and all additional cycles. Primary replacement handling is common only when its
actual equipment and utilization are equal. A permanent bypass is allowed to
detach for its own renewal while the restored primary path carries the service.
Permanence of installation does not imply inability to replace it.

The third design routes heat along the shared structural member. The retained
calculation rejects the selected dry geometry, not all multifunctional structures.
The fourth design uses a conventional flexible fluid loop or heat pipe. Its
thermal mechanism escapes the conduction bound and remains a serious comparator;
published interface ratings alone do not close its complete mass/reliability budget.
Whole-payload service migration can win if interruption, duplicated instrument
cost and commissioning/reference transfer are acceptable. Distributed lattices
can offer additional anchor paths but must charge joints and service transport.

No active HOTDOCK head is drawn as a 60 mm tube end: DDF dimensions include an
approximately 148.5 mm active diameter and 97.2 mm full height. Its adapters,
swept volume and counterpart must be added if used. The present drawing leaves
them unselected. Thus this is a physically interpretable dimensioned concept,
not a claim that those commercial parts already fit or implement it.

## Service-preserving sequence and failure branches

| Stage | Physical obligation and evidence before advancing | Recovery if it does not pass |
|---|---|---|
| 0. Prepare | Primary carrier, essential payload and useful reference meet limits. Verify helper condition, cold-port availability, spares, access and full-job/abort reserves. | Keep the primary installed; do not start a job whose safe restoration is unavailable. |
| 1. Attach support | Clamp to the independent frame and payload-side alternate attachment. Establish load and stiffness under a controlled transfer. | Unload/remove the helper while the primary remains secured. A latch-state bit alone is insufficient. |
| 2. Transfer utilities | Connect alternate isolated power/data and thermal shunt; ramp service onto them. Measure load sharing, rail continuity, heat flow, endpoint temperatures and reference residuals. | Return to the primary path. Include thermal settling and observation time; HOTDOCK lock time is not complete service time. |
| 3. Remove carrier | Demonstrate required services on the alternate paths, then isolate and withdraw the primary carrier without intersecting the helper. Maintain force and temperature limits. | Reinsert a recoverable primary or an admitted spare. If neither is physically attainable before the reserve expires, reject this operation. |
| 4. Install/commission | Fit the successor, establish its independent utilities, verify useful output and reference, then transfer back. | Remain on the helper only within its verified duration/resource envelope; retain the return branch until commissioning succeeds. |
| 5. Renew the helper | With the primary carrying all required services, remove the fixture, replace worn clamp shoes/strap/connector cartridges and inspect its tube at a service station. | Use retained primary service while awaiting admissible repair; no further exchange if support cannot be restored in time. |
| 6. Repeat | Recommission the renewed helper and execute a second carrier change; account for all resources and observations again. | A one-time exchange that cannot repeat fails the experiment's objective. |

The service station and its tools are not magically renewed by stage 5. Their
life/availability, attachment anchors, shared power bus, radiator/sink, navigation
reference, payload-side ports, stock of spare cartridges and external manipulator
are finite mission boundary items here. Renewing any of them requires another
demonstrated independent path or a named finite-life justification. If the intended
operation removes the sole radiator or alternate cold port too, this construction
does not solve it. Independence must include utilities, access and control, not
just a second mechanical mount.

The load model balances 400 N and F L at the fixture root. In orbit these are
internal action/reaction loads coupled to the entire vehicle: local support does
not remove angular momentum, slew, flexible modes or attitude-control demand.
A physical demonstration initially uses a controlled quasi-static test fixture;
flight transfer would need coupled dynamics and pointing verification.

## Complete resource account

| Account | Required terms; unknowns remain unknown |
|---|---|
| Installed and logistics mass | Tube, all thermal material, end fittings, spreading plates, encapsulation, electrical insulation, alternate ports, harnesses, actuators, sensors, restraints, service station, spares and recovery hardware. Count common infrastructure only once under a declared allocation. |
| Energy | Time integral of useful payload power plus motors, control, pumps, heaters, metrology and commissioning, including unsuccessful attempts and abort. Useful electricity is not identical to transported heat. |
| Heat and rejection | Measured payload dissipation plus induced losses; sink temperature, contact evolution, radiator/loop capacity and transient storage/recharge. Store joules, reject watts; neither is free. |
| Time and access | Travel, alignment, compliant engagement, proof loading, thermal settling, electrical/reference handover, exchange, commissioning, repair, recovery and next-job deadlines. Preserve extraction and future grasp access. |
| Material and degradation | Connector/strap/clamp wear, coatings/contamination, lubricants, damaged cartridges, coolant loss and consumed spares. Cycle specifications do not imply indefinite reuse. |
| Reliability and useful service | Loss during transfer, induced damage, failed commissioning, helper unavailability at a deadline, reference drift and common losses. Include the primary-to-helper and helper-to-primary events. No calibrated probabilities are available. |

For a finite sequence, an event union bound can use measured bounds for all
relevant failure events without an independence assumption. With no applicable
event counts, exposures and conditions, report those terms as unknown. ISS
failure-count multipliers are not exchange-failure probabilities. A single helper
creates correlated unavailability across bays; four fixed bypasses can still share
a failed cold bus. Neither architecture gets an unearned reliability label.

## Smallest decisive measurement

First test one actual 160 × 150 mm end-to-end thermal assembly, including its
clamps, spreaders, insulation and replaceable wear elements. Supply 100 W of
**measured net path heat**, hold the cold attachment at 285 K, and require the
hot attachment at or below 295 K after thermal equilibration. A vacuum or guarded
calorimetric setup must bound parasitic radiation and ambient losses; an ordinary
room-air temperature drop can produce a false pass. The proposed 25 µm stack
requires aggregate nonbulk resistance at most 0.02 K/W. This is the first
discriminator because it tests the optimistic stack/contacts on which the mass
allowance depends. Weigh the complete assembly, not just graphite.

Next assemble the shared and permanent mechanical alternatives with actual end
fittings. Measure deflection/reference shift under the declared load. The shared
ideal tube leaves only 0.091 mm for joints and omitted shear deformation within
the 1 mm criterion. A mechanical
failure can end the candidate before an integrated swap test. Test adverse load
directions separately; the one-axis calculation does not cover them.

Then compare **complete** finite-mission mass accounts. With the declared
25 µm bulk/reference properties, compact local brackets and 0.02 K/W contact
target, the shared design must have H_S−H_D < −0.0256 kg; with the stronger
10 µm reference, < −0.0613 kg. It must save net other-hardware mass just to
break even; it has no positive extra-overhead allowance in this comparison.
These thresholds must be recalculated using measured bulk transport and geometry,
not treated as constants independent of the chosen hardware. Mass metrology and
accounting uncertainty must be smaller than the claimed saving; no favorable
ranking is possible if the uncertainty interval crosses zero.

Only a surviving candidate warrants a two-change service experiment: execute the
sequence above, deliberately reject one commissioning attempt, restore service,
renew a relied-upon helper wear part, and perform another exchange. Log useful
output, power rails, calorimetric balance, forces, pose/reference residuals,
timing, consumables and all unsuccessful operations. Thermal/power/reference
continuity and attainable recovery are separate acceptance criteria. Repetition
count and environment must be justified for any later statistical claim; one
successful sequence establishes neither mission reliability nor flight readiness.

## Rejection and unresolved novelty

Reject the selected co-routed dry path on the analytical thermal/envelope result.
Reject the separate-shunt candidate if contact/stack geometry, joint compliance,
complete overhead, recovery, own renewal or deadlines fail. Reject any claimed
advantage if conventional local bypasses, fluid transport or service migration
offer the required useful service at lower complete burden. A favorable mass
result alone is not Pareto dominance over energy, time, risk and logistics.

Four requested originality tests are now explicit: the result is a conditional
physical design exclusion; its closest mathematics and hardware are established;
its implication is to separate the mechanical reach from the thermal path and
challenge any sharing advantage against compact conventional support; its falsification is a complete
assembly outside the stated model or a measured comparison satisfying the revised
boundary. The **broad novelty claim remains unestablished**. This packet narrows
the research honestly rather than relabeling conventional engineering as discovery.
