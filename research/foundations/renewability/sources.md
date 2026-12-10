# Prior art, access and novelty assessment

Accessed 10 December 2026. Targeted review of mechanisms and mathematical claims,
not exhaustive coverage. Read scopes below are narrower than possession of a PDF.
[Retrieval records](source-retrievals.json) retain URLs, hashes and failures.
Third-party PDFs and page renders are scratch inputs and are not redistributed.
Page references are one-based PDF pages unless otherwise stated.

## Physical construction and reconfiguration

**Smith, Abdel-Rahman and Gershenfeld, ICRA 2024:**
[Self-Reconfigurable Robots for Collaborative Discrete Lattice Assembly](https://cba.mit.edu/docs/papers/24.05.ICRA.pdf).
Read abstract/introduction and selected hardware, assembly and discussion sections
(pp. 1, 3, 5–6); visually checked p. 5. Hardware assembles another functioning robot
and supports subsequent collaborative construction. Modules are manually fed,
power is wired during assembly, and the build platform remains a support. The
discussion reports missed step detection, structural deflection and offline planning
limitations. This is strong construction precedent, not a demonstration that every
support dependency is renewed under a separately defined uninterrupted service.
No performance number or component price is imported into CARTAN.

**MIT–NASA Space Robots Team, 2024:**
[Reconfiguration Algorithms for Cubic Modular Robots with Realistic Movement Constraints](https://arxiv.org/abs/2405.15724),
retrieved v1. Team authors: Josh Brunner, Kenneth C. Cheung, Erik D. Demaine,
Jenny Diomidova, Christine Gregg, Della H. Hendrickson and Irina Kostitsyna.
Read model/abstract and selected construction, impossibility and open-problem
passages (pp. 1, 3, 12, 19). The results distinguish access/clearance constraints,
auxiliary modules and external feature size. They establish specified geometric
reconfiguration results, not multi-resource service continuity. Their theorem
already shows that even rearrangeable-looking assemblies can be inaccessible;
CARTAN must not present that insight or general modular universality as new.

**NASA ARMADAS:** read the demonstration and method description in
[NASA's 17 January 2024 account](https://www.nasa.gov/general/robot-team-builds-high-performance-digital-structure-for-nasa/).
It describes a ground team of robots placing and fastening supplied structural
voxels, using structured geometry to simplify precision and control. Solar,
electrical and other functional voxel extensions are described as future work in
that dated account. It supports laboratory structural assembly, not an inference
of a completely self-renewing orbital facility. The guessed project-page route was
unavailable; no unseen project update or full Science Robotics paper is claimed read.
The previously retained 2026 ISAM inventory remains a separate dated source.

**Qi Jian and colleagues, 2026**, DOI
[10.1088/2631-7990/ae6bde](https://doi.org/10.1088/2631-7990/ae6bde),
*Fault-tolerant modular robotic swarm through cooperative reconfiguration for
large-scale on-orbit assembly*. Publisher/alternate publisher pages failed; PDF
download returned 403. Read the
[HIT institutional account, 26 June 2026](https://smee.hit.edu.cn/2026/0626/c20598a395070/page.htm)
and indexed publisher descriptions only. They report regeneration of manipulation
through cooperative reconfiguration after joint faults. Full method, numerical
comparators and physical conditions were not reviewed, so the reported multiplier
is not accepted as a CARTAN benchmark. Nothing inspected establishes a flight
demonstration or uninterrupted service through repeated renewal of all support.

## Modeling energy, irreversible processes and changing topology

**Van der Schaft and Maschke:**
[Port-Hamiltonian systems on graphs, arXiv:1107.2006v2](https://arxiv.org/abs/1107.2006v2),
6 September 2012 preprint, 45 pages; later SIAM publication is a distinct edition.
Read §2.6 and §3.1 (pp. 11–14), with p. 14 visually checked, plus introduction.
The paper defines power-conserving graph interconnection and energy-storage/
dissipation relations, allows algebraic constraints, and explicitly discusses
dynamically changing graphs in Remark 3.1. Therefore a switching graph or
port-Hamiltonian representation is established prior art. Its mode-wise energy
inequality does not itself demonstrate a physically executable maintenance operation.

**Lohmayer, Lynch and Leyendecker:**
[Exergetic Port-Hamiltonian Systems Modeling Language, arXiv:2402.17640](https://arxiv.org/abs/2402.17640),
retrieved v2 dated 28 February 2025, with manuscript date 3 March 2025. Read
introduction (pp. 1–2), irreversible-component definitions and friction/heat-transfer
passages, and composition definition (pp. 30–31, 33). The construction separates
reversible energy exchange from entropy-producing processes relative to a reference
environment. It is substantial compositional thermodynamic prior art, not a reason
to build another modeling language. CARTAN uses the accounting distinction without
claiming to implement or independently verify the paper's complete formalism.

**England:** [Statistical Physics of Self-Replication, arXiv:1209.1179](https://arxiv.org/abs/1209.1179).
Retrieved file identifies v1, 6 September 2012, while its rendered title block says
27 November 2024. Retain both observations; the latter is not asserted to be a
new submission or journal publication date. Read the macrostate/detailed-balance
derivation and inequalities on pp. 1–2, including the no-external-driving assumption.
This is a statistical thermodynamics result with specified ensembles and reverse
transitions. It is not a universal energy-per-renewal law for arbitrary engineered
systems. Biological estimates were not adopted or independently reproduced.

**Kolchinsky:**
[Thermodynamic dissipation does not bound replicator growth and decay rates, arXiv:2404.01130v3](https://arxiv.org/abs/2404.01130v3),
24 September 2024. Read introduction and §III–IV (pp. 4–6), with p. 5 visually
checked. The paper challenges a common interpretation of England's bound using
thermodynamic consistency and distinct reaction paths. It distinguishes reversing
autocatalysis from degradation to waste. CARTAN retains this adversarial constraint:
an operational failure/degradation rate cannot simply replace the probability of
the physical reverse process. This review does not settle every interpretation of
the broader self-replication literature.

## Availability, prerequisites and causal feasibility

**Murata, Proceedings of the IEEE 77(4), April 1989:**
[Petri Nets: Properties, Analysis and Applications](https://www.dsc.ufcg.edu.br/~abrantes/CursosAnteriores/MVSRP/murata89.pdf).
The PDF text extraction was empty. Visually read printed pp. 556–557 (PDF pp. 16–17),
including the siphon/trap definition, empty-siphon invariant and restricted liveness
theorems. An emptied dependency set that cannot regenerate without a member is
standard Petri-net theory. The free-choice liveness equivalence is not generalized
to arbitrary timed hybrid networks. This is a structural prior-art boundary, not
physical validation of a particular abstraction.

**Esterhuizen, Worthmann and Streif:**
[Recursive feasibility of continuous-time model predictive control without stabilising constraints](https://arxiv.org/abs/2003.07598),
2020. Read the fixed-state-space problem/viability definition, forward-invariance
argument, assumptions and Theorem 1 statement (pp. 3, 5–6); scanned later theorem/
limitation locations, without claiming their proofs were fully reviewed. The result
uses regularity, cost-controllability and horizon conditions. Preserving feasibility
recursively is established mathematics. Those assumptions must be re-established,
not inherited by calling a topology-changing renewal controller “MPC.”

## Current research discovered but not promoted to method evidence

Search located November 2026 *Finite-time control design for a general class of
switched uncertain nonlinear port-Hamiltonian systems*, DOI
[10.1016/j.nahs.2026.101784](https://doi.org/10.1016/j.nahs.2026.101784).
Only the publisher abstract/preview was inspected: switching/dwell-time stability
is an active prior-art area. No theorem or controller is adopted. Recent irreversible
fluid-system formulations were located but not method-reviewed. This is not a claim
that the latest paper in every related discipline has been mastered.

## Claims disposition

| Proposed idea | Disposition after review |
|---|---|
| Robots constructing more robots | Demonstrated prior art; full dependency renewal remains a separate question |
| Changing physical graphs with energy structure | Explicit existing port-Hamiltonian work |
| Energy/entropy-aware composition | Existing irreversible/exergetic modeling |
| Irrecoverability of an emptied prerequisite cycle | Existing siphon invariant under a declared action model |
| Preserving the next feasible operation | Existing viability/recursive-feasibility problem; progress/deadlines must be explicit |
| No permanent component required in a restricted alternating model | Elementary conditional construction, not a new general theorem or hardware result |
| A measured benefit from renewing renewal support under useful-service obligations | Candidate research contribution; not established |

No novelty, patent clearance, exhaustive frontier review or institutional endorsement
follows. The source review changes the question and comparison boundary; it supplies
no measured CARTAN hardware limit, market price or preferred physical organization.
