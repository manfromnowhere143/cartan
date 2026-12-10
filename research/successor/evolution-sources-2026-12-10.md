# Cumulative evolution: additional source assessment

Accessed 10 December 2026. Targeted extension of the
[27-source frontier review](frontier-sources-2026-12-10.md) and
[6 December audit](sources-2026-12-06.md), not an exhaustive literature or patent
search. Underlying read scope is stated; no source experiment or external software
was reproduced. Future plans remain plans. Retrieved bytes are identified in
[the receipt](evolution-retrievals-2026-12-10.json); raw files remain in scratch.

## Physical architecture and the named frontier sources

| ID / source | Reading and architectural consequence |
|---|---|
| E01. NASA, [ISAM State of Play, 2026 edition](https://assets.science.nasa.gov/content/dam/science/missions/isam/ISAM_State_of_Play_2026.pdf), [NTRS 20260008638](https://ntrs.nasa.gov/citations/20260008638), publication **8 October 2026** | Read executive overview, §§1–2, 3.4, selected 3.7, 3.11, 4.1, contributors, Hubble/iSSI/ARMADAS/NOM4D entries. PDF pages 1–5, 17–18, 29–30, 35–36, 43–46, 62–63, 187, 192, 241; page 30 rendered and checked. Prepared upgrades, shared interfaces, metrology and extensible structures are established landscape categories. The catalogue is discovery evidence, not controlled component ratings or proof of each listed claim. The retrieved PDF is **454 pages**, SHA-256 `6e10281bb0a757acf80e14c3ca6bc3550520d4d21d1b2740f7b09397b0920860`; its metadata says created 1 October. The [29 October NASA article](https://www.nasa.gov/humans-in-space/commercial-space/nasas-isam-state-of-play-the-industry-standard-for-space-servicing-assembly-and-manufacturing/) says 368 pages. This discrepancy is unresolved; cite the retained bytes and page coordinates, not an assumed identical edition. Selected entries were scanned beyond the read scope for discovery, not fully audited. |
| E02. DARPA, [NOM4D orbital assembly](https://www.darpa.mil/news/2026/nom4d-program-demonstrates-automated-in-space-assembly), 5 November 2026 | Read result narrative. Reports robotic construction from individual truss elements, with geometry and simple assembly operations central to scaling. This is a real orbital assembly precedent; it does not demonstrate unrestricted spacecraft evolution or CARTAN's proposed evidence mechanism. Avoid copying the announcement's broad historical superlatives as a separately verified priority claim. |
| E03. Caltech, [ASTRA result](https://www.caltech.edu/about/news/caltech-robotic-space-demo-successfully-builds-in-space), 5 November 2026 | Re-read operational account and limitations. Two bays were prebuilt; a third was assembled in orbit. Ground troubleshooting and limited contact windows constrained progress; completion of the planned eleven-bay structure was considered unlikely. This qualifies the DARPA announcement without erasing its achievement. Ground twins and operator intervention remain competent engineering baselines. |
| E04. Arkisys, [The Port](https://www.arkisys.com/port), undated page accessed 10 December | Read platform/services description; also retain earlier F13 PILOT and dated event review. Persistent scalable hosting, adaptive interfaces, assembly and upgrades are direct commercial positioning precedents. The page is a vendor description, not independently verified flight status, price or customer demand. No claim that CARTAN invented the mission or that Arkisys lacks an internal evidence process is warranted. |
| E05. EC CORDIS, [MOSAR final reporting](https://cordis.europa.eu/project/id/821996/reporting), reporting 2019–2021, updated 21 March 2022 | Read objectives, delivered scenarios and limitations. Laboratory assembly/reconfiguration included thermal transfer, networking, software, power recovery and visual anomaly detection, supported by multiphysics design tools. Integrated modular spacecraft engineering is prior art, not a new CARTAN category. The report does not supply a matched cumulative-qualification/economic result. This is a read-scope limit, not proof no such work exists elsewhere. |

## Mathematical foundations and emerging methods

| ID / exact version | Reading, assumptions and implication |
|---|---|
| E06. Rouquette, Pinto, Incer, [Early Design Exploration of Aerospace Systems Using Assume-Guarantee Contracts, 2409.02218v1](https://arxiv.org/html/2409.02218v1), 3 September 2024 | Read contract operations/intro, spacecraft viewpoint/sequence examples, thermal-system formulation, tolerance design, selected analysis and conclusion. Polyhedral contracts already support aerospace multidisciplinary design, resource bounds and component tolerance choices. That reaches beyond software verification. Physical abstraction/calibration remains a separate obligation; reported bounds are not automatic spacecraft qualification. The lab [publication list](https://ces.eecs.umich.edu/publications/) lists a Journal of Aerospace Information Systems article in August 2026; the manuscript actually read is v1, not a verified final-journal text. |
| E07. Incer et al., [Pacti journal record](https://authors.library.caltech.edu/records/j06fg-7xf75), January 2025, DOI 10.1145/3704736 | Bibliographic/abstract record read. Journal PDF retrieval returned HTTP 403. The [2023 preprint](https://arxiv.org/abs/2303.17751) has one listed version and a related journal DOI; it is not silently treated as the final article. No Pacti installation or benchmark run. E06 provides the directly inspected aerospace use, while this record establishes the tool's provenance. |
| E08. Vin et al., [ScenicProver, 2511.02164v2](https://arxiv.org/html/2511.02164v2), 30 October 2026 | Read motivation, verification schemas §§4.1–4.3, selected combination rules/assurance trees §5, case-study scope. Already combines tests, checked proofs, external assumptions and provenance. Testing soundness is explicitly for the simulated system; it uses fixed-size IID samples, and sim-to-real remains future work. Reusing component evidence and drawing an assurance graph are not CARTAN novelty. Do not transfer its sampling guarantees to adaptive physical interventions without new justification. |
| E09. Wan et al., [Decision-Focused Sequential Experimental Design, 2602.05340v1](https://arxiv.org/html/2602.05340v1), 5 February 2026 | Read §2 motivation/algorithm, directional-margin and risk-bound assumptions, §3 optimality-gap condition, application scope. Decision-targeted information collection is prior art. The analyzed predict-then-linear-optimize setting and finite hypothesis/risk assumptions do not automatically cover physical safety or changing contact parameters. CARTAN should first compare elementary decision-specific measurements with this class of methods, rather than claim a new principle. No proof replication. |
| E10. Liu and Khosravi, [Safe Performance-aware Online Input Design, 2611.12822v1](https://arxiv.org/html/2611.12822v1), 9 November 2026 | Read §2 stable-LTI/FIR and Gaussian-noise setup, §3.2 nested parameter-set construction, selected terminal-set/feasibility discussion, numerical-study scope. No informative initial data does not mean no prior: Gaussian parameter assumptions and an initial uncertainty set matter. Joint coverage and nesting are explicit requirements. A physical replacement can change dynamics and invalidate nesting; reset/transport of evidence needs separate treatment. No controller is adopted or physically tested here. |
| E11. Neary and Topcu, [Compositional Learning Using Port-Hamiltonian Neural Networks, 2212.00893](https://arxiv.org/abs/2212.00893) | Abstract-level lead only: physics-informed interconnection, compositional learned models and error bounds already have precedent. Underlying proofs were not reviewed and are not used as a guarantee. Energy-based composition remains an alternative to investigate for dynamic coupling; no learned model is selected. |

Unsuccessful guessed-version HTML requests (`2409.02218v2`, `2303.17751v4`,
`2212.00893v3`) are access attempts, not evidence those versions exist. Catalogue
checks corrected the first two to their listed v1 records. E11 remains a discovery
lead, not a reviewed mathematical foundation. This log preserves retrieval limits
rather than turning inaccessible pages into implicit endorsements.

## Contribution boundary

| Element | Present classification | What could distinguish CARTAN |
|---|---|---|
| Spacecraft repair, upgrades and growth | Established mission/architecture precedent, E01–E05 | A specific better-performing physical and operational architecture. |
| Multiphysics modular interfaces | Established hardware/integration research, E01/E05 and F10–F13 | Measured containment or renewal with lower full lifecycle burden. |
| Compositional design and tolerance allocation | Established methods, E06/E07 | New applicable result only if conventional composition demonstrably fails on a precisely defined problem. |
| Evidence reuse, tests/proofs and provenance | Established verification ideas, E08 | Calibrated physical validity across installation history and changes, with matched comparisons. |
| Decision-specific experiments and safe excitation | Established research, E09/E10 | A validated measurement/protection design or algorithmic result for a new constrained change problem. |
| Joint physical boundary, evidence and transition design across upgrades | **Candidate research contribution; originality unresolved** | A reproducible useful-effect/cost improvement, or a nontrivial theorem with assumptions met by a relevant physical system. |

No public search can establish what NASA, SpaceX or competitors privately know.
Neither the number of papers read nor combining fashionable methods establishes
originality. The strongest near-term research direction is physical/evidence
co-design across **sequences**, while conventional engineering remains capable
of winning. The founding mission survives a null result for any particular method.
