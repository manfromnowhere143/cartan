# Prior art, read scopes and unresolved novelty

10 December 2026. Problem-directed review, not exhaustive frontier coverage.
The proposed inverse optimization is not established as an unexplored problem.
Original papers and books remain in local scratch; [retrieval receipts](source-retrievals.json)
record bytes and failures. No third-party PDF is republished.

## Closest spacecraft design predecessor: MCROSS

Andrew C. Owens, *Multiobjective Optimization of Crewed Spacecraft Supportability
Strategies*, MIT PhD thesis, February 2019,
[primary PDF](https://mers-papers.csail.mit.edu/Theses/Andrew%20Owens/Owens%20PhD%202019.pdf).
Read sections 3.1/3.2 opening (pp. 111–115), redundancy/ODM overhead discussion
(pp. 127–128), and assumptions/limitations (pp. 316–320), rather than just its abstract.

MCROSS jointly selects maintenance level, commonality, manufacturing, redundancy
and distributed functionality. It charges manufacturing infrastructure and permits
redundancy/induced-failure adjustments. Architecture/function-to-form information
feeds the model, but the author explicitly advocates early iterative design use.
It cannot fairly be described as scheduling on immutable hardware.

The reviewed version assumes particular stochastic demand models and aggregates
maintenance time over the mission. It explicitly does not resolve downtime or
whether locally clustered demands exceed crew capacity. Our cumulative inequality
is a different necessary bound, not a replacement for its richer mass/risk analysis.
We did not rerun MCROSS, audit the full dissertation, or establish that its general
framework cannot include a given support component. No performance advantage is
claimed. This predecessor defeats novelty claims based merely on jointly optimizing
architecture and support, or charging the added equipment's burden.

## Control co-design, robust acceptance and network augmentation

Cunis, Kolmanovsky and Cesnik, *Control Co-Design Optimization: Integrating nonlinear
controllability into a multidisciplinary design process*, AIAA SciTech 2022,
DOI [10.2514/6.2022-2176](https://doi.org/10.2514/6.2022-2176).
The [authors' institutional entry](https://www.ifr.uni-stuttgart.de/en/Publications/)
explicitly describes viability constraints in multidisciplinary design and sensitivity
to design variation. Only that abstract/metadata was read. The full method was not
recovered in this bounded search. A related NASA SCALOS compilation exceeded the
40 MB per-file retrieval ceiling and was not downloaded/read. These facts establish
a close research direction, not independent verification of its algorithms.

Zhang and Zhou, *Minimal Structural Perturbations for Network Controllability:
Complexity Analysis*, [arXiv:1803.07928v3](https://arxiv.org/html/1803.07928v3),
7 August 2018. Read section II's LTI model, generic controllability definition,
matching/reachability characterization and three modification problems; inspected
section III's stated hardness result. The reduction proofs were not independently
verified. Minimum-cost link addition is already an established synthesis problem.
Its generic zero/nonzero controllability property is different from bounded-input,
resource-limited, service-preserving renewal. A structural matching certificate
cannot supply missing life, access, timing or observation guarantees.

The [previous packet's Aubin/energy-game review](../renewal-boundaries/SOURCES.md)
remains the governing viability/uncertainty background. This phase does not claim
a new robust-synthesis algorithm. Exclusion envelopes and acceptance policies have
different quantifiers; choosing a favorable realization is not robust acceptance.

## The mathematical machinery already exists

Boyd and Vandenberghe, *Convex Optimization*, 2004,
[author-hosted book](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf).
Read the Perron-Frobenius/spectral-radius design formulation on pp. 165–166,
the alternatives/linear inequalities/Farkas discussion on pp. 260–263 and block
elimination in appendix C.4, pp. 672–673. The web PDF reader failed; bounded direct
retrieval and text extraction succeeded. Linear dual exclusion, spectral-radius
optimization and Schur elimination are established methods, not CARTAN inventions.

The packet reconstructs its cumulative inequality and nonnegative inverse argument
independently. It uses `rho(A)<1` for convergence of the Neumann series; it does not
rely on convergence of normalized powers for merely irreducible matrices (periodic
irreducible matrices need not have that property). A separate Hawkins-Simon paper
URL returned HTML rather than PDF and was not treated as read. The productive
input-output interpretation is prior art, not a new physical phase-transition law.

Von Kamp and Klamt, *Enumeration of Smallest Intervention Strategies in Genome-Scale
Metabolic Networks*, PLOS Computational Biology 10(1):e1003378, 2 January 2014,
[primary full text](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1003378).
Read the flux-cone/target-polyhedron definitions, minimal versus minimum-cardinality
interventions, MILP exclusions and the Farkas/dual-network construction. Formulae
stored as image elements were not all independently transcribed; no software or
biological result was rerun. This is direct counterevidence to calling dual
certificates or minimal interventions in self-maintaining resource networks new.
Steady-state flux constraints do not establish a timed spacecraft operation.

## Current maintenance literature and physical design practice

Murty, Rajendran and Srinivas, *Integrated maintenance and production scheduling on
a single machine with time-based and job-specific deterioration: A matheuristic
approach*, Computers & Operations Research 192 (August 2026), 107493,
[publisher record](https://www.sciencedirect.com/science/article/pii/S0305054826001115),
DOI 10.1016/j.cor.2026.107493. Read the accessible abstract and model-scope/conclusion
excerpts. Complete MILP constraints and experimental results were not accessible
in the reviewed page. It already jointly treats job-dependent degradation,
maintenance timing and energy costs. No claim that CARTAN first combines these.
The inaccessible method is an explicit comparison gap, not evidence of absent ability.

NASA, [Hardware and Equipment, Volume 2 web reference](https://www.nasa.gov/reference/9-0-hardware-and-equipment-vol-2/),
section 9.7, read on 10 December 2026. Reviewed the design-for-maintenance,
in-mission tool, tool-commonality/clearance and allotted-maintenance-time requirements
[V2 9114, 9036, 9038, 9116, 9050, 9039]. These already include physical support,
access, schedules and reduced dependence on outside maintenance. This human-spaceflight
reference does not qualify CARTAN hardware or provide connector wear parameters.
A conventional replaceable wear surface, bypass or supported replacement must be
allowed to win; these are not claimed as new mechanisms.

## Disposition of possible contributions

| Candidate claim | Assessment |
|---|---|
| Architecture plus policy optimization is new | Rejected as a novelty claim; close co-design and supportability precedents exist. |
| Finite-credit dual bound is a new theorem | Rejected; established balance/duality applied to a declared physical account. |
| Eliminating helper renewal gives new mathematics | Rejected; exact Schur elimination for a specified nonnegative balance model. |
| The model proves minimum physically realizable intervention | Not established: no calibrated action catalogue, complete costs or timed causal sufficiency proof. |
| Certificate identifies modifications unable to remove a specified obstruction | Conditional analytical result; useful only when physical bounds and catalogue completeness are defensible. |
| A support/contact boundary should be redesigned rather than merely increasing a tool's life | Testable physical consequence for the stated wear-account class; not a universal preference or novelty claim. |

Remaining comparison gaps include full viability-based co-design methods, detailed
2026 maintenance models, and a hardware-specific comparison to conventional passive
wear parts and supportability optimization. No evidence supports describing this
work as superior to NASA, JPL, SpaceX, MIT or other research teams. Institutional
names are benchmarks, not a metric or result. An unfavorable review is welcome if
it identifies an invalid physical bound, omitted operation or stronger established
method; no external review or model session was initiated.
