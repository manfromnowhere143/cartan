# CARTAN session handoff

## Catalogue uncertainty and image acceptance · 16 December 2026

[ADR-021](../research/decisions/ADR-021.md) and the [full replays](../research/successor/decision-radius/README.md)
showed a change from failure to acceptance in NGC 6426 and the reverse
in IC 4499. The smallest demonstrated distance was 1.274445. Fixing
matches gives a tight conditional bound. Rematching leaves the global
minimum open. Seek independent north positions for the two pivotal
stars and retain the outer checks. Physical qualification remains open.
[Checkpoint](../memory/checkpoints/research-20261216T0747Z-radius.md) ·
[Verification](qa/radius-20261216/REVIEW.md)

## Imaging after repair · 16 December 2026

[ADR-019](../research/decisions/ADR-019.md) tested [35 Hubble exposures](../research/successor/servicing/README.md).
Three supported checks on both chips. One field met the trial limit at
exposure end. Four lacked coverage. Keep both calibrations under review.
The [ADR-020](../research/decisions/ADR-020.md) search rule added no
covered image in five new fields. Next compare a planned edge check
with ordinary reacquisition at equal total time, including validation
and recovery. Keep the incumbent usable.
[Checkpoint](../memory/checkpoints/research-20261216T0713Z-servicing.md) ·
[Replay and public verification](qa/servicing-20261216/REVIEW.md)

## Individual images and unreliable references · 15 December 2026

[ADR-017](../research/decisions/ADR-017.md) carried the [calibration test](../research/successor/exposure-replay/README.md)
into 36 Hubble exposures. Wider spacing helped in nine of 21 complete
measured comparisons. Keep placement open. [ADR-018](../research/decisions/ADR-018.md)
shows [why nine reports can be insufficient](../research/successor/reference-loss/README.md).
Next seek a separately calibrated field with a known physical change,
measured error limits and a delivery deadline. Keep the incumbent available.
[Checkpoint](../memory/checkpoints/research-20261215T2120Z-exposures.md) ·
[Verification and publication](qa/exposures-20261215/REVIEW.md)

## Calibration transfer · 15 December 2026

[ADR-016](../research/decisions/ADR-016.md) and the [field comparison](../research/successor/calibration-transfer/README.md)
test static Hubble distortion tables with simulated references. Placement
and availability determine which fit is defensible. No exposure was scored.
Next freeze an independent exposure and catalogue comparison before looking
at residuals. The physical and service gates remain open.
[Checkpoint](../memory/checkpoints/research-20261215T1855Z-calibration.md) ·
[Replay and verification](qa/calibration-20261215/REVIEW.md)

## First usable image after renewal · 15 December 2026

[ADR-015](../research/decisions/ADR-015.md) and the [engine study](../research/successor/image-registration/README.md)
extend ADR-014 to one proposed image requirement. Test ordinary calibration
on independent features before preferring a shared support. The service
sequence, geometry and joint response remain unverified.
[Checkpoint](../memory/checkpoints/research-20261215T1839Z-registration.md) ·
[Publication and tests](qa/registration-20261215/REVIEW.md)

## Observatory source integrated, 15 December 2026

[Research integration](../memory/checkpoints/research-20261215T1821Z-observatory.md)
reconciles GitHub main with the deployed Observatory, Research and earlier studies.
[Verification](qa/observatory-20261215/REVIEW.md) covers both builds, public
responses, the updated diagrams and exact GitHub readback. Production remains
on the UI owner's release. The starting records for ADR-015 were ADR-014 and the
[physical support handoff](../research/foundations/physical-support/ARCHITECTURE-HANDOFF.md).

## Spacecraft inspection in production, 15 December 2026

Live source `d1b9da2` refines the 3D assembly, camera and component controls.
See the [checkpoint](../memory/checkpoints/ui-20261215T1559Z-inspection.md)
and [release evidence](../frontend/qa/inspection-20261215/README.md) for
paired renders, draw counts, public verification and rollback.

## Earlier Observatory entry release, 15 December 2026

Earlier source `f0aaa0b` matches the preview to the 3D camera on entry from
Research. See the [checkpoint](../memory/checkpoints/ui-20261215T1528Z-entry.md)
and [release evidence](../frontend/qa/entry-20261215/README.md) for the
recording measurements, live checks, offline update and rollback.

## Earlier Research release, 15 December 2026

