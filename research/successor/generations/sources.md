# Sources for renewal across generations

Accessed 10 December 2026. Selected primary methods, institutional reports and
component documentation; not an exhaustive literature review. No external
numerical study was reproduced in this phase. Local retrieval hashes and failures
are retained in [source-retrievals.json](source-retrievals.json); copyrighted PDFs
remain scratch inputs, not redistributed repository artifacts. PDF page numbers
below count the first PDF page as 1.

## What the prior art establishes

**Successive servicing is established engineering.** NASA's
[Hubble SM4 engineering-components account](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-4/servicing-mission-4-engineering-components/)
documents replacement of supporting systems, including batteries and gyroscopes.
Read the engineering-component sections. It supports repeated renewal, not an
inference of uninterrupted scientific service during intervention. CARTAN's claim
would have to concern a specific continuity and cost boundary.

**Multi-step changeability and value assessment are established methods.** Curry
and Ross, [CSER 2016 author preprint](https://seari.mit.edu/documents/preprints/CURRY_CSER16.pdf),
*Designing for System Value Sustainment using Interactive Epoch Era Analysis: A
Case Study for On-orbit Servicing Vehicles*. Read the methods and selected case
sections on epochs/eras, Pareto analysis, change options, multi-change accessibility
and path dependence, plus limitations (PDF pp. 3, 5–11). The work already treats
upfront/exercise costs and Fully Accessible Filtered Outdegree. Counting reachable
configurations is not the same as useful lifecycle value. CARTAN does not claim
multi-generation reachability or real-options reasoning as new mathematics, and
does not adopt this study's numerical costs or scenario probabilities.

**Current planning methods already treat stochastic maintenance and time.**
Patnala, Mousseau and Abdin,
[arXiv:2612.13294v1](https://arxiv.org/abs/2612.13294), submitted 8 December 2026,
*Event-Based Optimal Planning and Scheduling for Satellite Maintenance Under
Stochastic Service Demand*. Read abstract, problem assumptions, transfer model,
costs, post-decision/Bellman formulation and limitations (PDF pp. 11–12, 15, 19,
24, 53); visually inspected the equation page 24. The semi-Markov model accounts
for variable action durations, degradation and servicing resources. It assumes
true health-state observability, a single servicer and simplified orbital transfers;
maintenance restores the modeled health state. It supplies strong planning prior
art, not measured partial-observation or renewable-utility performance for CARTAN.
The HTML route failed; the versioned PDF was accessible. No reported performance
number is imported into CARTAN.

## Current hardware and flight scope

**NASA ISAM 2026.** Read the [2026 State of Play PDF](https://assets.science.nasa.gov/content/dam/science/missions/isam/ISAM_State_of_Play_2026.pdf)
cover/executive material and HOTDOCK/H-Fixture/SIROM entries (PDF pp. 115, 154,
186, 203); visually inspected p. 186. The retained file has 454 pages. HOTDOCK and
SIROM entries are marked in development and describe mechanical/resource interfaces.
Inventory heat-transfer ratings lack the complete conditions needed to establish
assembled conductance; no catalogue rating becomes a CARTAN design parameter.
The [NASA companion article](https://www.nasa.gov/humans-in-space/commercial-space/nasas-isam-state-of-play-the-industry-standard-for-space-servicing-assembly-and-manufacturing/),
updated 30 November 2026, states the hardware-existence admission criterion. That
criterion does not establish qualification. Its stated 368-page count differs
from the retrieved PDF; retain the hash/version discrepancy without inventing an
explanation.

**NASA SmallSat 2026 assessment.** Read the
[introduction](https://www.nasa.gov/smallsat-institute/sst-soa/introduction/),
§§1.1/1.3, and [thermal chapter](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/),
§§7.2.2–7.2.3. The assessment's information cutoff is 1 April 2026; it is not a
live December inventory. Technology readiness is application/environment-specific;
catalogue heritage cannot assign CARTAN a readiness level. Thermal straps and
contact interfaces are documented mechanisms, but bulk material conductivity is
not complete installed conductance. Geometry, preload and contact history remain
measurement requirements. No table value is adopted as a system parameter.

**Orbital assembly, exact demonstrated scope.** Read
[DARPA's 5 November 2026 NOM4D release](https://www.darpa.mil/news/2026/nom4d-program-demonstrates-automated-in-space-assembly)
and the selected demonstration/results passage in
[Caltech's same-date ASTRA account](https://www.caltech.edu/about/news/caltech-robotic-space-demo-successfully-builds-in-space).
The account distinguishes deployment of two prebuilt bays from assembly of a third
bay in orbit, and reports that the complete truss/reflector was not finished.
This is substantive assembly evidence, not evidence for uninterrupted generational
utility renewal or CARTAN economics. Caltech's direct HTML download returned 403;
the web-reader body was accessible. Do not turn that failure into either a claim
of full document access or a claim that the underlying article was unreadable.

## Documented mechanisms for a ground discriminator

**TI LM5069**, [datasheet SNVS452G Rev. G](https://www.ti.com/lit/ds/symlink/lm5069.pdf),
revised January 2020 in the retained PDF. The product catalogue gives an earlier
date; the retained edition controls this reading. Read cover, protection/power-good
description and application/design considerations (PDF pp. 12, 17–18); visually
inspected p. 18. Controlled insertion needs an appropriate external MOSFET,
safe-operating-area and load-sequencing analysis. Power-good is not proof of all
load-voltage or isolation requirements. One application example explicitly excludes
hot-board reinsertion; a generic hot-swap label does not validate our repeated
powered mating. No example circuit values are adopted. This is a ground mechanism
reference, not a selected flight part or released circuit.

**ADI LTC4359**, [Rev. F datasheet](https://www.analog.com/media/en/technical-documentation/data-sheets/ltc4359.pdf).
Read cover and application, reverse-recovery and paralleling text (PDF pp. 7, 9–10)
through the web reader. A single MOSFET's body diode can continue conduction during
shutdown; a second device is needed for the described load-switch function. Source
ORing does not imply balanced sharing or complete bidirectional isolation. The local
download timed out and the requested screenshot did not return an image; no local
hash or visual circuit inspection is claimed. This supports separating source
combining, insertion and isolation requirements, not selecting a completed circuit.

## Retained earlier review and remaining limits

The [ADR-011 source ledger](../architecture-sources-2026-12-10.md) retains earlier
MARVL, changeability, hybrid/reachability and NASA modeling-credibility review.
[The founding-mission ledger](../evolution-sources-2026-12-10.md) and
[frontier ledger](../frontier-sources-2026-12-10.md) retain MOSAR, Arkisys,
compositional-contract and interface comparisons. Their access/read limitations
remain in force; this ledger does not upgrade catalogues or abstracts into methods
review. The previously inaccessible 2026 thesis is not treated as read.

NASA-STD-7009B informs intended-use, verification, validation, sensitivity and
uncertainty discipline. This packet does not claim standard compliance, independent
peer review, physical validation, novelty or comprehensive coverage of 2026 research.
The design's conductance, geometry, useful workload, contact life, service timing
and cost coefficients remain unknown. Source-backed mechanisms justify the proposed
experiment; they do not fill those missing measurements.
