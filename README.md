# CARTAN

**A longer life for spacecraft.**

CARTAN investigates how spacecraft can be repaired, upgraded and expanded after
launch. The engineering question is how to make a physical change—and establish
what that change permits—without repeating the entire vehicle's development.

The current direction is to study physical interfaces and the evidence needed to
assess successive hardware changes together. An interface may be valuable because
it constrains a consequential uncertainty, makes that uncertainty measurable, or
reduces the work required to establish a valid operating envelope. Conventional
calibration, better sensing and simpler hardware are first-class alternatives.

This repository contains research specifications, executable analytical models,
retained software studies and a visual laboratory. It establishes no physical
prototype, measured comparative advantage, customer demand or flight capability.
Persistent, physically upgradeable spacecraft remain the long-term objective.

[Research record](research/README.md) ·
[Successor decision](research/decisions/ADR-006.md) ·
[Latest study](research/successor/rca1/README.md) ·
[Visual laboratory](https://cartan.danielwahnich.dev/) ·
[Continue the work](docs/SESSION_HANDOFF.md)

## Current position — 6 December 2026

The successor program is **physical architecture and evidence co-design for
repeated hardware changes**. The [source audit](research/successor/sources-2026-12-06.md)
checks that direction against existing spacecraft upgrades, modular interfaces,
reconfiguration, control and qualification methods. Modularity and compositional
reasoning alone are not novelty claims. The proposed advantage must survive a
comparison with competent existing engineering.

| Work | Result | Consequence |
|---|---|---|
| Interrupted retention, SYN-RC-1 | Ordinary retry and supported park suffice in the constructed case. | Freeze the result; park a new retention observer. |
| Archival evidence admission, REA-1 D2 | Archive inventory and three numerical members inspected; required retention semantics, independent reference and limits remain missing. | No physical retention evidence admitted. |
| Decision information, RCA-1 | Command-to-motion behavior can be sufficient for some decisions; physical loads can require absolute scale. Across-change actuation uncertainty controls whether scale is identifiable. | Select the decision and calibration evidence before selecting an estimator. |
| Physical comparison, RCA-0 | Four-arm, repeated-change experiment specified. | Proposal only; an accepted change dossier and actual measurements are still needed. |
| Visual laboratory | Completed UI lane work merged; the December 1 deployed design recovered and reproduced locally. | Source reconciled; Escape correction awaits release. No production deployment in this update. |

[RCA-1](research/successor/rca1/README.md) adds twelve constructed analytical cases
and twelve tests, including more than 900 exact checks against the forward
equations. The conventional calculation already gives sharp bounds under its
assumptions. This is a useful constraint on what to build next, not evidence of
an algorithmic advantage or a measured hardware benefit.

The next physical milestone is **one accepted civilian hardware-change dossier**:
current revision, decision requirements, ordinary workflow, independent reference
measurements and justified calibration across the change. The public Astrobee
reference supplies architectural context, not an owner-approved test article or
flight access. See the [requirements packet](research/successor/rca1/PACKET.md).

## The interrupted exchange

A capture request is acknowledged. The operation stops before completion is
independently established. The module might be retained, partially captured, or
supported only by the servicing device. Repeating a command may help, change the
state, or leave the same uncertainty. Releasing support and separating electrical
contacts require evidence about different physical conditions.

The controller's report is one part of that evidence. A drivetrain position needs
a justified relationship to engagement; engagement needs a qualified relationship
to load capacity. A voltage reading refers to a particular terminal pair and time.
It cannot by itself establish that every source is disconnected.

The model therefore keeps six propositions distinct.

```mermaid
---
config:
  theme: base
  look: classic
  fontFamily: Arial
  themeVariables:
    fontFamily: Arial
    fontSize: 16px
    primaryColor: "#eef3f7"
    primaryTextColor: "#172b3a"
    primaryBorderColor: "#607787"
    lineColor: "#607787"
    clusterBkg: "#f8fafc"
    clusterBorder: "#c6d1da"
    edgeLabelBackground: "#ffffff"
  flowchart:
    curve: linear
    nodeSpacing: 26
    rankSpacing: 34
    padding: 12
    htmlLabels: true
---
flowchart TB
    accTitle: Evidence separates six physical propositions
    accDescr: Mechanical retention and support, contact and controller state, isolation and voltage remain distinct. Reports constrain possible states only through justified observation mappings. Action assessment is separate from bounded recovery.
    subgraph FACTS["Physical propositions"]
      M["Retention · support"]
      C["Contact · controller"]
      E["Isolation · voltage"]
    end
    M --> B["Possible states<br/>under declared assumptions"]
    C --> B
    E --> B
    R["Reports and commands<br/>Identity · acquisition time · reset epoch"] --> I["Justified observation mapping<br/>ACK alone binds no physical fact"]
    I --> B
    B --> A["Action assessment<br/>Admissible · refuted · unresolved"]
    B --> X["Empty consistency<br/>Inconsistent; no permission"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class M,C,E,I model;
    class R,B,A evidence;
    class X open;
```

[Full-size diagram](docs/qa/readme-20261123/diagram-1.svg) · [PNG](docs/qa/readme-20261123/diagram-1.png)

The central hypothesis is that explicit uncertainty can improve recovery when
ordinary sensing, interlocks and competent procedures leave a consequential
ambiguity. The first obligation is to establish that such an ambiguity exists.
An inexpensive sensor, a passive interlock, an operator procedure or a conventional
state machine may resolve it more effectively.

## Architecture

Physical truth, observations, commands and inferred belief have separate roles.
Missing, unknown, unmeasured and null values remain distinct from known zero or
false. Each study records its assumptions and keeps the attempted cases, including
contradictions and failures.

Six offline research paths address separate questions. The abstract exchange model
exercises guarded transitions and separate truth scoring. The certificate module
examines bounded report errors, set intersections and a scalar electrical envelope.
The interface evaluator checks declared actions over possible logical worlds.
The observation module calculates conditional voltage bounds and source
connectivity. The retention fixture constructs complete histories and checks
bounded recovery with a distinct enumerator. RCA-1 checks decision-specific
identifiability and exact inertia bounds under declared calibration assumptions.
They remain separate studies; there
is no combined runtime recovery controller or actuator connection.

```mermaid
---
config:
  theme: base
  look: classic
  fontFamily: Arial
  themeVariables:
    fontFamily: Arial
    fontSize: 16px
    primaryColor: "#eef3f7"
    primaryTextColor: "#172b3a"
    primaryBorderColor: "#607787"
    lineColor: "#607787"
    clusterBkg: "#f8fafc"
    clusterBorder: "#c6d1da"
    edgeLabelBackground: "#ffffff"
  flowchart:
    curve: linear
    nodeSpacing: 26
    rankSpacing: 34
    padding: 12
    htmlLabels: true
---
flowchart TB
    accTitle: Six offline research paths and a separate presentation contract
    accDescr: Sources and declared assumptions feed six separate offline studies, including the RCA-1 successor calculation. Checks support scoped findings and evidence gates. The visual laboratory consumes only frozen synthetic contract v1; successor research has no runtime adapter.
    A["Sources · assumptions · frozen inputs"]
    A --> B["Exchange / certificates / interface<br/>Guarded state · report errors · logical worlds"]
    A --> O["Observation model<br/>Voltage inversion · source connectivity"]
    A --> R["Retention case / SYN-RC-1<br/>Complete histories · bounded recovery"]
    A --> S["Successor / RCA-1<br/>Decision information · calibration bounds"]
    S --> E
    B --> E["Scoped results and retained records<br/>Truth scoring · conventional references · hashes"]
    O --> E
    R --> K["Distinct checker<br/>Independent trace enumeration"]
    K --> E
    E --> D["Research decision<br/>Claim · limitation · next evidence"]
    V["Presentation / frozen v1<br/>Synthetic fixture and hashes pinned"] --> U["Visual laboratory<br/>Concept illustration; no physical evidence"]
    D -. "New-study adapter remains proposed" .-> U
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class A,B,O,R,S,V model;
    class K,E,D evidence;
    class U model;
```

[Full-size diagram](docs/qa/readme-20261206/diagram-2.svg) · [PNG](docs/qa/readme-20261206/diagram-2.png)

The interface evaluator returns admissible when every remaining world satisfies
an action's declared predicate, refuted when none does, and unresolved when both
possibilities remain. An empty set is inconsistent. Mixed results include a witness
for each possibility, so a reader can inspect why the decision remains open.

A decision can be justified within a model without identifying every variable.
A consistent belief can also be wrong if its assumptions exclude reality.
The current models always retain physical authorization as not assessed.

The observation module now identifies the quantity, sensing point, acquisition
time and assumed uncertainty behind a reading. Its voltage calculation includes
gain, bias, residual error and change between acquisition and decision. A separate
graph calculation checks alternate source paths. It preserves missing calibration
and incomplete source inventories as unresolved conditions.

The [interface dossier](backend/observation_model/interface-profile.json) uses
public design information to identify the remaining physical obligations. The
[latest source review](research/block-4/sources.md) distinguishes documented
relationships from unverified calibration, fault coverage and current hardware
applicability. No numerical cam profile or qualified retention limit is supplied
by the software.

## Findings

The first four studies were completed on 16 November 2026 and rechecked on
23 November. The retention case and evidence-admission review followed on
23 November; archive admission and RCA-1 followed on 6 December. These are
disclosed software checks and source reviews, not physical trials or reliability samples.

The [abstract exchange study](research/results.md) retained 15 scenarios and 27
toy sensitivity points. Its separate scorer detected five deliberately hazardous
cases. Completing the task did not erase an earlier hazard.

The [equal-information study](research/block-2/results.md) compared simple counting
with an explicit observer over 42 histories and 186 prefixes. They agreed throughout.
The proposed observer had no algorithmic advantage in that bounded-error binary
problem. That result shifted the priority toward the meaning and sufficiency of
observations before increasing planner complexity.

The [conditional certificate study](research/block-2/mathematics.md) checked six
interval cases and nine normalized electrical envelopes. Zero overlap volume did
not imply disjoint sets. Under an allowed backfeed floor, waiting alone could not
produce a finite voltage-limit certificate. Those bounds were assumed model
parameters, not measured circuit values or operational waiting instructions.

The [interface study](research/block-3/results.md) retained 21 cases, 256 complete
world/action comparisons and 11 boundary tests. It preserved separate interface
facts, acquisition identity, stale-data exclusions and unresolved or inconsistent
outcomes. Its simplified predicates still omit physical conditions needed for
real action.

The [observation study](research/block-4/results.md) retained 34 cases and passed
11 boundary tests. Eight numerical voltage cases matched a conventional exact
calculation; 269 topology assignments matched an independent reference. Possible
backfeed and incomplete source inventories prevented unwarranted isolation
conclusions. These are constructed checks of the model, not observed vendor faults.

The [interrupted-retention case](research/decisions/RETENTION-2026-11-23.md),
SYN-RC-1, adds four complete synthetic histories and seven controls. A distinct
checker agrees with the finite-horizon enumeration; eight corrupted outputs
are rejected, and replay bytes match. The controls cover interlocks, stale reset
reads, misleading marginal overlap, common safe actions, useful sensing and a
short deadline with no certified continuation. No physical fault rate, sensor
calibration or operational deadline is inferred.

```mermaid
---
config:
  theme: base
  look: classic
  fontFamily: Arial
  themeVariables:
    fontFamily: Arial
    fontSize: 16px
    primaryColor: "#eef3f7"
    primaryTextColor: "#172b3a"
    primaryBorderColor: "#607787"
    lineColor: "#607787"
    clusterBkg: "#f8fafc"
    clusterBorder: "#c6d1da"
    edgeLabelBackground: "#ffffff"
  flowchart:
    curve: linear
    nodeSpacing: 26
    rankSpacing: 34
    padding: 12
    htmlLabels: true
---
flowchart TB
    accTitle: The synthetic ambiguity survives but ordinary recovery succeeds
    accDescr: After interrupted capture and controller restart, two feasible complete histories share the same operator observations. One retains the payload and one does not. External support remains secured. The same retry completes capture in three modeled ticks including attestation; supported park completes abort in two. Neither permits real disconnection.
    H["Shared ordinary history<br/>Drive [0,1,1,1,1]<br/>Controller epoch 0 → 1"]
    H --> R["History A<br/>Retained"]
    H --> N["History B<br/>Not retained"]
    R --> S["Same information · same action<br/>External support stays secured"]
    N --> S
    S --> C["Ordinary retry + attestation<br/>Captured with support · 3 ticks"]
    S --> P["Supported park<br/>Terminal abort · 2 ticks"]
    C --> B["Baseline sufficient<br/>Synthetic case SYN-RC-1"]
    P --> B
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class H,R,N,S model;
    class C,P,B evidence;
```

[Full-size diagram](docs/qa/readme-20261123/diagram-3.svg) · [PNG](docs/qa/readme-20261123/diagram-3.png)

Each study has an identical-core replay with matching input hashes. A replay
establishes repeatability of the recorded computation, not independent scientific
replication. Recovery time, safety benefit, mass, power and economic advantage
remain unmeasured. Hardware and flight validation are separate obligations.

## The successor study and its evidence gate

[ADR-006](research/decisions/ADR-006.md) preserves the completed retention work
and establishes a successor question: can physical architecture make repeated
capability changes easier to assess at a worthwhile lifecycle cost? A spacecraft
platform is a long-term option, not the first development commitment. Existing
interfaces must be evaluated before a proprietary connector is justified.

The [four-arm study proposal](research/successor/first-study.md), RCA-0, separates
hardware effects from verification effects:

| Mounting architecture | Conventional verification | Candidate verification |
|---|---|---|
| Conventional | A: baseline | B: verification contribution |
| Designed for verification | C: hardware contribution | D: combined system |

The initial candidate is a contained single-axis ground rig with equal-mass
modules of different mass distribution. Repeated changes, calibration drift,
independent truth measurements and full integration burden matter more than one
successful swap. Algorithms receive the same information; conventional procedures
may win. No arm has been physically run and no interaction benefit is established.

[RCA-1's derivation](research/successor/rca1/MATH.md) narrows the required evidence.
For the simple rotational model, the command response identifies a gain-to-inertia
ratio. Absolute inertia need not be recovered for every motion requirement. A
physical-load or absolute-disturbance requirement may need information that ratio
cannot supply. A known inertia increment can identify scale only when the
actuation relationship across the change is sufficiently constrained.

The conventional feasible-set calculation is already sharp for its declared
uncertainty model. Missing calibration stays unresolved; a singular inverse can
remain unbounded; inconsistent evidence cannot authorize a decision. The numerical
drift threshold in the study is a constructed example, not measured hardware
repeatability or an accepted spacecraft requirement.

```mermaid
---
config:
  theme: base
  look: classic
  fontFamily: Arial
  themeVariables:
    fontFamily: Arial
    fontSize: 16px
    primaryColor: "#eef3f7"
    primaryTextColor: "#172b3a"
    primaryBorderColor: "#607787"
    lineColor: "#607787"
    clusterBkg: "#f8fafc"
    clusterBorder: "#c6d1da"
    edgeLabelBackground: "#ffffff"
  flowchart:
    curve: linear
    nodeSpacing: 26
    rankSpacing: 34
    padding: 12
    htmlLabels: true
---
flowchart TB
    accTitle: Completed research, the proposed comparison and the missing physical evidence
    accDescr: Frozen retention results and completed archive review remain distinct from the successor program. The source review and RCA-1 analysis inform a change dossier. Missing owner requirements and calibration block a physical four-arm comparison. A simpler baseline or no benefit remains a valid result. Flight qualification is a separate later gate.
    R["Retention / frozen<br/>Baseline sufficient in SYN-RC-1"] --> A["REA-1 D2 / reviewed<br/>No retention record admitted"]
    S["Successor / completed desk research<br/>Source audit + RCA-1 analysis"] --> G["Missing physical dossier<br/>Requirement · ordinary workflow<br/>Reference measurements · calibration"]
    G -. "Admission and study review" .-> F["Proposed four-arm comparison<br/>Hardware × verification<br/>Repeated changes; lifecycle burden"]
    F --> B["Retain the measured outcome<br/>Useful benefit · baseline sufficient<br/>Null · unresolved · refuted"]
    B -. "Separate later gates" .-> Q["Representative ground validation<br/>Environmental testing → flight qualification"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class R,A,S evidence;
    class G open;
    class F,B,Q future;
```

[Full-size diagram](docs/qa/readme-20261206/diagram-4.svg) · [PNG](docs/qa/readme-20261206/diagram-4.png)

The retention track can reopen if a record meets
[REA-1](research/experiments/retention-evidence-admission.md). Its
[D2 admission card](research/admissions/REA1-D2-2026-12-06.md) records exactly what
was inspected and why it was not admitted. Missing documentation is an evidence
gap, not a demonstrated hardware defect. Existing retry, safe abort, extra sensing
and passive interlocks remain competent alternatives.

The [roadmap](research/ROADMAP.md) separates desk research, physical admission,
ground validation and later qualification. No physical action follows from a
successful software check. Recovery, safety, mass, power, engineering effort and
economic benefit remain unmeasured.

## Reproduction

The backend runs with Python 3.11+ and the standard library, without a service or
package installation. From the research checkout, use a new directory for each run.

```sh
run_dir=$(mktemp -d /private/tmp/cartan-replay-XXXXXX)
python3 -B backend/retention_case/enumerate_case.py > "$run_dir/retention.json"
python3 -B backend/retention_case/check_case.py "$run_dir/retention.json"
python3 -B backend/retention_case/enumerate_case.py > "$run_dir/retention-replay.json"
cmp "$run_dir/retention.json" "$run_dir/retention-replay.json"
python3 -B -m unittest discover -s research/successor/rca1 -p 'test_*.py' -v
python3 -B research/successor/rca1/reference.py \
  research/successor/rca1/cases.json > "$run_dir/rca1.json"
cmp research/successor/rca1/result.json "$run_dir/rca1.json"
python3 -B -m unittest discover -s backend/observation_model -v
```

Compare input hashes as well as core bytes. The summaries record resource use,
measurement scope and whether requested limits were supported. Earlier commands
remain in the [exchange](backend/README.md),
[certificate](backend/certificates/README.md) and
[interface](backend/interface_evidence/README.md) and
[retention](backend/retention_case/README.md) module documentation. The
[observation specification](research/block-4/specification.md) supplies its runner
and conventional-reference checks. Their
source and evidence remain frozen.

## Research record

The [initial audit](research/current-state.md) and [first source ledger](research/sources.md)
record the packet discrepancies. [Block 2](research/block-2/sources.md) and
[block 4](research/block-4/sources.md) recover additional primary material and
correct earlier access gaps. The review is targeted; it is not a claim of
exhaustive coverage or institutional endorsement.

Architecture decisions [001](research/decisions/ADR-001.md),
[002](research/decisions/ADR-002.md), [003](research/decisions/ADR-003.md) and
[004](research/decisions/ADR-004.md) precede the original implementation blocks.
[006](research/decisions/ADR-006.md) establishes the successor direction;
[007](research/decisions/ADR-007.md) bounds the RCA-1 calculation before its implementation.
[Retained evidence](research/evidence/) includes full cases, witnesses,
input/output hashes and execution receipts. Memory helps locate those records;
it is not independent evidence.

## Visual laboratory

The [live laboratory](https://cartan.danielwahnich.dev/) presents the concept,
prepared-module relationships and a visibly synthetic evidence record. The
[frontend](frontend/README.md) consumes [frozen contract v1](contracts/cartan/v1/README.md),
pinned at `2a4083a`. New research outputs have no presentation or control adapter.
Geometry, images, rendering materials and fixture states are illustrations.

The integrated workspace includes light/dark appearance, persistent spatial
context, contextual inspection, non-modal view controls, two-axis touch rotation,
keyboard alternatives and an SVG fallback. The December 1 production refinement
adds the current opening, laboratory presentation and an exposed exploded-view
control. [UI 014](frontend/docs/ADR-UI-014-production-source-recovery.md) records
its source recovery; [the integration review](docs/qa/publication-20261206/REVIEW.md)
records fresh tests and exact public-file comparisons. Original authoring provenance
for that refinement remains unavailable; recovered bytes are identified as such.

A stale film-dialog reference in the Escape handler is corrected in the repository;
that fix remains undeployed. This repository update does not deploy the site. Native phone/pinch, assistive
technology and representative performance acceptance remain open. Earlier
[spatial](frontend/docs/ADR-UI-007-spatial-instrument.md),
[aperture](frontend/qa/REVIEW-APERTURE-2026-11-23.md) and
[mobile](frontend/qa/RELEASE-MOBILE-2026-11-23.md) decisions and QA are retained
as dated records, not fresh acceptance of the current design.

Research and UI use separate worktrees; setup owns launch configuration. The
[handoff](docs/SESSION_HANDOFF.md) and [coordination record](docs/COORDINATION.md)
identify current ownership. The [diagram review](docs/qa/readme-20261206/REVIEW.md)
provides accessible Mermaid sources and rendered SVG/PNG copies.

## Local operation

The [operating guide](docs/SESSION-OPERATIONS.md) records setup's approved launch,
resume and continuity behavior. Daniel selected full access / YOLO on 16 November
2026. The installed canonical launcher supplies runtime overrides; historical
client snapshots do not describe that effective mode. Setup retains ownership of
launchers, MCP and global configuration.

Launch compatibility is owned by setup. The November version mismatch is a
dated observation, not a fresh check of the installed client. Read the canonical
setup handoff and operating guide named in the [lane handoff](docs/SESSION_HANDOFF.md)
for current launch status; this research/publication update changes no launcher or pin.

```sh
cartancodes --check            # local preflight; starts no model
cartancodes resume --check     # inspect the research resume plan
```

The canonical `cartan-codex` and `cartan-claude` names and compatibility aliases
accept lane, resume and check arguments. See the operating guide for actual
session entry, authentication, version checks and continuity. Integration does
not restart or reconfigure an existing session.

## License

Original CARTAN code, documentation, synthetic fixtures and research output are
available under [Apache-2.0](LICENSE), copyright 2026 Daniel Wahnich. Supplied
concept media, brand assets and third-party works retain separate rights.
[Licensing scope and attribution](LICENSING.md) explains the boundary.