Earlier source `081a2e2`. [Checkpoint](../memory/checkpoints/ui-20261215T1514Z-research.md)
and [release evidence](../frontend/qa/research-20261215/README.md) cover the
new Research page, film focus regression, mobile offline checks, search
and rollback. The opening film and scientific record remain unchanged.
Search Console processed ten URLs. Recrawl of the new versions remains open.

## Earlier floating controls release, 15 December 2026

This release used `6badbd6`. [Checkpoint](../memory/checkpoints/ui-20261215T1432Z-controls.md)
and [release evidence](../frontend/qa/controls-20261215/README.md) cover the
WebKit load fix, WebGL redraw, lighter controls and worker update. The
preceding search and research findings remain in force.

## Observatory production release, 15 December 2026

[Checkpoint](../memory/checkpoints/ui-20261215T1415Z-production.md) and
[release record](../frontend/qa/evolution-20261215/README.md). The deployed
source is `9c63761`. The film entrance opens the new laboratory through
/evolution/. Existing research links and evidence limits remain unchanged.
The December 12 no-publication status below describes the earlier recovery.

## Local reviewer-path repair, 12 December 2026

Read the [checkpoint](../memory/checkpoints/reviewer-path-20261212.md) and
[site verification guide](../frontend/README.md). The isolated candidate on
`repair/reviewer-path-2026-12-12` recovers the retained current site source and
binds releases to exact inputs. Public files are unchanged; no push or deployment.
The physical-support direction and earlier research entries below remain in force.

## Physical support comparison — 10 December 2026

Daniel authorized a focused physical-machine investigation and normal publication.
Start at the [packet](../research/foundations/physical-support/README.md),
[source checkpoint](../memory/checkpoints/foundations-20261210-physical-support.md)
and [integration review](qa/physical-support-20261210/REVIEW.md). Source `408d2d4` (substantive result `895792a`)
follows the pre-computation derivation `d42a9af`, based on published `be43c88`.

The selected aluminum support meets one ideal bending criterion but transfers
only 1.43 W against the declared 100 W heat service. A short separate shunt avoids
that failure; graphite and compact conventional brackets erase its apparent ideal
bulk saving. The initial over-stiff baseline is retained as a correction. Complete
hardware remains unmeasured; no new mechanism or superiority is established.

Next resolve actual short-shunt transport, joint compliance, net deployment/renewal
burden and useful reference requirements. The proposed experiment requires recovery,
renewal of relied-upon helper parts and a second exchange; common radiator, frame,
station, reference and supplies remain finite mission boundaries. ADR-014 and all
earlier results remain intact. Setup configuration and other active checkouts were
not edited; no physical operation, paid work, new session or website deployment.

## Inverse renewal synthesis — 10 December 2026

Daniel redirected foundations from another scheduling extension to minimum physically
realizable intervention. Start at the [packet](../research/foundations/inverse-renewal/README.md)
and [checkpoint](../memory/checkpoints/foundations-20261210T1457-inverse-renewal.md).
A cumulative support-capacity certificate excludes interventions that leave its
limiting restoration relations unchanged. Exact helper-feedback elimination adds
a necessary balance constraint; it does not establish timed physical viability.

The prior-art review rejects novelty claims based on joint architecture/policy
optimization or the matrix mathematics. No minimum hardware choice or superiority
is established. Next needs a concrete physical operation catalogue and full comparator
burdens, as specified in the [versioned architecture handoff](../research/foundations/inverse-renewal/ARCHITECTURE-HANDOFF.md).
ADR-014 and both lanes' earlier results remain intact. Publish completed reviewed
work normally; no physical action, site deployment or other session is started.
[Integration review](qa/inverse-renewal-20261210/REVIEW.md) records delivery checks.

## Independent foundations integration — 10 December 2026

Daniel explicitly instructed integration to public `main`, with README and diagram
updates, following the separate foundations investigation. See the
[integration checkpoint](../memory/checkpoints/foundations-20261210-integration.md)
and [review](qa/foundations-integration-20261210/REVIEW.md) for exact content and
delivery verification. The earlier local-only checkpoint is historical for this
publication; completed authorized research should normally be integrated unless
explicitly held local or a concrete reason for a local candidate is recorded.

