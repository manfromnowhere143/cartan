# Source assessment and limits

Research cutoff: 10 December 2026. This is a problem-directed primary-method
review, not an exhaustive international bibliography or a claim to have mastered
every listed discipline. The narrow result in RESULT.md does not depend on an
unread abstract. Downloading a paper does not establish that its proof, numerical
implementation or hardware has been independently verified.

[source-retrievals.json](source-retrievals.json) records accessed PDF bytes, hashes,
URLs and failures. PDFs/extracted text remain local scratch; they are not
republished. Read scopes below distinguish methods review from discovery.
Search-engine excerpts were used for discovery and publication metadata. No
subscription, access challenge, repository code execution or paid service was
used to obtain the literature.

## Autocatalytic closure, startup and network thresholds

**Hordijk, _A Concise and Formal Definition of RAF Sets and the RAF Algorithm_,
[arXiv:2303.01809v1](https://arxiv.org/pdf/2303.01809v1), 3 March 2023.**
Read the complete definitions and three algorithms. Food closure is constructed
by successively adding products whose reactants are available; RAF pruning also
requires catalyst membership in the generated closure. That membership need not
provide a catalyst at startup. CAF imposes a stronger constructive order. Neither
algorithm supplies finite rates, stock accounting, access, deadlines or service
continuity. A catalyst accelerates chemistry; a missing engineered tool may make
an operation impossible rather than merely slow. Reconstructed the distinction
with a seedless mutually dependent pair; do not reinterpret RAF as a maintenance
schedule.

**Hordijk and Steel, _Autocatalytic Sets Extended: Dynamics, Inhibition, and a
Generalization_, [arXiv:1206.1017v1](https://arxiv.org/pdf/1206.1017v1),
5 June 2012.** Read the molecular-flow examples and Gillespie setup, PDF pp. 3–7;
inhibition definitions were inspected, not the complete complexity proof. Food
is replenished, uncatalyzed startup remains possible, and forward/backward rates
change the apparent advantage of the same RAF structure. The simulations use
illustrative rates and arbitrary time units. They motivate separating kinetic
realization from closure; they supply no spacecraft reaction rate or reliability
parameter. No simulation was rerun here.

**Golnik et al., _Bridging two theoretical frameworks of autocatalysis: RAF sets
and stoichiometric autocatalysis_, [arXiv:2605.25523v1](https://arxiv.org/pdf/2605.25523v1),
25 May 2026, preprint version reviewed.** Read definitions, Propositions 7/10,
Theorem 11 and its construction, and the associated corollary. Under its stated
reaction/catalysis representation, a RAF that is not itself a CAF contains an
autocatalytic stoichiometric submatrix. The construction uses generation order,
a selected cycle and positive flux weights. Thus it would be outdated to assert
that RAF and stoichiometric approaches have no formal connection. The result
does not provide resource-limited timed execution or robustness. No claim of
independent certification of the whole paper's proofs.

**Kim and Sönmez, _Can a self-sustaining chemical network emerge due to just a few
catalysts?_, [arXiv:2611.06033v1](https://arxiv.org/pdf/2611.06033v1),
4 November 2026, preprint.** Read the heterogeneous polymer model, Theorem 1,
Proposition 3 and their relevant proofs; heavy-tail extensions remain unreviewed.
Molecular weights are independent and catalysis edges are conditionally
independent given those weights. The kernel specifies reaction accessibility.
Threshold sufficient conditions use reaction-specific weighted catalyst mass;
counterexamples separate RAF occurrence from an average catalysis statistic.
The upper regime constructs food-generable reactions; the lower regime bounds
possible food-start reactions. This is a specified random ensemble and asymptotic
limit, not a universal engineered-system phase law. Density insufficiency is
already part of the literature, not CARTAN novelty.

**Discovery only:** Golnik et al., _Minimality in Reflexive and Stoichiometric
Autocatalysis_, [arXiv:2609.23602v1](https://arxiv.org/pdf/2609.23602v1),
20 September 2026. PDF retained; metadata/abstract inspected. Detailed minimality
proofs were not reviewed and do not support a claim in this packet.

## Manufacturing closure and physical resources

**NASA, _Replicating systems concepts: Self-replicating lunar factory and
demonstration_, [NTRS 19830007081](https://ntrs.nasa.gov/citations/19830007081),
1 November 1982, chapter from the 1980 study, NASA CP-2255.** Read factory
organization and closure discussion, especially section 5.3.6, printed pp. 219–221;
visually checked printed p. 221. The report separates material, energy and
information closure and distinguishes making each needed part, enough parts and
making them in time. Lightweight imported critical parts remain dependencies
despite high mass closure. Its idealized elemental extraction model does not
prove autonomous factory closure. The argument based on average additional parts
requires an explicit expansion/reuse model; it cannot become a universal threshold
for a cyclic dependency graph. Whole-factory rates and feasibility were not
independently reconstructed here. Treat proposed demonstrations as proposals.

**Metzger, Muscatello, Mueller and Mantovani, _Affordable, Rapid Bootstrapping of
the Space Industry and Solar System Civilization_, J. Aerospace Engineering
26(1), 18–29, January 2013, DOI 10.1061/(ASCE)AS.1943-5525.0000236;
[author-hosted PDF](https://sciences.ucf.edu/class/wp-content/uploads/sites/23/2017/04/Bootstrapping-Space-Industry.pdf).**
Read the strategy and generational assumptions, particularly pp. 19–21. The
distributed industrial growth concept is broader than a synchronized machine
replicating a complete duplicate. Imported advanced equipment and knowledge,
generation retirement and treatment of failures are consequential assumptions.
The growth computation was not independently rerun or accepted as a forecast.
No tonnage, timescale, autonomy-readiness or economic advantage is transferred
to CARTAN. This is conditional modeling, not a demonstrated lunar factory.

**Kosc, Kuperberg, Rajon and Charlat, _Thermodynamic consistency of autocatalytic
cycles_, PNAS 122(18), e2421274122; electronic publication 2 May 2025,
print 6 May 2025; [author manuscript](https://perso.ens-lyon.fr/denis.kuperberg/papers/autocata.pdf).**
Read definitions, mass-action/local-detailed-balance formulation, Theorem 2,
compatibility examples, Appendix 3's reduction and one-variable proof; inspected
the multivariable construction without completing an independent proof audit.
Visually checked the incompatibility proof on PDF p. 6. Isolated minimal cores
can realize a positive flux direction up to scale with unrestricted positive
concentrations; mutually compatible stoichiometric cores can fail thermodynamic
compatibility. Existence of such concentrations is not a reachable sustained
trajectory. Restricted concentrations, startup and deadlines remain additional
questions. The elementary one-variable continuity argument and sign contradiction
were followed independently; solver certificates were not rerun.

**Liang, De Los Rios and Busiello, _Thermodynamic Space of Chemical Reaction
Networks_, [arXiv:2407.11498v4](https://arxiv.org/pdf/2407.11498v4),
16 September 2026; [PRX 16, 041026](https://doi.org/10.1103/g875-ldn5),
26 October 2026.** Read the preprint's overview, chemical-network formulation,
local detailed balance, elementary flux modes and conservation discussion.
Stationary flux decompositions constrain affinities/concentrations under imposed
external chemical potentials. Stationarity is an explicit scope restriction;
chemostats carry external flux. The main bounds and software were not independently
verified here. This supplies a current resource/thermodynamics framework, not a
theorem that an engineered system reaches or maintains its target configuration.

## Reachability, viability, timing and repair

**Murata, _Petri Nets: Properties, Analysis and Applications_, Proceedings of the
IEEE 77(4), 541–580, April 1989;
[scanned primary paper](https://www.dsc.ufcg.edu.br/~abrantes/CursosAnteriores/MVSRP/murata89.pdf).**
The web reader failed; direct PDF retrieval succeeded. Text extraction produced
only page breaks, so PDF p. 12 (printed p. 552) was rendered and read. Reviewed
enabling, the state equation, its necessary reachability condition and transition
invariants. Independently reconstructed the zero-token two-transition deadlock
in RESULT.md. Balanced firing counts ignore order and enabling. Timed/colored
extensions and this paper's full algorithmic survey were not audited. The present
checker uses a finite deadline state graph, not a claimed general Petri-net solver.

**Aubin, Lygeros, Quincampoix, Sastry and Seube, _Impulse Differential Inclusions:
A Viability Approach to Hybrid Systems_, IEEE TAC 47(1), 2–20, January 2002;
[author-hosted PDF](https://people.eecs.berkeley.edu/~sastry/pubs/PDFs%20of%20Pubs2000-2005/Pdfs%20of%20Misc.Others/Aubin/Aubin%2CLygerosImpulseDifferential2002.pdf).**
Read definitions, viability/invariance statements, kernel construction and
non-Zeno qualifications; visually checked printed p. 9. The regularity assumptions
and quantifiers distinguish existence of viable runs from all-run invariance.
An infinite hybrid event sequence need not extend over infinite real time.
RESULT.md independently derives only the finite deterministic special case.
It does not claim to verify the paper's continuous proofs or to compute a
spacecraft hybrid kernel. Recursive feasibility requires a sound terminal
continuation condition; repeatedly solving a finite horizon alone does not supply it.

**Chatterjee, Doyen, Henzinger and Raskin, _Generalized Mean-payoff and Energy
Games_, [arXiv:1007.1669v4](https://arxiv.org/pdf/1007.1669v4), 2 October 2010.**
Read the model, strategy and objective definitions and finite-memory argument's
well-quasi-order construction, PDF pp. 1–5. Energy objectives constrain every
prefix sum; mean-payoff constrains averages. Their equivalence result uses specified
strategy classes and an existential initial-credit problem. It cannot justify
a spacecraft with a fixed, insufficient storage budget. Multiple resource
dimensions can require memory; no general memoryless assertion is made here.
Complexity proofs and full strategy synthesis were not reproduced.

**Kawamura, _Proof of the Density Threshold Conjecture for Pinwheel Scheduling_,
[arXiv:2606.27104v2](https://arxiv.org/pdf/2606.27104v2), 10 August 2026,
accepted PNAS 123(32), e2530214123; preliminary STOC 2024 result.**
Read sections 1–4, including folding to a finite family and the state-graph method;
inspected section 5. The large exhaustive certificate for the uniform bound was
not rerun. Our elementary obstruction, equal-density example and tiny finite
verification are separately derived in RESULT.md. Recurring unit-time operations
are an established maintenance problem. This source supplies prior art, not a
new CARTAN scheduling algorithm. A maximum-gap constraint differs from average
frequency and from deadlines checked only in aligned blocks.

**Lindqvist, _On the Statistical Modeling and Analysis of Repairable Systems_,
Statistical Science 21(4), 532–551, 2006;
[arXiv:0708.0362v1](https://arxiv.org/pdf/0708.0362v1), 2 August 2007.**
Read sections 3.1–3.2 and the trend-renewal definition in 3.4, plus observation/
censoring qualifications. Perfect repair, minimal repair and virtual-age changes
are different stochastic assumptions. A trend-renewal model can combine recurrent
replacement with wear elsewhere. Constant baseline hazard makes virtual-age
reductions uninformative about the rate; fitting such a model does not prove
physical rejuvenation. No dataset, hazard family or repair-effectiveness parameter
is selected for CARTAN. Statistical likelihood and empirical examples were not
independently fitted.

**Current extension, limited review:** Fujiwara, Gutowski, Ouchi and Wolff,
_A Simple Computer-Assisted Proof of the 5/6-Bound for Real-Period Pinwheel
Scheduling_, [arXiv:2611.10624v1](https://arxiv.org/pdf/2611.10624v1),
7 November 2026. Read abstract and scheduling definition; folding/SMT certificates
not audited. Its real-period requirement constrains multiple occurrences over
multiple windows, not just rounding a maximum gap. It is a preprint lead and
is not needed to prove our integer counterexample.

## Demonstrated capabilities and negative operational evidence

**NASA RRM3, primary mission reports:**
[12 April 2019 failure update](https://www.nasa.gov/technology/robotic-refueling-mission-3-update-april-12-2019/)
and [23 October 2020 tool-operation report](https://www.nasa.gov/missions/station/nasas-refueling-mission-completes-second-set-of-robotic-tool-operations-in-space/).
Read both report bodies. Cooler power-up failure led to methane venting and loss
of the planned cryogenic transfer. Later Dextre operations connected a hose while
using a second tool to inspect the connection. These distinguish demonstrated
mechanical/inspection operations from the lost fluid-transfer objective and show
the relevance of supporting utilities. They are not an identified stochastic
failure model, a self-renewing servicer, or proof that every architecture has the
same failure. Reported operations used ISS/Dextre infrastructure.

**Wang et al., _Self-reconfiguring modular robotic boats_,
[Nature Communications 17, 5626](https://www.nature.com/articles/s41467-026-74527-6),
9 July 2026.** Initial primary-page opening failed; a
[hosted copy of the published paper](https://marvelmind.com/pics/2026_nature_comms_robot_boats.pdf)
was retrieved. Read hardware/localization, the experiment description, limitations
and the opening hardware/controller methods; supplementary proofs, videos and
data were not audited. Eight boats were physically tested with fixed ultrasonic
beacons in a controlled tank; the larger 64-module case was simulation. Coordination
retains central high-level assignment. Reported deadlocks, low-speed actuation
limitations and intermittent localization loss qualify the demonstration. This
is real physical reconfiguration, not renewal of connectors, motors, computation,
power or the external reference infrastructure. It supplies no space-environment
qualification or sustained-renewal result.

## Access limits, coverage gaps and next source work

- The direct ENS energy-games URL timed out; the pinned arXiv alternative was
  retrieved. PMC pages for two background autocatalysis papers presented access
  challenges; they were not bypassed or treated as read.
- The Nature pages for the boats and _Remote disassembly of electronics-free
  modular structures_ initially failed in the web reader. The latter remains
  discovery only. OSAM-1 review reports and newer commercial servicing announcements
  were located but not assessed as operational evidence here.
- Neither newest preprint search results nor this selected review prove exhaustive
  coverage through December. The mathematical counterexamples do not depend on a
  claim of exhaustive novelty search.
- A genuinely new contribution would require a physical operation contract,
  measured duration/degradation/access bounds, comparison with timed maintenance
  and viability literature for that contract, and a sound abstraction argument.
  Source familiarity cannot substitute for those missing facts.
