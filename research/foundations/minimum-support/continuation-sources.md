# Adversarial sources for the support/reference decision

Accessed 10 December 2026. This supplements [the ISS/temporal-method ledger](sources.md),
not an exhaustive novelty search. [Retrieval receipts](source-retrievals.json)
identify exact downloaded bytes; PDF inputs remain in local scratch. Reading an
equation is not reproducing its numerical study. The new exact check uses no
borrowed hardware parameters or empirical failure distributions.

## Operational reliability: what the accessible records actually supply

**Anderson et al., ISS induced K-factor analysis, SPACE 2009.**
[NTRS 20090033144](https://ntrs.nasa.gov/citations/20090033144).
Read the model, threshold heuristics, FRVA selection, application and conclusion;
Appendix A's decision-tree graphic was not independently reconstructed. The
effective factor divides total failures by inherent failures. Induced causes
include environmental/equipment/human effects and maintenance demands, not only
interventions. Their binomial comparison conditions on failure counts, not swap
counts. Sparse ORU experience motivates aggregation and heuristics; the authors
identify an anomalous set-logic case and remaining uncertainty. This is evidence
against treating the factor as a per-renewal Bernoulli probability. No raw exposure
and intervention-level CARTAN-compatible data were obtained.

**Owens and de Weck, ICES-2018-198, 8 July 2018.**
[ISS operational experience and future supportability, NTRS 20200002558](https://ntrs.nasa.gov/citations/20200002558).
The record's acquisition year is not its publication year. Read the constant-rate
spares model, uncertainty treatment, optimization description, ORU update example
and selected implications; did not rerun the trade study. Poisson demands with
uncertain lognormal rates are approximated by a gamma mixture, yielding a negative
binomial model. The displayed gamma parameter β acts as a **rate** in its equations,
despite the prose calling it scale. The Bayesian example uses operational exposure
and a refitted posterior; it does not establish that new CARTAN components follow
this law. Product-form system support probability and historical ECLSS scope do
not cover arbitrary common-cause losses or support-dependent renewal.

**Valdenegro, Mass and Reliability Source Database, 2017.**
[NTRS 20170011660](https://ntrs.nasa.gov/citations/20170011660).
Read the complete two-page project summary. It describes combining mass, parts,
operating-hours and manually classified root-cause information. It is **not the
database itself**; raw rows, event denominators and usable per-operation likelihoods
are not supplied by this record. The summary identifies limitations in later
root-cause documentation. No calibration is inferred from its existence.

## Physical organization and useful geometric service

**Ritter et al., Robotic Infrastructure Construction and Maintenance Systems for
the Moon, Mars, and Other Missions, 2025.**
[NTRS 20250010156](https://ntrs.nasa.gov/citations/20250010156).
Read the ARMADAS system/robot operation and design-study assumptions, not every
architectural application. Structure-relative locomotion, geometric indexing,
reversible fasteners and functional panels are existing engineering. The structure
can supply both mechanical support and the robot's reference. The design study
holds a particular voxel/robot technology fixed; it does not establish uninterrupted
useful service while every such support/reference carrier is renewed. This
motivates examining shared physical and informational loss domains.

**Gregg and Cheung, Precision in Assembled Discrete Lattice Space Structures for
Next-Generation ISAM Applications, 2024.**
[NTRS 20240000666](https://ntrs.nasa.gov/citations/20240000666).
Read the problem, strut-error/finite-element methodology and limitations; results
were inspected selectively, not replicated. Random member-length errors are modeled
through equivalent strain, with explicit idealizations of joints and doubled
struts. Static precision, structural averaging and aspect ratio matter. This
prevents claiming that all structural errors must accumulate linearly across
generations. Our scalar reference-transfer bound concerns inherited calibration
bias under different assumptions, not this lattice mechanics result. Dynamic,
thermal and release behavior need their own evidence.

**Caltech AAReST project overview.**
[Institutional description](https://www.pellegrino.caltech.edu/aarest1), undated
historical page; read the complete technical overview. It describes independent
mirror-bearing spacecraft, reconfiguration and repeated optical calibration. It
explicitly distinguishes the proposed imaging demonstration from a co-phased science
instrument. This is substantial conceptual prior art, not proof that the described
mission has flown or that service remains uninterrupted through reconfiguration.
Reconfiguration plus recalibration cannot be claimed as a CARTAN invention.

**NASA, In-Space Modular Assembly: An Approach for Reliable, Affordable, Precision
Space Apertures, January 2024 presentation.**
[NTRS 20230018690](https://ntrs.nasa.gov/citations/20230018690).
Record/abstract only in this block. Its explicit persistent-evolving aperture
objective is prior art against a broad mission-level originality claim. Full
presentation methods and hardware acceptance remain unread; do not cite the abstract
as proof of a particular continuously operating renewal mechanism.

## Recent mathematics and its actual scope

**Sikka, Shen and Mou, Stress-Sharing for Decentralized Fault Repair in Modular
Spacecraft, arXiv:2607.13444v2, 21 July 2026.**
[Paper](https://arxiv.org/abs/2607.13444v2).
Read formulation, local-mobility/repair algorithms, simulation mechanics and
reported limitations. Local surviving-bond/connectivity checks constrain moves.
The simulation uses lattice occupancy and rolling pivots; failed pivots may reverse
or snap to a nearby cell. Random faults are conditioned on initial disconnection;
largest-component recovery is distinct from complete reconnection. Articulation
constraints can stop further repair. This is relevant algorithmic precedent, not
evidence for adequate electrical capacity, thermal margins, service precision or
an empirical failure law. No simulation was reproduced here.

**Andrews and Morgansen, Observability Conditions and Filter Design for Visual Pose
Estimation via Dual Quaternions, arXiv:2605.02054v1, 3 May 2026.**
[Paper](https://arxiv.org/abs/2605.02054v1).
Read the relative-position model and selected observability derivation in §IV,
plus the introduction's distinction from bearing-only inference. The known 3-D
marker geometry is an assumption. The full bearing-only proof and filter experiments
were not audited. CARTAN does not import its filter, global P3P uniqueness or a
covariance guarantee. Our elementary rigid-point derivation is restricted to full
3-D correspondences and is independently checked by finite-rotation witnesses.

**Barrau and Bonnabel, An EKF-SLAM algorithm with consistency properties,
arXiv:1510.06263v3, 2 September 2016.**
[Paper](https://arxiv.org/abs/1510.06263v3).
Read introduction and §3's unobservable transformations/shifts; the invariant
filter and Monte Carlo study were not reproduced. Relative observations cannot
identify the global frame's gauge. An estimator reporting extra confidence does
not create information. This supports distinguishing actual service invariants
from a demand to estimate every coordinate.

**Van Wyk and Marvel, Strategies for Improving and Evaluating Robot Registration
Performance, IEEE TASE 2018, DOI 10.1109/TASE.2017.2720478.**
[NIST author manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC6508671/).
Read introduction and experimental setup through the web text. Geometry, reference
frames and independent task performance already belong to registration practice.
The local HTTP download returned a CAPTCHA page despite status 200; its receipt
is marked **not article content**. Do not treat that file as retained full methods.
No empirical values or claimed improvement from this paper are used here.

## What remains unestablished

No complete novelty assessment, optimal architecture, relevant-environment test,
new registration theorem, failure-rate dataset or economic winner. The conditional
counts and nullspace/error arguments are established mathematics applied to a
renewal decision. The possible contribution is a source-backed and physically
tested joint organization outperforming competent alternatives under explicit
successive-change obligations. The next work must establish that comparison or
reject the proposed organization; more terminology cannot resolve it.