The [foundations result](../research/foundations/renewal-boundaries/RESULT.md)
rejects renewable fraction and nominal maintenance workload as complete classifiers
of sustained renewal. The deadline obstruction is established scheduling theory,
independently derived and checked here. It adds a timing constraint to ADR-014's
support/reference requirement; neither result selects hardware or proves physical
renewability. The independent lane is `research/foundations`; its next question is
timed viability with measured operations and temporary independent support.

The architecture lane continues from ADR-014 below. Both lanes must account for
service, support, timing, resources and observation before a physical comparison.
This integration preserves its published findings, earlier negative results, UI,
frozen contracts and setup. It does not deploy the site or start a model session.

## Support and reference handover — 10 December 2026

**Resume at [the updated strict brief](ADR-014-HANDOFF.md) and
[ADR-014](../research/decisions/ADR-014.md).** Daniel requested continued architectural
invention in this session; this supersedes the pending-decision entry below.
Power continuity alone does not preserve usable service or next-operation accuracy.
A task-dependent observation bound and exact geometric counterexamples constrain
the next physical comparison. The power cassette remains a subsystem candidate.

Compare overlapping support/reference transfer against whole-service migration,
external support and a fixed backbone. Close useful service, physical geometry,
uncertainty and complete burden before dimensioning apparatus. NASA reliability
records do not supply CARTAN failure rates; the full stochastic extension remains
open. No hardware winner, novelty or physical result is claimed. See the
[checkpoint](../memory/checkpoints/research-20261210-support-reference.md) for actual
verification and publication. ADR-009/013, earlier negative results, UI and setup
ownership remain intact. No additional permission question is pending.

## Concentrated renewal investigation — 10 December 2026

**Resume at [the strict ADR-014 brief](ADR-014-HANDOFF.md) and
[the latest problem specification](../research/foundations/minimum-support/next-problem.md).**
ADR-014 remains unfinished. Retain ADR-009/013. Daniel's latest instruction
supersedes the broad reliability/mission survey: extend the two-provider
alternating-renewal model, distinguish it from conventional active redundancy,
and account for capability gains, induced failures and finite logistics. Stop at
the next substantive scientific decision. The first demonstrator remains open.

The [packet](../research/foundations/minimum-support/README.md) retains ISS MBSU
operations, temporal-network methods, shared-cut constraints and an optional
power-path candidate. New NASA K-factor/MaRS/supportability records are reading
leads, not calibrated data. No invented failure rates or per-operation probabilities.
Pre-analysis rejection rules distinguish mechanism, organization, application and
founding thesis. External scores are not scientific measurements.

The [checkpoint](../memory/checkpoints/research-20261210-minimum-support-handoff.md)
records actual checks/publication and protected setup work. Daniel requested this
handoff at the session boundary; continue autonomously within research authority,
without another strategy approval, model session, physical action or deployment.

## Renewal foundations before physical organization — 10 December 2026

Start at [ADR-013](../research/decisions/ADR-013.md) and
[the foundations checkpoint](../memory/checkpoints/research-20261210-renewability.md).
Daniel explicitly expanded the investigation beyond the current spacecraft layout.
Retain ADR-009's mission, but assume neither permanent core, single body nor
renewable-domain organization. ADR-011/012 are conditional candidates.

The [derivation](../research/foundations/renewability/principles.md) separates
physical/exergy balances, executable prerequisites and causal viability with
progress/deadlines. Changing graph energy models, empty-siphon impossibility and
recursive feasibility have established prior art. No new law or theorem is claimed.
A restricted alternating-renewal construction preserves function without permanent
provider identity; actual mutual support and every shared dependency remain to prove.

The exact finite-state/rational [check](../research/foundations/renewability/README.md)
agrees with the derived condition, retains failures and a zero-margin boundary,
and reproduces byte-for-byte. These are mathematical controls, not physical
validation. No general simulator or hardware stack is added.

Next identify a physically realizable support operation and test whether its own
support can be renewed before another useful change. Compare ordinary redundancy,
external servicing and distributed handover on equal terms. Broaden or redesign
the demonstrator only if this discriminator requires it. See the checkpoint for
GitHub readback. Setup, UI and earlier research remain preserved; no new deployment,
physical action or model session is requested.

## Renewal across generations — 10 December 2026

Start at [the generations checkpoint](../memory/checkpoints/research-20261210-generations.md)
and [ADR-012](../research/decisions/ADR-012.md). An accepted change must preserve
required service and an attainable next renewal under the declared future family.
Temporary overlapping utility paths are the first physical mechanism selected
for comparison, with full overhead and conventional alternatives retained.

