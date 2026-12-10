# Physical architecture sources and claim boundaries

10 December 2026. Read scope is explicit. Earlier ISAM/NOM4D, Arkisys, MOSAR,
JPL/Caltech contracts and other primary reviews remain in the
[frontier](frontier-sources-2026-12-10.md),
[evolution](evolution-sources-2026-12-10.md) and
[renewal](renewal-sources-2026-12-10.md) ledgers. Their findings are not silently
superseded, and reference here does not enlarge their read scope.

## Directly relevant methods and architecture

| Source and exact edition | Scope actually inspected | Consequence for CARTAN |
|---|---|---|
| Ross & Hastings, *Assessing Changeability in Aerospace Systems Architecting and Design Using Dynamic Multi-Attribute Tradespace Exploration*, AIAA 2006-7255. [MIT catalogue](https://dspace.mit.edu/entities/publication/2df1ad40-2a43-4e67-be58-9f303e8b7d78), [author presentation, 20 September 2006](https://seari.mit.edu/documents/presentations/AIAA06_Ross_MIT.pdf). Catalogue issue date is September 19. | Catalogue abstract; presentation introduction and slides 23–30, 35–36, 38. The linked paper download returned HTTP 405; do not describe the full paper as read. | Transition mechanisms, tradespace networks, acceptable-cost filters and filtered outdegree are direct prior art. The presentation explicitly distinguishes static Pareto designs from changeability. CARTAN's proposed future-configuration question is not new merely because it is called evolutionary reachability. Our physical/path constraints and capability metrics need their own justification. |
| Bryce H. Kampert, *Quantifying the Value of Flexibility: A Tradespace Exploration of On-Orbit Servicing for Space Observatories*, MIT SM thesis, May 2026. [Catalogue](https://dspace.mit.edu/entities/publication/1b3b2466-94a7-418c-9879-d4477972a6a9). | Catalogue abstract only. Direct thesis download returned HTTP 405; no detailed methods, code or results independently inspected. | MATE, epoch-era analysis, uncertain lifecycle scenarios and servicing option value already inform current research. This is a relevant lead, not numerical evidence for CARTAN. Do not import its probability, cost or orbit assumptions. |
| Stark et al., *MARVL Project Thermal Technology Development*, ICES-2026-389, July 12–16, 2026. [NASA NTRS 20260002836](https://ntrs.nasa.gov/citations/20260002836). | Abstract and PDF pp. 3–4, 6–7; Figure 5/context and Figure 6/module hierarchy visually inspected. | Modular thermal infrastructure, installation and commissioning co-design are established research topics. Geometry/view factors and launch packaging can dominate radiator trades. The paper distinguishes future simulation validation and hardware demonstrations from completed work. Its NEP mission and temperatures do not calibrate our small imaging-host model. |
| *Planetary Exploration 3.0: A Roadmap for Software-Defined, Radically Adaptive Space Systems*, [arXiv:2604.20910v1](https://arxiv.org/html/2604.20910v1), April 22, 2026. | Selected §1.2–1.3, §2.3 design-method discussion, §2.4 principles and §2.5 V&V excerpts. Not a full bibliography audit. | Affordance, set-based design, real options, resource margins and reconfiguration supply strong adjacent prior art. The workshop roadmap explicitly discusses coupling/overhead and changing validation applicability. It is a proposed research vision, not proof of an operational adaptive spacecraft. CARTAN retains explicit physical constraints while future mission objectives may evolve. |
| Abou El Wafa & Platzer, *Complete Robust Hybrid Systems Reachability*, [arXiv:2602.22853v1](https://arxiv.org/html/2602.22853v1), February 26, 2026. | Introduction, syntax/semantics, PDF pp. 12–14 (Euler axiom, scope and Theorem 6), p. 21 proof excerpt. Not a complete independent proof audit. | Completeness is stated for the paper's robust reachability logic, with syntactic restrictions and topological openness. Infinitesimal robustness is not a specified finite-error guarantee. Existence of an execution is not a causal policy valid for every unknown disturbance. This work does not justify assuming general reachability is cheap or replacing a necessary physical model with a solver. |
| NASA, *2026 State-of-the-Art Small Spacecraft Technology*, [thermal control chapter](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/), page dated May 7, 2026. | Introductory thermal physics, radiator/passive-control discussion, heat-switch table and summary. | Radiation, geometry and finite contact/switch conductance matter. Existing switch examples establish prior art, not the required on/off performance at CARTAN's loads. Component catalogue entries are not admitted test data. No catalogue mass or conductance is used as an ECA-3 measured input. |
| DARPA, [System F6 archived program page](https://www.darpa.mil/research/programs/system-f6), accessed December 10, 2026. | Complete short program page. No current publication date; expressly unmaintained. | Free-flying resource-sharing modules and cluster reconfiguration are prior art. The page mixes past program status with prospective 2015 demonstration language. It is evidence of program objectives, not proof those flight demonstrations occurred. No defense-specific function is adopted into CARTAN's civilian mission. |

## Model credibility

[NASA-STD-7009B](https://standards.nasa.gov/standard/nasa/nasa-std-7009), approved
March 5, 2024: PDF cover and pp. 18, 20–21, 26, 28–29, 33–34 inspected. Selected
requirements address intended/permissible use, acceptance criteria, verification,
validation, uncertainty, sensitivity and communication of model limitations.
CARTAN records these matters in the protocol, results and verification receipt.
Numerical agreement does not supply empirical validation. No NASA compliance
assessment, technical-authority approval or certification is asserted. The catalogue's
legacy change date predates revision B; the retrieved PDF cover identifies B as
superseding A with Change 1. Do not relabel it “B Change 1” from that metadata.

[NASA-HDBK-7009B](https://standards.nasa.gov/standard/nasa/nasa-hdbk-7009), approved
February 3, 2026: cover, foreword and pp. 36–37 inspected. The active catalogue and
PDF cover identify the approved B edition, but internal headers still say “DRAFT.”
Cover and foreword were visually checked; retain that document inconsistency.
The selected pages discuss surrogate/AI model assumptions and credibility. They
do not establish a need for AI in this study. The standard provides the controlling
reference for our chosen modeling discipline; the handbook is explanatory guidance.

## Originality assessment and access record

Established: changeability/option-value formulations, conservation/radiation,
hybrid semantics, robust control, modular thermal design, independent domains,
resource sharing and spacecraft fractionation. Applying these competently is
engineering integration, not a claimed invention.

Potential contribution to investigate: physically realizable resource boundaries
and service procedures that preserve useful capability and justified evidence
across repeated functional **and utility** changes, with calibrated uncertainty
and lower total lifecycle burden than competent alternatives. ECA-3 is a small
discriminating derivation, not evidence that this contribution has been achieved.

This is a targeted review, not an exhaustive survey or a claim to have mastered
all 2026 research. Dynamic topology optimization and multidisciplinary optimization
are possible tools; adding them before closing geometry, objective and physical
constraints would not improve this decision. The exact retrieval URLs, errors,
byte counts and SHA-256 hashes are retained in
[the retrieval record](eca3/source-retrievals.json). PDF originals remain in bounded
local scratch, not redistributed in the repository. Access failures are not full
method reviews. No inaccessible paper's numerical findings are used as inputs.
