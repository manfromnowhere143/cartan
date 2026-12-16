# CARTAN

**Spacecraft designed to evolve.**

CARTAN investigates spacecraft that can acquire useful physical capabilities
through successive changes after launch. That includes replacing functional
modules, adding capabilities and renewing the power, thermal, communications or
control infrastructure that makes further evolution possible.

The central engineering question is how to make each change while preserving
required services, maintaining a feasible recovery path and retaining only the
engineering evidence whose assumptions still hold. Physical architecture and
change assessment must be designed together. Conservation, degradation, finite
resources and full lifecycle cost constrain every proposed capability gain.

This repository contains architectural decisions, mathematical derivations,
executable analytical models, retained software studies and a visual laboratory.
The mission is selected; physical feasibility, original contribution and comparative
advantage remain research questions. No physical prototype or flight capability
is established by these artifacts.

[Founding architecture](research/decisions/ADR-009.md) ·
[Catalogue uncertainty and acceptance](research/successor/decision-radius/README.md) ·
[Post-repair images](research/successor/servicing/README.md) ·
[Acquisition decision](research/decisions/ADR-020.md) ·
[Missing and unreliable references](research/successor/reference-loss/README.md) ·
[Hubble image comparison](research/successor/exposure-replay/README.md) ·
[Calibration transfer](research/successor/calibration-transfer/README.md) ·
[First usable image](research/successor/image-registration/README.md) ·
[Service requirements](research/decisions/ADR-014.md) ·
[Support and reference transfer](research/foundations/minimum-support/README.md) ·
[Renewal foundations](research/foundations/renewability/README.md) ·
[Executable renewal](research/foundations/renewal-boundaries/README.md) ·
[Inverse renewal design](research/foundations/inverse-renewal/README.md) ·
[Physical support comparison](research/foundations/physical-support/README.md) ·
[Support/reference checks](research/foundations/minimum-support/verification.json) ·
[Research record](research/README.md) ·
[Inspect the observatory](https://cartan.danielwahnich.dev/evolution/) ·
[Read the illustrated research](https://cartan.danielwahnich.dev/research/) ·
[Reproduce the site](frontend/evolution/README.md#reproduce-from-the-project-root) ·
[Continue the work](docs/SESSION_HANDOFF.md)

[![Exploded concept illustration of the observatory, with the second imager, processor, reference frame and heat rejection assembly labeled.](frontend/qa/inspection-20261215/pairs/current-assembly.jpg)](https://cartan.danielwahnich.dev/evolution/?view=assembly&step=3)

*Proposed observatory, shown after the second imager is added.* [Isolate the imager](https://cartan.danielwahnich.dev/evolution/?view=assembly&step=3&part=sensor)
and [test what the reference points can reveal](https://cartan.danielwahnich.dev/evolution/?view=laboratory&study=alignment).
The drawing illustrates the question. The calculation uses an independent geometric model.

## Current position — 16 December 2026

[ADR-009](research/decisions/ADR-009.md) establishes cumulative physical capability
evolution as the founding mission. [ADR-008](research/decisions/ADR-008.md) selects
a persistent civilian imaging host as the first reference; [ADR-010](research/decisions/ADR-010.md)
compares mathematical formulations and makes utility renewal and service continuity
explicit. [ADR-011](research/decisions/ADR-011.md) compares physical organizations
and conditionally retains renewable service domains with selective sharing as an
option. [ADR-012](research/decisions/ADR-012.md) requires each accepted change to
leave an attainable path to the next required renewal. Temporary overlapping
utility paths are a candidate mechanism for a physical comparison.
[ADR-013](research/decisions/ADR-013.md) investigates the physical conditions
for repeated transformation before choosing the organization that implements them.
No permanent core, single body or renewable-domain layout is assumed. The first
experiment is an instrument for this research, not the limit of the architecture.

| Work | Finding or decision | Engineering consequence |
|---|---|---|
| [Can the catalogue change an acceptance decision?](research/successor/decision-radius/README.md) | Replaying the same images with plausible changes to stellar motions reversed the trial decision in each direction. | Seek an independent position for each decisive star before collecting more images against the same catalogue. |
| [Images after a repair](research/successor/servicing/README.md) | In 35 Hubble exposures of six star clusters, three supported a check across both detectors at once. In 12 of 15 individually covered chip cases, shifts within the catalogue sensitivity test could reverse which calibration led. | Budget independent checks across the field and time to restore service before releasing the incumbent. |
| [Individual Hubble images](research/successor/exposure-replay/README.md) | Wider reference spacing improved the worst prediction in 19 of 21 model comparisons and only 9 of the same 21 image comparisons. Another 39 cases lacked the required evidence. | Keep both layouts available. Record which stars can actually be used and where the correction can be checked. |
| [Missing and unreliable references](research/successor/reference-loss/README.md) | One missing reference and one wrong report can leave a regular nine-point grid with no uniform quadratic error bound. An irregular design restores a finite bound at high sensitivity to error. | Check both whether the field can be identified and how much ordinary error can grow. A single correction cannot authorize the handover. |
| [Calibration across a change](research/successor/calibration-transfer/README.md) | With two published Hubble calibration models, spreading the same nine simulated references farther apart reduced the worst quadratic fit discrepancy by 38.4%. Losing a row left six points and no unique quadratic. | Check the geometry, uncertainty and availability of references before relying on an image correction. The model comparison alone cannot establish exposure accuracy. |
| [First usable image after renewal](research/successor/image-registration/README.md) | A local support moves less at its tip yet can point less accurately. Changing the wall thickness or correcting against other features can reverse the choice or make it irrelevant. | Test ordinary image correction and joint rotation before choosing hardware. The comparison covers one coordinate of one feature. |
| Physical support comparison | The selected long aluminum support cannot provide the declared continuous thermal service. Graphite and compact conventional brackets remove the separated shared design's apparent bulk-mass saving. | Separate mechanical reach from thermal transport; measure complete fittings, deployment, recovery and support renewal before selecting sharing. This is a conditional design rejection, not physical validation or a new mechanism. |
| Independent foundations: inverse design | A finite support-capacity bound survives any intervention that leaves its limiting restoration and consumption relations unchanged. Added support must include its own renewal demand. | Compare physical changes to the limiting account. Established duality supplies an exclusion test; it does not establish a minimum-cost viable architecture. |
| Independent foundations: executable renewal | Equal renewable fractions and equal nominal maintenance load can have opposite sustained-renewal feasibility. | Require an executable schedule for renewing the support itself. The counterexample applies established scheduling theory; it is not a new theorem or a hardware result. |
| Minimum support, ADR-014 | Power continuity, task observability and usable calibration margin are different requirements. | Compare overlapping support/reference handover against ordinary migration; retain a failed-commissioning branch. No hardware winner is selected. |
| Frontier review and CPR-0 | Civilian instrument host and a ground processing-cassette reference selected. A compression-only replacement product is rejected on present evidence. | Compare useful mission output against software/FPGA updates, headroom, ordinary replacement and distributed alternatives. |
| Evolution architecture, ADR-009 | Functional changes and renewal of limiting infrastructure belong to the same mission. | Essential services must persist as required; their hardware need not remain permanent. |
| Successive-change calculation, ECA-1 | Endpoint-only and part-identity-only reasoning are insufficient. Conventional measurement ties the finite optimal selector. | Track transition conditions, installation history and evidence applicability; retain the simpler method when it suffices. |
| Utility-renewal calculation, ECA-2 | Exchange survival does not guarantee commissioning within resource budgets. More thermal conductance cannot repair an energy deficit. | Budget preparation, completion and recovery; constructed supported cases have zero abort-buffer margin. |
| Physical architecture, ADR-011 / ECA-3 | Sharing reduces area for uneven loads; its first-upgrade saving disappears after both loads increase. A conventional shared bypass also sustains the modeled renewal. | Retain renewable service domains conditionally; require sharing to earn its overhead. Close geometry, isolation, service and lifecycle budgets before choosing hardware. |
| Renewal across generations, ADR-012 | Finite reserves cannot cover unbounded replenishment delays. Successive changes must preserve access and the reserves needed for the next obligation. | A four-part design packet specifies conditional physical bounds, lifecycle break-even, critical measurements and an unbuilt demonstrator. No numerical hardware or cost advantage is inferred. |
| Renewal foundations, ADR-013 | Energy consistency alone does not establish an executable change. Missing prerequisites can prevent recovery; a restricted alternating-renewal model preserves service without retaining original provider identities. | Establish actual support operations before choosing a physical organization. These are scoped applications of established mathematics, not a new physical law or a hardware result. |
| Earlier minimum-support investigation, retained in ADR-014 | ISS servicing records distinguish service preservation from recovery. A removable common power connection remains a cut despite additional upstream sources. | Retain the shared-cut constraint while accounting for induced failures, capability gains and finite logistics. The support/reference decision extends this result without establishing a hardware winner. |
| Earlier retention and RCA-1 | Ordinary recovery suffices in SYN-RC-1; some decisions need behavior, others absolute physical scale. No retention archive is admitted. | Preserve null findings and decision-specific calibration requirements. |
| [Visual laboratory](#visual-laboratory) | The Observatory connects the assembly to three worked questions about time, heat and alignment. Research links each finding to its assumptions and sources. | The build checks the study inputs against a fixed research revision. The earlier exchange viewer keeps its separate synthetic fixture. |

[ADR-019](research/decisions/ADR-019.md) follows a camera after its
electronics and power supply were replaced in orbit. One field met our
trial 25 milliarcsecond limit within 900 seconds using an ordinary image
correction. Another missed the error limit. For four fields the pair of
detectors never supplied enough evidence to decide. Exposure end leaves
processing and recovery time unmeasured.

[ADR-021](research/decisions/ADR-021.md) asks how much the catalogue
would have to change to alter those decisions. Repeating the entire
measurement with a change to just one star’s proper motion brought
NGC 6426 inside the limit. A separate change took IC 4499 outside.
These are sensitivity tests on real images. The true sky errors remain
unknown. The [independent check calculation](research/successor/decision-radius/README.md)
identifies the two stars and the precision needed to confirm each
verdict if their positions agree with the catalogue.

[![One star’s motion changes the NGC 6426 maximum from 32.564 to 24.874 mas. A separate change moves IC 4499 from 19.501 to 25.113 mas.](research/successor/decision-radius/decisions.svg)](research/successor/decision-radius/README.md)

The [search experiment](research/decisions/ADR-020.md) illustrates the
difference between finding more stars and checking the whole field. In
the design example below the larger search found 32 check stars in place
of one. Each detector still had a quadrant without an independent check.
The new trigger added no covered images in five further fields.

[![Measured star positions in NGC 6426 show an unchecked quadrant on each chip despite the additional matches.](research/successor/servicing/positions.svg)](research/successor/servicing/DESIGN-FIELD.md)

[ADR-017](research/decisions/ADR-017.md) takes the calibration question
to **individual Hubble images**. Six exposures were set aside for engineering
checks. On the remaining 30, each camera chip had to supply nine reference
stars for both layouts and enough other stars to test the correction near
the edges. Only 21 of 60 cases met every condition. In those cases the
wider layout helped much more often on the simulated displacement field
than on the measurements. The [image record](research/successor/exposure-replay/README.md)
keeps the failed associations and incomplete coverage visible.

[![On the same star positions, wider spacing helped 19 times on the model and nine times on measured image offsets. The other 39 planned comparisons are marked incomplete.](research/successor/exposure-replay/positions.svg)](research/successor/exposure-replay/README.md)

[ADR-018](research/decisions/ADR-018.md) asks what a fit can conceal.
A missing report leaves a known gap. A wrong report can make two different
corrections look equally consistent with the readings.
[An exact example](research/successor/reference-loss/README.md) shows
how much uncertainty remains even if every other reading is perfect.
The next physical question is whether an independent reference can bound
that uncertainty before the next image is due.

[ADR-016](research/decisions/ADR-016.md) asks how much of a calibration
can survive a change. A [two-dimensional comparison](research/successor/calibration-transfer/README.md)
uses fitted Hubble camera models from before and after Servicing Mission 4.
Changing where the same nine references lie moves an ordinary quadratic fit
from above to below the best possible affine error. The [proof](research/successor/calibration-transfer/PROTOCOL.md)
covers the full detector between samples. These are simulated readings of
published models. The [exposure comparison](research/successor/exposure-replay/README.md)
checks what happens when the available positions and readings come from images.

[![Nine simulated reference features on Hubble calibration fields. Increasing their separation reduces the largest discrepancy from 0.02757 to 0.01699 nominal pixels.](research/successor/calibration-transfer/spacing.svg)](research/successor/calibration-transfer/README.md)

[ADR-015](research/decisions/ADR-015.md) asks whether two channels can locate
the same feature on the first scheduled pass after a change. A 22 mm local
bracket gives less projected error than the 60 mm shared support for a pure
force. A small uncertain turning load reverses that result. The boundary moves
again when both designs can redistribute the same mass. The
[comparison](research/successor/image-registration/README.md) retains all three
cases and the [ordinary calibration alternative](research/successor/image-registration/REFERENCE.md).
No joint or image residual has been measured.

The [physical design screen](research/foundations/physical-support/RESULT.md)
compares dimensioned support and heat paths against ordinary local bypasses.
Its strongest negative result is that a tube meeting the stated ideal bending
criterion carries only 1.43 W within the selected thermal limit, against a 100 W
requirement. A separate short shunt avoids that obstruction, but competent
conventional graphite paths and compact supports remove the apparent bulk-mass
advantage. Complete hardware remains unmeasured; no spacecraft winner is selected.

The [inverse-design continuation](research/foundations/inverse-renewal/RESULT.md)
identifies changes that cannot remove a specified support-capacity obstruction and
accounts for the added helper's own renewal. Existing co-design and supportability
methods remain strong precedents; physical costs and executable alternatives are
still needed before choosing a minimum intervention.

The [independent foundations result](research/foundations/renewal-boundaries/RESULT.md)
rejects a universal classifier based on the fraction of renewable dependencies.
Locally renewable capabilities can compete for the same servicing resource so
that their deadlines leave no sustained schedule. This adds a timing constraint
to ADR-014's support and observation requirements; it does not replace them.

[ADR-014](research/decisions/ADR-014.md) now constrains the physical design:
**continuous power and connectivity do not ensure usable service through renewal.**
The [derivation](research/foundations/minimum-support/service-overlap.md) shows when
surviving observations can constrain the service quantity that matters. Arbitrarily
many collinear reference points cannot resolve an off-axis task; a task invariant
to that ambiguity needs no extra sensing. Full mathematical rank can still leave
unacceptable error. These are established mathematical principles applied to
renewal, not claimed new theorems.

The [exact checks](research/foundations/minimum-support/verification.json) retain
both failures and valid constructions, including shared-carrier losses and a finite
rotation with indistinguishable noisy observations. The resulting
[architecture comparison](research/foundations/minimum-support/architecture-comparison.md)
examines overlapping support and calibration, whole-service migration, external
support and a fixed backbone. The power-cassette candidate remains a subsystem
study; it cannot establish complete recursive renewability by itself.

The [reliability boundary](research/foundations/minimum-support/reliability-boundary.md)
separates identical maintenance from capability acquisition, failed commissioning
from mission loss, and finite supply from unlimited replacement. NASA's ISS
K-factor and MaRS records do not provide CARTAN failure rates. Relevant primary
[methods and limitations](research/foundations/minimum-support/continuation-sources.md)
are recorded explicitly. No architecture winner, physical prototype or originality
claim is established. Next close a joint physical and service-accuracy envelope
against competent migration and servicing alternatives; [the continuation brief](docs/ADR-014-HANDOFF.md)
preserves that scope.

The [foundations investigation](research/foundations/renewability/principles.md)
now asks which usable resources, prerequisites, geometry, information and timed
obligations make repeated transformation possible. A bounded exact check compares
an alternating-renewal condition with finite-state cycle analysis. It does not
establish the physical mutual-support operation assumed by that model. The next
discriminator is whether a candidate can renew its previously relied-upon support
and still perform another useful change, including all remaining fixed dependencies.

The earlier [physical envelope](research/successor/generations/physical-envelope.md)
and [lifecycle boundary](research/successor/generations/lifecycle-envelope.md) are
analytical, with explicit assumptions. The
[measurement budget](research/successor/generations/measurement-budget.md) and
[demonstrator protocol](research/successor/generations/demonstrator.md) identify
what could resolve the architectural choice. Workload, contact transport, power
handover, access, complete service time and costs remain unmeasured. Integrated
headroom, software changes, shared bypasses, staged deployment, whole replacement
and fractionated capability can still win. [The roadmap](research/ROADMAP.md)
identifies the next consequential measurements.

## Physical principles before architectural organization

The [new derivation](research/foundations/renewability/principles.md) begins with
functional obligations and allowed external exchanges. It separates conservation
and usable work from the prerequisites and causal policies needed to execute a
change. Port-Hamiltonian models, changing graphs, dependency invariants and recursive
feasibility all have substantial prior art. The [method review](research/foundations/renewability/sources.md)
also examines construction demonstrations and competing thermodynamic arguments.

An emptied set of mutually required tools cannot restore itself within an action
catalogue that requires one of those tools to begin. This is an established Petri-net
result. Conversely, a restricted model permits providers to renew one another in
turn without any original provider surviving permanently. Its physical support,
transfer, supply and lifetime assumptions must be demonstrated; a shared fixture
or backbone can invalidate them. Neither energy nor component count alone decides.

This broadens the research beyond the current spacecraft layout while retaining
the spacecraft mission. Fixed cores, conventional redundancy, external servicing,
distributed handover and construction from supplied parts remain competing answers.
No new law, universal self-renewal capability or original theorem is claimed.

### Renewable parts still need an executable schedule

In a unit-duration, single-resource model, an operation required every two slots
and another every three leave no interior slot for a third operation. Inserting
that operation forces its neighboring slots to contain the first operation,
leaving the second absent from a required three-slot window. This is an established
pinwheel scheduling obstruction, independently derived in
[the result](research/foundations/renewal-boundaries/RESULT.md).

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
    accTitle: Equal renewable fractions can have opposite renewal feasibility
    accDescr: Mathematical witnesses assume one exclusive servicing resource, unit-duration operations and adequate external supplies. All three capabilities are locally renewable. Periods 2, 3 and 12 have no sustained schedule: any interior third action X forces A on both sides, leaving no B in that three-slot window. Periods 2, 4 and 6 admit the repeating schedule A B A C. Both have nominal load 11/12. This is an application of established scheduling theory, not physical validation.
    H["Same local renewable fraction: 1<br/>Same nominal workload: 11/12<br/>One shared servicing resource"]
    H --> I["Deadlines: 2, 3, 12 slots<br/>No sustained renewal schedule"]
    H --> J["Deadlines: 2, 4, 6 slots<br/>A B A C can repeat"]
    I --> P["An interior third action X forces<br/>A · X · A<br/>B misses its three-slot window"]
    J --> Q["Actual repeat gaps<br/>A: 2 · B: 4 · C: 4<br/>Each deadline is met"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef valid fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef refuted fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class H model;
    class I,P refuted;
    class J,Q valid;
```

[Full-size diagram](docs/qa/foundations-integration-20261210/deadlines.svg) · [PNG](docs/qa/foundations-integration-20261210/deadlines.png)

Extending the third capability's life does not open a maintenance window in the
first case. A longer service reserve for another capability or genuinely independent
support can change feasibility. The [exact checks](research/foundations/renewal-boundaries/verification.json)
also retain a 13-slot successful prefix that cannot continue indefinitely.
Finite demonstration, deterministic renewal and stochastic survival remain
different claims. The [primary-source assessment](research/foundations/renewal-boundaries/SOURCES.md)
records prior art and review limits. The proposed physical comparison must use
measured durations and service reserves, including conventional alternatives;
these integer witnesses are not spacecraft parameters.

### Which architectural intervention can remove the obstruction?

The [inverse-design result](research/foundations/inverse-renewal/RESULT.md) asks
which physical relation an intervention must change. If required useful operations
consume a bounded support account and every available renewal leaves that account
unchanged or depleted, finite reserves impose a finite bound on future changes.
An intervention must restore the consumed capacity, remove its necessary consumption,
or establish a continuing supply. A finite visit can have a lasting effect when it
installs such a change; adding only finite capacity cannot do so.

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
    accTitle: An intervention must change the limiting support balance
    accDescr: Conditional physical balance result. Required useful changes consume a bounded support account that available renewal operations cannot replenish. Finite reserves permit only a finite number of changes. A candidate intervention changes restoration, necessary consumption or ongoing supply. Include the added support's own renewal, then prove access, reference quality, timing and causal continuation. This is an established duality-based exclusion, not a physically verified minimum-cost design.
    Q["Required useful changes<br/>Consume a support account"] --> W["Available renewal operations<br/>Cannot replenish that account"]
    W --> R["Same restoration relations<br/>Finite reserves or finite help<br/>Finite transformation bound"]
    W --> I["Candidate intervention<br/>Change restoration or consumption<br/>Or provide continuing supply"]
    I --> H["Include helper renewal<br/>What support does it consume?"]
    H --> V["Prove the complete physical path<br/>Access · reference · timing · recovery"]
    V --> C["Compare complete burden<br/>Conventional designs remain candidates<br/>No hardware minimum established"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class Q,W,R model;
    class I,H,V,C open;
```

[Full-size diagram](docs/qa/inverse-renewal-20261210/intervention.svg) · [PNG](docs/qa/inverse-renewal-20261210/intervention.png)

Added support brings its own renewal demand. A favorable primary-only balance can
fail when renewing the helper consumes primary capacity. The derivation gives an
exact feedback boundary for a restricted balance model; access, deadlines,
observability and service continuity still require separate proof.

A retained contact or wear surface illustrates the physical question: compare a
replaceable insert, reconditioning, a different load path and conventional external
support. Include renewal of the seating and support used for each alternative.
[Prior-art review](research/foundations/inverse-renewal/SOURCES.md) identifies close
spacecraft supportability and control co-design precedents. These results use
established duality and matrix methods; no new theorem, minimum-cost hardware or
advantage over conventional engineering is established. The
[committed architecture handoff](research/foundations/inverse-renewal/ARCHITECTURE-HANDOFF.md)
specifies the physical inputs needed to make that comparison decisive.

## Physical architecture: transferring support has a cost

The [new packet](research/foundations/physical-support/README.md) investigates one
physical operation: renew an operating payload's carrier, restore its primary
support, renew the temporary helper's wear parts and then perform another change.
The [frontier assessment](research/foundations/physical-support/SOURCES.md) treats
ARMADAS, MIT recursive assembly, NOM4D and multifunctional interfaces as substantial
prior art. Temporary support and conduction mathematics are also established.

For the declared four-bay, 100 W, 10 K comparison, a 500 mm aluminum support tube
cannot also be the sole cooling path. A separate 100 mm graphite shunt is a more
credible candidate, but ordinary short bypasses use graphite too. After replacing
an unnecessarily stiff baseline bracket with a compact one, the shared design is
26–61 g heavier in the ideal bulk account. Complete clamps, adapters, deployment
and renewal hardware can reverse that small difference in either direction.
This is a conditional comparison, not a measured advantage or uncertainty interval.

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
    edgeLabelBackground: "#ffffff"
  flowchart:
    curve: linear
    nodeSpacing: 26
    rankSpacing: 34
    padding: 12
    htmlLabels: true
---
flowchart TB
    accTitle: A shared support must earn its complete physical burden
    accDescr: Conditional dimensioned design screen, not a hardware demonstration. A 500 millimeter aluminum tube meets the selected ideal bending criterion but conducts only 1.43 watts within a 10 kelvin limit against a 100 watt requirement. Separate short heat transport avoids that obstruction. Graphite and compact conventional brackets remove the apparent shared bulk-mass saving. Measure complete support, contacts, recovery and helper renewal; fluid transport and service migration may win.
    R["Declared physical service<br/>Four bays · 100 W heat · 10 K limit<br/>400 N handling load"] --> L["Long shared solid path<br/>500 mm mechanical and thermal reach"]
    L --> X["Reject selected tube as sole cooler<br/>Ideal heat transport: 1.43 W<br/>Required: 100 W"]
    R --> S["Separate the paths<br/>500 mm support · 100 mm heat shunt"]
    S --> C["Competent conventional comparator<br/>Short graphite paths · compact brackets<br/>Shared bulk saving disappears"]
    C --> M["Measure complete assemblies<br/>Contacts · joints · net hardware burden<br/>Recovery · helper renewal · next change"]
    M --> A["Retain alternatives<br/>Local bypass · fluid or heat pipe<br/>Service migration"]
    classDef bounded fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef rejected fill:#fff0e9,stroke:#a75b36,color:#63381f,stroke-width:1.6px;
    classDef pending fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class R,L,S bounded;
    class X,C rejected;
    class M,A pending;
```

[Full-size diagram](docs/qa/physical-support-20261210/comparison.svg) ·
[Dimensioned geometry](research/foundations/physical-support/geometry.svg) ·
[Conditional overhead curve](research/foundations/physical-support/overhead.svg)

The [proposed experiment](research/foundations/physical-support/PHYSICAL-PROTOCOL.md)
first measures a complete short thermal assembly and actual joint compliance.
Only a surviving candidate warrants a service-preserving exchange, rejected
commissioning/recovery branch, helper renewal and second exchange. The radiator,
cold bus, anchors, service station, reference and finite supply remain explicit
boundaries. No original mechanism or full recursive spacecraft renewal is established.

## Architecture for cumulative evolution

One retained physical candidate is coarse functional modules organized into
characterized resource domains. A domain may bound selected consequences of a
change; it cannot make heat, momentum, electrical coupling, timing or shared
capacity disappear. Local compatibility and global obligations remain separate.
Fixed integrated spacecraft, planned headroom, shared utilities, whole replacement
and fractionated capability remain alternatives capable of winning.

The [foundations](research/successor/evolution-foundations.md) and
[renewal derivation](research/successor/renewal-analysis-2026-12-10.md) describe a
system whose topology, governing dynamics, physical state, installation history,
uncertainty and requirements can change. State transfer must account for incoming
or removed mass, energy and momentum. Evidence has a domain of applicability;
restoring a part number does not necessarily restore its prior calibration.

Three responsibilities define the proposed architecture:

| Responsibility | Obligation |
|---|---|
| Physical infrastructure | Supply useful capability and preserve required services through characterized connections and renewable resource paths. |
| Engineering assessment | Establish conditional operating and transition envelopes from physical models, observations, uncertainty and applicable evidence. |
| Change execution | Observe actual progress, handle interruption and reach an accepted operating, isolated or recovery state. |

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
    accTitle: Physical obligations determine the candidate architecture
    accDescr: Useful service and future changes determine the physical limits, prerequisites and information needed for executable renewal. A removable common power cut requires support across the boundary. ADR-014 adds usable reference handover. Independent foundations show that renewable fractions and nominal maintenance load do not guarantee a recurring schedule. Compare physical interventions against these constraints, including the support capacity consumed by renewing added helpers. The dimensioned dry-support comparison rejects the selected long cooling path and finds no shared bulk advantage against compact conventional bypasses. This is a research formulation, not an implemented self-renewing system.
    M["Functional obligations<br/>Useful service · required future changes"] --> P["Physical limits<br/>Usable resources · geometry · transfer dynamics"]
    M --> H["Transformation prerequisites<br/>Support · access · tools · observations"]
    P --> C["Current analytical constraint<br/>A removed common power cut needs<br/>support beyond it or service migration"]
    H --> L["ADR-014 / analytical design constraint<br/>Usable service and reference handover<br/>Compare migration and external support"]
    M --> D["Independent timing constraint<br/>Renewable fraction and nominal load<br/>do not guarantee a renewal schedule"]
    C --> A["Executable causal policies<br/>Service · deadlines · recovery · next change"]
    L --> A
    D --> A
    A --> X["Compare physical interventions<br/>Change limiting restoration relations<br/>Include helper renewal and complete burden"]
    X --> Q["Physical design screen<br/>Long dry cooler rejected in declared envelope<br/>Compact conventional support erases bulk saving"]
    Q -->|"Surviving candidate"| N["Measure and attempt falsification<br/>Include renewal of the support itself"]
    X -->|"Unresolved or refuted"| I["Revise the design or requirement<br/>Retain the result"]
    N -. "New evidence changes the feasible choices" .-> A
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class M,P,H,A,X,N model;
    class I,Q open;
```

[Full-size diagram](docs/qa/physical-support-20261210/foundations.svg) · [PNG](docs/qa/physical-support-20261210/foundations.png)

For operational semantics, ADR-010 selects hybrid physical models with bounded
uncertainty. Conservation-based subsystem models provide the physical basis;
contracts summarize established bounds. Probabilistic planning remains an
alternative when its distributions and losses can be justified. These choices
assign mathematical roles; they do not introduce a universal software platform.

The derivation includes finite-consumable limits, a common stability functional
for a restricted passive thermal network and a continuous uncertainty enclosure
for a scalar thermal transient. These are scoped analytical tools, not claims
of new general theorems or a computed spacecraft viability kernel. Sustained
renewal requires explicit external resource flows; finite closed stocks do not
support unlimited irreversible changes.

## Physical architecture: sharing must earn its cost

[ADR-011](research/decisions/ADR-011.md) compares integrated headroom, shared
renewable utilities, independent domains, fractionated spacecraft and selectively
coupled domains. These families overlap: a shared utility can be segmented or
bridged during service. No architecture is made to fail merely by its label.

[ECA-3](research/successor/eca3/README.md) derives a two-node radiative trade. At
its nominal boundaries, a 5 W/K cross-tie reduces the area needed for either first
upgrade from 0.789 to 0.624 m². Once both loads increase, every candidate needs at
least 0.789 m². Under the adverse emissivity/absorbed-flux bounds, that floor rises
to 1.046 m². These are constructed constraint boundaries with no engineering
margin; watts have not been calibrated to useful imaging performance.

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
    accTitle: A choice of first upgrades does not guarantee cumulative growth
    accDescr: ECA-3 is a constructed thermal calculation. For either 160 and 80 watt load placement, ideal pooling needs at least 0.592 square metres and independent domains 0.789. After both loads reach 160 watts, every candidate needs at least 0.789 square metres under the same nominal boundaries. These are zero-margin constraints, not flight hardware performance or a complete architecture ranking.
    M["Same thermal boundaries<br/>320 K ceiling · declared environment"] --> F["First upgrade<br/>Either payload grows: 160 + 80 W"]
    F --> P["Ideal pooled lower bound<br/>0.592 m² effective area"]
    F --> I["Independent domains<br/>0.789 m² effective area"]
    P --> S["Second upgrade: 160 + 160 W<br/>Every candidate needs at least 0.789 m²"]
    I --> S
    S --> C["Architectural consequence<br/>Include renewal and growth of limiting utilities"]
    C --> L["Conditional research result<br/>Geometry, service and full overhead still decide"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class M,F,P,I model;
    class S,C evidence;
    class L open;
```

[Full-size diagram](docs/qa/architecture-20261210/physical.svg) · [PNG](docs/qa/architecture-20261210/physical.png)

Local renewal sustains the modeled service, and a shared utility with a temporary
radiator also succeeds. The decision is to retain renewable service domains as a
working decomposition, with selective sharing added only when it earns its full
burden. No component, complete spacecraft or lifecycle cost winner is selected.
The [source review](research/successor/architecture-sources-2026-12-10.md) identifies
substantial prior art in changeability, future configuration trades and modular
thermal infrastructure; “evolutionary reachability” is not claimed as an invention.

## Renewal across generations

An endpoint with more capability may have consumed the space, access or reserve
needed for the following change. ADR-012 therefore evaluates a sequence under a
declared family of future requirements. Decisions use information available at
the time; neither CARTAN nor its comparators may know the held-out demand sequence.

The [physical derivation](research/successor/generations/physical-envelope.md)
establishes necessary demand/delivery and interruption limits, plus a restricted
construction: retain old or temporary support, establish the new utility under
load, then remove the old utility while preserving the next renewal's conditions.
This construction can support finite repetition when its assumptions are renewed.
It is not a guarantee of unlimited growth or a new mathematical theory.

A fixed-capacity bridge can itself become a bottleneck as established service
grows. The design must account for renewing that support too, or use partitioning,
external assistance or whole-service handover. Fixed mounts, interface faces and
other dependencies remain explicit limits of the first demonstrator.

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
    accTitle: Proposed renewal sequence preserves service and the next change
    accDescr: This unbuilt demonstrator has a protected service and a mutable capability. An old or temporary utility sustains service while its successor is installed and established under load. Removal requires a feasible terminal state with reserve and access for the next admitted change. Unresolved commissioning preserves the return path. No physical result is claimed.
    S["Established service<br/>Old utility supports required output"] --> C["First useful capability change<br/>Preserve service and renewal access"]
    C --> U["Renew a limiting active utility<br/>Retain old or temporary support"]
    U --> T["Establish new support under load<br/>Measure continuity and physical margins"]
    T -->|"Established within bounds"| N["Accept new utility<br/>Retain next-renewal reserve and access"]
    T -->|"Insufficient or unresolved"| R["Withhold removal or restore<br/>Use the bounded return path"]
    N --> G["Second useful capability change<br/>Demand revealed after initial design"]
    G -. "Re-establish conditions before each renewal" .-> U
    R --> S
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class S,C,U,T,N,G future;
    class R open;
```

[Full-size diagram](docs/qa/generations-20261210/renewal.svg) · [PNG](docs/qa/generations-20261210/renewal.png)

The proposed ground apparatus uses two useful service channels, accessible thermal
paths and independently protected power entries. At least one renewal must change
a utility actually supporting the protected active service. Manual execution can
test that physical question before robotics is justified. Actual unit limits,
dimensions and calibrated measurements are still needed for a build design.

The [cost comparison](research/successor/generations/lifecycle-envelope.md) gives an
explicit boundary: discounted savings from successive events must exceed the initial
premium and other lifecycle burdens. A no-growth case can favor conventional
hardware; sufficiently small discounted savings never repay the premium. No prices
or demand probabilities are invented to select a winner.

The [source review](research/successor/generations/sources.md) includes Hubble's
support-system renewal, established multi-step changeability methods, 2026 ISAM
hardware, the reported orbital assembly demonstration, December servicing research
and component documentation. These precedents inform the design and constrain its
claims. The proposed laboratory test could establish a specific continuity and
resource result; it would not validate orbital radiation, lifetime or flight safety.

## The first reference and the complete service operation

[CPR-0](research/successor/reference-mission-2026-12-10.md) is a ground research
reference for an imaging host with two coupled payloads and replaceable processing
cassettes. Its first electronics comparison names Jetson Orin Nano 8 GB
`P3767-0003` and Orin NX 16 GB `P3767-0000` on a `P3768-0000` carrier, exchanged
as a prepared cassette. This is a design reference, not acquired hardware,
space-qualified electronics or a claimed customer mission. Astrobee remains a
separate public reference.

The [sequence protocol](research/successor/evolution-protocol.md) includes a useful
upgrade, a harmful change, an unresolved change, a second successive upgrade,
restoration and utility renewal. Comparisons include conventional similarity and
dependency-based reassessment, compositional verification, full requalification
and hardware/procedure alternatives. Added instrumentation, mass, power, service
interruption and engineering work belong in the cost accounting.

[ECA-1](research/successor/eca1/README.md) implements an exact finite screen of
shared resources, change history and measurement selection. The conventional
measurement ties the exact selector at cost 2; cheap-first costs 3. The costs and
states are constructed. Neither a new selector nor a physical advantage follows.

[ECA-2](research/successor/eca2/README.md) derives a thermal, energy and buffer
budget through the full operation. In its constructed nominal case, a 0.2 W/K
thermal path survives exchange and the stipulated abort but needs 23.07 s of
commissioning cooldown, exceeding the buffer budget. A stronger path can establish
a conditional envelope; a 20 J energy reserve still cannot support any of the
compared alternatives. All supported rows use the entire abort-buffer allowance.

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
    accTitle: Utility renewal includes commissioning and a reserved abort branch
    accDescr: The ECA-2 reduced model budgets preparation, exchange and commissioning separately from the alternative abort branch. Both branches must fit thermal, energy and buffer constraints. A thermally survivable exchange can still exceed commissioning time. Constructed supported cases have zero abort buffer margin and do not authorize physical operation.
    B["Before the operation<br/>Bound heat, reserve energy and free buffer"] --> P["Prepare<br/>Precool if required; charge pause costs"]
    P --> E["Exchange utility<br/>Essential service continues"]
    E --> C["Completion branch<br/>Restore heat path; cool to readiness"]
    E --> A["Abort branch<br/>Return old utility within reserved allowance"]
    C --> K["Assess both complete branches<br/>Temperature · energy · data service"]
    A --> K
    K --> R["Conditional result only<br/>Model support or unresolved requirement"]
    R --> M["ECA-2 boundary cases<br/>Zero abort-buffer margin; no physical release"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class B,P,E,C,A,K model;
    class R evidence;
    class M open;
```

[Full-size diagram](docs/qa/readme-20261210/diagram-2.svg) · [PNG](docs/qa/readme-20261210/diagram-2.png)

The scalar model is a deliberately restricted calculation with a fixed sink,
constant rates and stipulated abort availability. It establishes neither physical
reconnection nor performance after activation. Its result changes the requirement:
**design the full service envelope before selecting a thermal interface**. Hardware
selection requires geometry, radiation, uncertainty, useful output and actual
physical overhead. The [calculation record](research/successor/eca2/README.md)
contains the comparisons, assumptions and reproducible outputs.

## Earlier foundation: interrupted exchange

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

[Full-size diagram](docs/qa/readme-20261210/diagram-3.svg) · [PNG](docs/qa/readme-20261210/diagram-3.png)

The central hypothesis is that explicit uncertainty can improve recovery when
ordinary sensing, interlocks and competent procedures leave a consequential
ambiguity. The first obligation is to establish that such an ambiguity exists.
An inexpensive sensor, a passive interlock, an operator procedure or a conventional
state machine may resolve it more effectively.

## Implemented research models

Physical truth, observations, commands and inferred belief have separate roles.
Missing, unknown, unmeasured and null values remain distinct from known zero or
false. Each study records its assumptions and keeps the attempted cases, including
contradictions and failures.

The offline studies address separate questions. The abstract exchange model
exercises guarded transitions and separate truth scoring. The certificate module
examines bounded report errors, set intersections and a scalar electrical envelope.
The interface evaluator checks declared actions over possible logical worlds.
The observation module calculates conditional voltage bounds and source
connectivity. The retention fixture constructs complete histories and checks
bounded recovery with a distinct enumerator. RCA-1 checks decision-specific
identifiability and exact inertia bounds under declared calibration assumptions.
ECA-1 examines successive changes and information selection. ECA-2 derives
resource bounds through utility exchange and recovery. ECA-3 compares radiator
architectures. Later studies test support, scheduling and reference requirements.
The site reads selected results from this work. It has no actuator connection.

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
    accTitle: How research results reach the Observatory
    accDescr: Earlier exchange models, the RCA and ECA series, and the foundations studies retain separate assumptions and checks. The Observatory build verifies three records against one research revision. The earlier exchange viewer reads a separate synthetic fixture. The concept drawing supplies no measurements.
    P["Research inputs and assumptions"]
    P --> B["Exchange and retention<br/>Five offline models"]
    P --> E["RCA-1 and ECA-1 to 3<br/>Calibration and resources"]
    P --> S["Foundations<br/>Renewal and support"]
    B --> V["Retained results and checks<br/>Each study keeps its limits"]
    E --> V
    S --> V
    V --> T["Three records verified at build time<br/>ECA-2 · heat paths · reference geometry"]
    T --> U["Observatory calculations<br/>Time · heat · alignment"]
    F["Frozen v1 fixture<br/>Synthetic data"] --> L["Earlier exchange viewer<br/>Illustrative replay"]
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class P,B,E,S model;
    class V,T,U evidence;
    class F,L open;
```

[Full-size diagram](docs/qa/observatory-20261215/paths.svg) · [PNG](docs/qa/observatory-20261215/paths.png)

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

## Preserved findings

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

[Full-size diagram](docs/qa/readme-20261210/diagram-5.svg) · [PNG](docs/qa/readme-20261210/diagram-5.png)

Each study has an identical-core replay with matching input hashes. A replay
establishes repeatability of the recorded computation, not independent scientific
replication. Recovery time, safety benefit, mass, power and economic advantage
remain unmeasured. Hardware and flight validation are separate obligations.

## Earlier physical comparison and evidence gates

[ADR-006](research/decisions/ADR-006.md) preserves the completed retention work
and establishes a successor question: can physical architecture make repeated
capability changes easier to assess at a worthwhile lifecycle cost? ADR-009 now defines the broader founding mission; this earlier comparison
remains a scoped proposal. Existing interfaces must be evaluated before a
proprietary connector is justified.

The [four-arm study proposal](research/successor/first-study.md), RCA-0, separates
hardware effects from verification effects:

| Mounting architecture | Conventional verification | Candidate verification |
|---|---|---|
| Conventional | A: baseline | B: verification contribution |
| Designed for verification | C: hardware contribution | D: combined system |

The earlier candidate is a contained single-axis ground rig with equal-mass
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
    accTitle: From a physical change to a verified image decision
    accDescr: After repair, test both detectors, the search and the exposure clock. A catalogue change reversed two field decisions in separate replays. Delivery and recovery still require an independent trial.
    M["ADR-009 · Mission<br/>Gain useful capabilities<br/>after launch"]
    M --> R["Imaging · 008 and 010<br/>What must the next<br/>image deliver?"]
    M --> J["Renewal · 011 and 012<br/>Can the next change<br/>still be completed?"]
    M --> F["Foundations · 013<br/>Which resources must<br/>survive each change?"]
    R --> B["ADR-014 · Reference<br/>Power alone cannot<br/>preserve calibration"]
    J --> H["Heat and structure<br/>The long tube carries<br/>1.43 W of 100 W needed"]
    F --> I["Time and supplies<br/>Count the work to<br/>renew the helper"]
    B --> A["ADR-015 · Pointing<br/>Resize both supports<br/>at equal mass"]
    H --> A
    I --> A
    A --> K["ADR-016 · Calibration<br/>Which references<br/>remain usable?"]
    K --> E["ADR-017 · Images<br/>Predict the positions<br/>of withheld stars"]
    K --> G["ADR-018 · Recovery<br/>One reference missing<br/>and another wrong"]
    E --> T["ADR-019 · After repair<br/>Check both chips<br/>on the same image"]
    G --> T
    T --> S["ADR-020 · Acquisition<br/>Did the search stop<br/>at its own boundary?"]
    T --> L["Observation clock<br/>How much time remains<br/>after the exposure?"]
    S --> U["ADR-021 · Decision<br/>Two field verdicts<br/>can reverse"]
    L --> U
    U --> C["Independent service trial<br/>Can we deliver on time<br/>and still recover?"]
    C --> Y["If sufficient<br/>Compare field coverage,<br/>blur and full cost"]
    C --> N["If insufficient<br/>Measure joint rotation<br/>and optical drift"]
    Y -.-> P["Proposed sequence<br/>Renew support, recover<br/>and deliver an upgrade"]
    N -.-> P
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    classDef future fill:#f6f8fa,stroke:#788894,color:#334b5b,stroke-dasharray:5 4;
    class M,R,J,F model;
    class B,H,I,E,G,T,S,L,U evidence;
    class A,K,C open;
    class Y,N,P future;
```

[Full-size diagram](docs/qa/radius-20261216/progression.svg) · [PNG](docs/qa/radius-20261216/progression.png) ·
[ADR-020 progression](docs/qa/servicing-20261216/progression.svg) ·
[ADR-018 progression](docs/qa/exposures-20261215/progression.svg) ·
[ADR-016 progression](docs/qa/calibration-20261215/progression.svg) ·
[ADR-015 progression](docs/qa/registration-20261215/progression.svg) ·
[Earlier progression through ECA-1–3 and the support study](docs/qa/physical-support-20261210/progression.svg)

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

[Replay the decision changes](backend/decision_radius/README.md) offline
or start again from the public images. The study retains integer bounds,
separate numerical refits and the catalogue changes for every trial.

[Recompute the post-repair study](backend/servicing/README.md) from the
retained positions. The two offline runs test calibration sensitivity and
the separate search policy. Optional checks start from the public images.

The [image replay](backend/exposures/README.md) checks the withheld-star
comparison from derived positions. The [reference-loss verification](backend/reference_loss/README.md)
reproduces the exact bounds and two calibrations compatible with
the same observation record. Both can run without a new archive query.

The [calibration replay](research/successor/calibration-transfer/REPLAY.md)
verifies the continuous bounds and the reference-loss study using the Python
standard library. The optional FITS audit reads the original archive tables.

The [registration replay](research/successor/image-registration/README.md#reproduce-from-the-repository-root)
checks the numerical result and figure byte for byte and runs the member and
reference tests. The [crossover figure](research/successor/image-registration/crossover.svg)
compares design assumptions. The live illustration remains tied to its own
versioned inputs.

The backend runs with Python 3.11+ and the standard library, without a service or
package installation. From the research checkout, use a new directory for each run.

The [renewal-foundations check](research/foundations/renewability/README.md) is a
separate exact mathematical control, runnable with
`python3 -B research/foundations/renewability/check.py`. It uses normalized examples
and does not add a spacecraft simulator or physical evidence.

The separate [deadline-obstruction check](research/foundations/renewal-boundaries/README.md)
runs with `python3 -B research/foundations/renewal-boundaries/check.py` and
regenerates that packet's deterministic `results.json`. It compares exact
finite-state formulations and direct deadline-window checks; it does not reproduce
the literature's large computer-assisted density theorem or validate hardware.

The [inverse-design check](research/foundations/inverse-renewal/README.md) runs with
`python3 -B research/foundations/inverse-renewal/check.py`. Exact rational controls
compare full and reduced support balances and verify exclusion witnesses, inactive
dependencies and unit invariance. It regenerates the packet's `results.json`; it
supplies no physical coefficients or minimum-cost hardware solution.

```sh
run_dir=$(mktemp -d /private/tmp/cartan-replay-XXXXXX)
python3 -B -m unittest discover -s research/successor/eca1 -p 'test_*.py' -v
python3 -B research/successor/eca1/model.py > "$run_dir/eca1.json"
cmp research/successor/eca1/results.json "$run_dir/eca1.json"
python3 -B -m unittest discover -s research/successor/eca2 -p 'test_*.py' -v
python3 -B research/successor/eca2/model.py > "$run_dir/eca2.json"
cmp research/successor/eca2/results.json "$run_dir/eca2.json"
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
[008](research/decisions/ADR-008.md) selects the imaging reference;
[009](research/decisions/ADR-009.md) establishes cumulative evolution;
[010](research/decisions/ADR-010.md) defines the mathematical and utility-renewal decision;
[011](research/decisions/ADR-011.md) conditionally retains renewable domains;
[012](research/decisions/ADR-012.md) requires service and the next renewal to remain attainable;
[013](research/decisions/ADR-013.md) derives renewal requirements before selecting physical organization;
[014](research/decisions/ADR-014.md) constrains usable support and reference handover.
[015](research/decisions/ADR-015.md) tests image registration and the role of ordinary calibration.
[016](research/decisions/ADR-016.md) asks which corrections and reference layouts can transfer a calibration across the detector.
[017](research/decisions/ADR-017.md) tests those choices on withheld stars in later Hubble images.
[018](research/decisions/ADR-018.md) distinguishes known losses from undetected errors and bounds the ambiguity they leave.
[019](research/decisions/ADR-019.md) checks the timing and accuracy of images from six fields after a physical repair.
[020](research/decisions/ADR-020.md) tests whether to extend a search near its boundary.
[021](research/decisions/ADR-021.md) measures the catalogue change needed to reverse a timed decision.
The independent [foundations decision](research/foundations/renewal-boundaries/DECISION.md)
defines the deadline investigation without selecting a new physical architecture.
The [inverse-design decision](research/foundations/inverse-renewal/DECISION.md)
selects the subsequent physical-intervention question and preserves the distinction
between an exclusion test and an executable sufficient design.

The December 10 [frontier](research/successor/frontier-sources-2026-12-10.md),
[evolution](research/successor/evolution-sources-2026-12-10.md) and
[renewal](research/successor/renewal-sources-2026-12-10.md),
[physical architecture](research/successor/architecture-sources-2026-12-10.md) and
[generations](research/successor/generations/sources.md) and
[foundations](research/foundations/renewability/sources.md) ledgers record primary
NASA/JPL, ISAM, modular-spacecraft, industry and mathematical sources, including
what was read, unavailable or insufficient. Established prior art, vendor reports,
research proposals and measured results remain distinct.
The [independent foundations source assessment](research/foundations/renewal-boundaries/SOURCES.md)
adds scoped reviews of autocatalytic networks, manufacturing closure, thermodynamics,
viability, recurring maintenance and repairable systems through 10 December 2026.
[Retained evidence](research/evidence/) includes full cases, witnesses,
input/output hashes and execution receipts. Memory helps locate those records;
it is not independent evidence.

## Visual laboratory

The [opening film](https://cartan.danielwahnich.dev/) leads to two views of
the same proposed mission. [Research](https://cartan.danielwahnich.dev/research/#mission)
follows the engineering argument. In the [Observatory](https://cartan.danielwahnich.dev/evolution/),
compare the original spacecraft with a processor change, renewed cooling and
a second imager. Open Assembly to inspect a part in its configuration.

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
    accTitle: Follow a component from the research article to a worked question
    accDescr: The opening film leads to Research and the Observatory. Research can pass a selected component into Assembly. The processor opens the time budget, cooling opens the heat comparison, and the second imager opens the alignment study. Each question links to assumptions and original records.
    O["Opening film"]
    O --> R["Research<br/>Mission and findings"]
    O --> E["Laboratory<br/>Four configurations"]
    R --> A["Assembly<br/>Inspect a selected part"]
    E --> A
    A --> C["Processor<br/>Time budget"]
    A --> H["Heat rejection<br/>Heat paths"]
    A --> I["Second imager<br/>Alignment"]
    C --> X["Assumptions and sources<br/>Method and original values"]
    H --> X
    I --> X
    classDef model fill:#eef3f7,stroke:#607787,color:#172b3a,stroke-width:1.4px;
    classDef evidence fill:#e9f4ef,stroke:#417563,color:#183e32,stroke-width:1.6px;
    classDef open fill:#fff4e5,stroke:#a67532,color:#5f3d13,stroke-width:1.4px;
    class O,R,E,A model;
    class C,H,I open;
    class X evidence;
```

[Full-size diagram](docs/qa/observatory-20261215/inspection.svg) · [PNG](docs/qa/observatory-20261215/inspection.png)

| Open a study | What to try | Check the original record |
|---|---|---|
| [Time budget](https://cartan.danielwahnich.dev/evolution/?view=laboratory) | Switch from nominal completion to the uncertainty bound. The 60 s exchange fits, but the 89.04 s completion bound exceeds the 80 s allowance. Aborting instead uses the full allowance. | [ECA-2](research/successor/eca2/README.md) |
| [Heat paths](https://cartan.danielwahnich.dev/evolution/?view=laboratory&study=heat) | Replace aluminum with graphite in the comparison. The shared design loses its ideal bulk mass advantage. Complete hardware mass remains unknown. | [Physical comparison](research/foundations/physical-support/RESULT.md) |
| [Alignment](https://cartan.danielwahnich.dev/evolution/?view=laboratory&study=alignment) | Turn the reference frame, then move a reference off the axis. A rotation that was invisible becomes observable under exact position measurements. | [Support and reference transfer](research/foundations/minimum-support/service-overlap.md) |

The [build](frontend/release/evolution.py) compares all three input records
with Git revision [4fc3d17](https://github.com/manfromnowhere143/cartan/tree/4fc3d1724b698cc6f529bf50982c89def6ead1ae)
before extracting values. The [interactive calculations](frontend/evolution/state.mjs)
use those values and normalized geometry. The illustrated spacecraft supplies
no dimensions, temperature readings or evidence of a successful operation.

The [commissioning walkthrough](https://cartan.danielwahnich.dev/laboratory/upgrade/?step=commission)
keeps its separate ECA-2 case. The [earlier module study](https://cartan.danielwahnich.dev/laboratory/)
and [synthetic record](https://cartan.danielwahnich.dev/evidence/) retain the
[frozen v1 fixture](contracts/cartan/v1/README.md) from `2a4083a`.

[Reproduce the site](frontend/evolution/README.md#reproduce-from-the-project-root)
with the lockfile and `--evolution-release`. The [15 December release](frontend/qa/inspection-20261215/README.md)
records the deployed source, matched views and limits of browser emulation.
The [integration review](docs/qa/observatory-20261215/REVIEW.md) checks the
rebuild against production. Native phone performance and assistive technology
still need evaluation.

[Source recovery](frontend/docs/ADR-UI-014-production-source-recovery.md),
[the December 6 release](frontend/docs/ADR-UI-016-authorized-identity-release.md)
and [the December 12 reconstruction](frontend/docs/ADR-UI-020-source-bound-review.md)
retain the provenance of earlier versions. The [physical support review](docs/qa/physical-support-20261210/REVIEW.md)
records the earlier research diagrams. The [handoff](docs/SESSION_HANDOFF.md)
and [coordination record](docs/COORDINATION.md) identify current ownership.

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