The [four-part packet](../research/successor/generations/physical-envelope.md)
provides conditional physical bounds, a symbolic lifecycle frontier, a critical
measurement budget and an unbuilt two-channel demonstrator. No hardware values,
costs or probabilities fill the missing measurements. There is no new simulator
or physical result. ECA-3 remains a limiting result, not an architectural victory.

Next close useful workload/resource demand, repeated-contact transport, actual
power handover/isolation, access and complete commissioning/recovery time. The
protocol requires two useful changes and renewal of an active supporting utility.
Physical units, apparatus, calibrated limits and execution authority remain absent;
research and design authority continue without another strategic approval request.
README and diagrams lead to the new packet. See the checkpoint for publication
readback; earlier receipts below are historical. Setup configuration, UI and frozen
contracts are preserved. No new website deployment or model session is requested.

## Conditional physical architecture — 10 December 2026

Start at [the architecture checkpoint](../memory/checkpoints/research-20261210-architecture.md)
and [ADR-011](../research/decisions/ADR-011.md). Daniel authorized autonomous
physical architecture selection under ADR-009/010. Retain renewable service domains
as the working decomposition, with selective sharing only when it earns its full
burden. Integrated headroom, shared temporary paths and fractionation remain live
alternatives. No complete spacecraft or economic winner is established.

[ECA-3](../research/successor/eca3/README.md) derives radiative bounds and executes
a two-node trade. Pooling helps either first upgrade but cannot preserve its area
saving after both loads increase. Local renewal and a conventional shared bypass
both succeed in constructed cases. Environmental sensitivity materially changes
area requirements. Prior art rules out claiming future-configuration reachability
or modular radiators as CARTAN inventions.

Eight checks, distinct numerical formulations and repeated output agree. No
empirical validation, actual hardware selection or independent external review
is claimed. The next decision closes effective geometry/growth access, transfer
and isolation over repeated changes, service budgets and total overhead. Earlier
research, UI, frozen v1 and setup's pending configuration remain unchanged. See
the checkpoint for the current publication state; earlier receipts below remain
dated history. No strategic approval or host-selection question is pending.

## Research publication — 10 December 2026

Daniel authorized bringing GitHub/main, the README and Mermaid diagrams up to
date. [The publication checkpoint](../memory/checkpoints/research-20261210-publication.md)
and [verification](qa/publication-20261210/REVIEW.md) record the reviewed candidate
and remote readback. Earlier descriptions of the December 10 work as local and
uncommitted are historical after this publication.

The research lane incorporated published main `5ff9f2b`, including UI 015/016.
UI 016 records the separately authorized December 6 release of the identity/research
presentation and Escape fix; it supersedes the earlier hold for that finite release.
This task makes no new website deployment. UI source, media and frozen v1 are
unchanged from that published main. Setup's pending local pin remains excluded.

The README now presents ADR-008–010, CPR-0, ECA-1/ECA-2 and the current physical
architecture trade. Six accessible diagrams distinguish selected architecture,
analytical findings, retained earlier results and proposed physical work. Resume
scientific work at ADR-010 and the renewal checkpoint below. No host-selection
or strategic-approval question is pending.

## Physical renewal and mathematical alternatives — 10 December 2026

Start at [the renewal checkpoint](../memory/checkpoints/research-20261210-renewal.md)
and [ADR-010](../research/decisions/ADR-010.md). ADR-009's mission remains selected.
The new decision compares four mathematical formulations and uses hybrid physical
semantics, conservation-derived models and conditional contract summaries. It
does not select a general solver or product dependency. NASA's documented trade
process, current modeling handbook and new thermal research were checked.

The [derivation](../research/successor/renewal-analysis-2026-12-10.md) addresses
finite-resource limits, restricted passive-network stability and continuous
uncertainty bounds. [ECA-2](../research/successor/eca2/README.md) exposes a missing
design requirement: utility exchange must include commissioning and a reserved
abort branch. Stronger thermal paths cannot repair an energy deficit. Supported
constructed cases have zero buffer margin; none is a physical release decision.
Ten checks pass and two outputs match. A printed-equation inconsistency in a
recent paper is retained narrowly; author implementation/results were not audited.

Next compare shared, independently renewable and distributed heat-rejection
architectures using spatial/radiative and mission-service budgets. Derive physical
requirements before selecting hardware, with useful output and full overhead.
Do not expand the scalar example into flight or novelty claims. Earlier research,
UI, frozen v1 and setup bytes are preserved. No new authorization question is
pending; work remains local and uncommitted.

## Cumulative evolution architecture — 10 December 2026

Start at [the evolution checkpoint](../memory/checkpoints/research-20261210-evolution.md)
and [ADR-009](../research/decisions/ADR-009.md). Daniel explicitly accepted cumulative
physical capability evolution as CARTAN's founding mission and delegated
architectural decisions. Qualification enables the mission; CPR-0 does not bound it.
Retain ADR-008's civilian imaging reference provisionally. Essential services
must persist through required changes, but their hardware need not be permanent.

The [foundations](../research/successor/evolution-foundations.md) distinguish endpoint
and transition feasibility, physical and evidence dependencies, and evidence
transport across installation history. The [sequence protocol](../research/successor/evolution-protocol.md)
adds a second functional upgrade, harmful/ambiguous cases, restoration and utility
renewal. [Named and emerging primary methods](../research/successor/evolution-sources-2026-12-10.md)
establish substantial prior art; originality remains a specific research question.

[ECA-1](../research/successor/eca1/README.md) is a new exact constructed calculation:
12 checks pass, 72 heat-balance comparisons and 45 decisions agree with a separate
formulation. Conventional measurement ties the finite optimal selector. No physical
claim follows. Next is the coupled transient resource/error budget across C0/C1/C2
and utility renewal, including useful output and service handover. Do not ask Daniel
to select the host again. Earlier results, frozen v1, UI and setup bytes are preserved;
full-access/YOLO still controls launch behavior. Work remains local and uncommitted.

## Frontier decision and delegated reference selection — 10 December 2026

Start at [the frontier checkpoint](../memory/checkpoints/research-20261210-frontier-review.md),
[assessment](../research/successor/frontier-assessment-2026-12-10.md) and
[ADR-008](../research/decisions/ADR-008.md). Daniel explicitly delegated mission
and host/change reference selection to the research lead. Do not ask him to make
that choice again or treat the absence of an external owner as a block on design.

Selected: a civilian instrument host with replaceable processing cassettes;
[CPR-0](../research/successor/reference-mission-2026-12-10.md) specifies the ground
reference, named electronics pair, internal targets and coupled-resource comparison.
The [design screen](../research/successor/design-screen-2026-12-10.md) rejects a
compression-only replacement product and includes software/FPGA updates and initial
headroom as competitors. Hardware is unacquired; physical limits, calibration,
market need and advantage remain unestablished. Astrobee remains a public reference.

Next: CPR-0 workload portfolio and controlled electrical/thermal documentation,
then a closed resource/error budget and discriminating pilot design. Research
selection is complete; physical readiness is not. Earlier single-axis and retention
findings are preserved, v1 is unchanged, UI/production and setup are untouched.
Full-access/YOLO launch policy remains controlling. All new work is local.

## Earlier research resume — 10 December 2026

The [resume checkpoint](../memory/checkpoints/research-20261210-resume.md) records
verified lane/packet identity, fresh RCA-1 and SYN-RC-1 replays and a
[public workflow review](../research/successor/workflow-review-2026-12-10.md).
Twelve RCA-1 tests and seven retention controls pass; output hashes match the
retained results. No physical evidence or new implementation is added.
Next remains one accepted change dossier, with actual requirements, ordinary
incremental workflow, reference metrology and applicable calibration. Retention
stays parked. Setup-owned pending config bytes and all earlier evidence remain
preserved; current full-access/YOLO instructions still control launch behavior.

## Current integration — 6 December 2026

Daniel authorized GitHub/main publication of completed research, README/diagram
updates and UI source reconciliation. He explicitly prohibited production UI
publication and will release later. Start at the
[publication checkpoint](../memory/checkpoints/research-20261206-publication.md)
and [review](qa/publication-20261206/REVIEW.md) for exact commits, checks and remote
readback. Earlier statements below about uncommitted work are dated history.

Research: successor decisions ADR-006/007, REA-1 D2 admission review and RCA-1
are retained. RCA-1 is conditional analysis, not a physical experiment. Retention
remains parked; the next physical gate is one accepted change dossier with actual
requirements, ordinary workflow, reference metrology and across-change calibration.
No new connector, controller, hardware or outreach is implied.

UI: owner snapshot `bfd3c5c` was merged as `b37915b` without modifying that lane.
A newer December 1 production design was recovered as `1b70e39`; its public bytes
were reproduced. An obsolete film-dialog reference in Escape was then corrected
for later release. Production stays on its existing deployment. Read
[UI 014](../frontend/docs/ADR-UI-014-production-source-recovery.md) before deploying
or treating the older UI owner's dirty checkout as the latest integrated source.

The pre-existing `config/environment.json` pin edit remains local, preserved and
excluded from publication because setup retains ownership. Canonical setup records
at `/Users/danielwahnich/workspace/cartan/docs/SESSION_HANDOFF.md` and
`/Users/danielwahnich/workspace/cartan/docs/SESSION-OPERATIONS.md` govern launch
behavior. Daniel's full-access/YOLO instruction still controls. No launcher,
MCP, global shell setting or model session was changed or started.

## Earlier research continuation: RCA-1, 6 December 2026

Resume at the [RCA-1 checkpoint](../memory/checkpoints/research-20261206-rca1-decision-information.md).
Daniel authorized autonomous continuation after the successor review. Research
completed [ADR-007](../research/decisions/ADR-007.md), a source-bound public
Astrobee reference packet and an isolated [analytical calculation](../research/successor/rca1/README.md).
Twelve tests pass and two runs produce identical JSON. The result qualifies the
earlier calibration gate: identify the information required by the decision;
absolute inertia is not necessary for every command-to-motion requirement.
Known physical loads/disturbances and cross-change calibration remain distinct.

No physical data or four-arm result is admitted. The next evidence is one accepted
change dossier and its current requirements, reference metrology and ordinary
workflow. Existing backend, evidence, UI, v1 and setup/configuration bytes remain
preserved. New executable work is confined to `research/successor/rca1/` and has
no network or hardware interface. All changes remain local and uncommitted.
Canonical setup records and Daniel's full-access/YOLO instruction still control.

## Earlier successor review: 6 December 2026

Start at the [successor-review checkpoint](../memory/checkpoints/research-20261206-successor-review.md).
Research remains on `research/architecture`, starting from
`4dacd8be69ce7ad1a9abba0ee1af8926f4fbaaa9`. Daniel requested a rigorous assessment
of a successor vision for spacecraft that acquire capabilities after launch.
[ADR-006](../research/decisions/ADR-006.md) recommends physical/evidence co-design,
with a [primary-source audit](../research/successor/sources-2026-12-06.md) and
[proposed repeated-change study](../research/successor/first-study.md). These are
research proposals; no hardware program, product advantage or flight claim is accepted.

The next deliverable is one revision-specific requirements-and-error-budget packet:
a real civilian change decision, independent reference information, identifiable
dynamics, a competent conventional workflow and predeclared useful-effect criteria.
The four-arm single-axis experiment is a candidate early test, not a demonstrated
scalable architecture. Actual requirements, calibration and study authorization
are missing. No new estimator or connector implementation has begun.

Retention stays parked. The [D2 admission card](../research/admissions/REA1-D2-2026-12-06.md)
completes the previously requested archive review: complete ZIP directory and
three selected members inspected; NOT ADMITTED for retention, with missing
semantics/reference/limits and uncorroborated dataset licence. Physical advancement
remains BLOCKED ON PHYSICAL EVIDENCE. Preserve SYN-RC-1, all earlier null findings,
existing evidence and frozen v1. Do not repeat bulk retrieval to fill semantic gaps.

Only research documentation and continuity records changed. The pre-existing
`config/environment.json` edit is preserved; setup, UI and runtime files are
untouched. No commit, push, deployment, outreach, purchase, actuation, new model
session or launch/configuration change occurred. Locally cached `origin/main`
is not a fresh remote verification.

For **current setup/launch behavior**, read the canonical files at
`/Users/danielwahnich/workspace/cartan/docs/SESSION_HANDOFF.md` and
`/Users/danielwahnich/workspace/cartan/docs/SESSION-OPERATIONS.md`.
Daniel's full-access/YOLO choice remains controlling. The retained November
compatibility observations below are historical, not a new setup validation or
an instruction for research to alter launch configuration.

## Preserved integration record: 23 November 2026

23 November 2026. Current integration record; the
[16 November handoff](SESSION_HANDOFF-2026-11-16.md) preserves earlier findings,
release receipts and setup history. This file supersedes its current-state prose,
not the underlying evidence or current operator instructions.

## Start here

Read `AGENTS.md`, this file, [coordination](COORDINATION.md),
[the memory index](../memory/INDEX.md) and the assigned lane prompt. Confirm cwd,
Git root/common directory, branch, HEAD and dirty/untracked state. Worktrees share
history, not permission to overwrite another lane's pending work.

The research branch is `research/architecture` in
`/Users/danielwahnich/workspace/cartan-worktrees/research`. This continuity block
starts at published `bc6787df80045d4c0dc641bfdd0da52619f11421`, which records the
engine direction. Completed UI integration is `ccd8c47`, with publication receipt
at `99b0307`; earlier integrated history is recorded in the
[integration checkpoint](../memory/checkpoints/research-20261123-integration-complete.md).
Use the [current continuation checkpoint](../memory/checkpoints/research-20261123-engine-handoff.md)
for the exact next action and preserved sibling state.
The GitHub publication target remains
`https://github.com/manfromnowhere143/cartan.git`, branch `main`. Verify live refs
before any authorized push. Resolve current HEAD and `origin/main`; do not infer
live publication state from this dated note.

## Scientific state and next decision

The [latest decision memo](../research/decisions/RETENTION-2026-11-23.md) reconstructs
architecture and prior evidence before the fixed synthetic retention fixture.
Two feasible complete histories share ordinary observations and differ in retention.
The same retry completes capture and the same supported park completes abort.
**BASELINE SUFFICIENT applies to SYN-RC-1 only.** Seven controls and an independent
checker pass; replay bytes match. Do not weaken its baseline or relabel it physical.

The separate block-2 result remains a tie over 42 histories and 186 prefixes.
Block 4 remains 34 constructed cases, eight voltage comparisons and 269 topology
assignments. No measured retention, recovery, safety or mission advantage follows.
The [research index](../research/README.md) links all five offline paths.

[REA-1](../research/experiments/retention-evidence-admission.md) defines the next
input: one identified interface revision's synchronized independent retention
reference, ordinary operator history, applicable restart/interlock documentation,
and owner-backed support/load/time limits. Physical advancement is blocked on
that evidence. Review an existing admissible archive before implementing an
importer or a new abstraction. No hardware or outreach follows from this handoff.
Keep support present; orbital approach, electrical separation and real release
procedures remain outside the current case. Retention is not release permission.

## Resume engine research here

Daniel accepted the next-step direction and requested this continuity update.
The long-term goal remains maintainable, upgradeable spacecraft. The immediate
milestone is one reproducible assessment of whether real observations change a
useful supported-capture recovery outcome. The
[engine direction](../memory/checkpoints/research-20261123-engine-direction.md)
records the reasoning and exact primary-method versions. It is a research/product
hypothesis, not a demonstrated advantage or an order to build a larger planner.

1. Read REA-1's **Public data triage**, **Required evidence record**, and
   **Adjudication and falsification** before searching or coding. Its public leads
   are not admitted retention datasets; preserve the recorded access limitations.
2. Review one existing, legitimately accessible candidate packet for an identified
   revision. First inspect methods, documentation and file inventory. The required
   independent reference, complete ordinary history, restart/interlock behavior
   and owner-backed limits must be established from the packet, not filled in.
3. Produce one source-linked admission card: source/revision and hashes; inspected
   files; each required field's evidence or UNKNOWN; applicability; exact blocked
   claims; and the next document or measurement needed. No qualifying record has
   been admitted in these sessions. If none is available, retain **BLOCKED ON
   PHYSICAL EVIDENCE** and name the missing items; do not manufacture a replay.
4. Only for admitted evidence, construct a jointly feasible history pair or its
   refutation and compare complete continuations under equal information, actions
   and time. Keep ordinary retry/abort and sensing/interlock alternatives. Separate
   completion, terminal supported abort, intermediate hold and unresolved outcome.
5. Review the physical-to-finite abstraction in a separate decision before any
   importer/checker extension. `backend/retention_case/` intentionally accepts only
   SYN-RC-1. Preserve that fixture, block 4, all null results and frozen contract v1.

No hardware, outreach, paid work, new model session or deployment is authorized
by this handoff. Setup owns launch compatibility; UI owns its pending work.

## Presentation and integration status

Latest presentation successor: UI 010's evidence aperture, following Daniel's
explicit request for a distinct CARTAN reveal informed by Reiyah's receipt design.
Base `382f3a0`, initial aperture `13b7965`, completed UI 008 appearance snapshot
`e88fb83` (parent `c5657e7`) and completed UI 009 scene-focus snapshot `9c8d24d`,
followed by integrated review fixes. See the
[decision](../frontend/docs/ADR-UI-010-evidence-aperture.md),
[review](../frontend/qa/REVIEW-APERTURE-2026-11-23.md) and
[checkpoint](../memory/checkpoints/ui-20261123-evidence-aperture.md).
The source and package now contain the white default/dark preference, a verified
record inspector and compact-footer correction. Checks pass: 52 core, 53 DOM,
493 package assertions and 12 grouped actual Chrome checks under the package CSP.
The checked combined implementation is published as `ccd8c47`;
[remote readback](../frontend/qa/aperture-2026-11-23/publication.json) confirms GitHub
main and exact README/module/style bytes. A following documentation commit retains
the receipt. Later owner share/crawl assertions remain pending outside this snapshot.
The owner UI checkout remains untouched. No new adapter/model, scientific result,
media generation, setup change or website deployment. Current local review is
http://127.0.0.1:4191/laboratory/ → Open the record while the preview runs.
The paragraphs below preserve the earlier integrated baseline and its acceptance;
this successor resolves the observed compact-footer overlap for tested layouts.

The root [README](../README.md) now includes current results, the evidence gate,
reproduction and four accessible Mermaid diagrams. Current render/source review
is under [README QA](qa/readme-20261123/REVIEW.md); integration checks are under
[23 November QA](qa/integration-20261123/REVIEW.md).

The UI owner completed UI 007 after the interim checkpoint. Its 68-file snapshot
is retained as `c5657e7` on `integration/ui-spatial-20261123`, parent `dcc8d8e`,
and merged here. The original UI checkout/index/branch remain untouched and dirty;
those pending source bytes are already included, not lost or silently cleaned.
Compare against the snapshot receipt before treating later UI edits as integrated.
Fresh checks pass: 45 core tests, 31 DOM tests with existing jsdom 26.1.0, 424
package assertions; rebuilt release manifest matches the owner's exactly.
Actual Chrome 158 headless exercises WebGL2 on ANGLE/Metal, the full inspection
sequence, keyboard orbit, drawing fallback and reduced motion. Captures cover
1440, 1280, 390, 320 and 844 widths plus no-JavaScript fallback. Narrow/landscape
captures expose fixed-footer overlap to assess in UI acceptance. Safari, physical
touch/phone, AT, full accessibility and performance acceptance remain open.
No site release is performed by this integration block.

UI continues to consume frozen synthetic contract v1 at `2a4083a`. New research
outputs have no production adapter. Concept geometry, imagery and fixture states
remain illustrations, not physical evidence. Preserve every vendor hash.

## Launch-readiness exception

At the last recorded compatibility check, installed Codex reported
`codex-cli 0.171.0`; setup pinned `codex-cli 0.169.0`. Claude reported the then-pinned
`2.1.302 (Claude Code)`. After correcting the temporary-origin test fixture,
34 environment tests ran with seven Codex version-guard errors. This remains an
unresolved recorded compatibility gate until setup supplies a successor; do not
update a pin solely to pass. Setup must review the new client and
update its canonical records/pin. Existing sessions were not restarted. Do not
claim a new Codex launch is ready while this mismatch remains.

## Local operation and ownership

Canonical setup remains `/Users/danielwahnich/workspace/cartan`; its installed
launcher is the operational authority. [SESSION-OPERATIONS.md](SESSION-OPERATIONS.md)
contains the committed full-access/YOLO and resume behavior selected by Daniel.
Historical client snapshots and the retained `cartan.json` identity marker do not
represent the current scientific evidence level. No global configuration or
running session was changed during integration.

Research owns scientific records and integration; UI owns presentation and
hosting; setup owns launcher/configuration behavior. The copied launcher source
matches setup's `70456b0`. The environment test fixture is updated to create the
already-pinned origin in its temporary repository and test missing/wrong remotes;
that changes no runtime launch policy. The existing published-origin config bytes
are now committed. Sibling worktrees retain their pending files.

Use a fresh output directory for any replay. Continue from the current lane's
checkpoint and record exact revisions, commands, limits, failures and next action.
Do not start another model session, integrate a changing snapshot or infer a
physical permission from successful software checks.
