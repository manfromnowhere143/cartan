# Primary frontier and parameter assessment

Accessed 10 December 2026. This is a focused comparison, not an exhaustive
international literature/patent search. “Not demonstrated in the inspected
record” does not mean impossible or absent from all work by that program.
[Retrieval metadata](source-retrievals.json) identifies exact downloaded bytes,
versions and failures. Source PDFs remain outside the repository. Read scope
below is deliberately narrower than claiming mastery of every full programme.

## Existing physical systems and closest methods

| Primary record | Methods/capability inspected | What it does not establish for this comparison |
|---|---|---|
| [NASA 2026 ISAM State of Play](https://ntrs.nasa.gov/citations/20260008638), publication 8 October 2026; [served PDF](https://assets.science.nasa.gov/content/dam/science/missions/isam/ISAM_State_of_Play_2026.pdf) | Inspected introductory inclusion criteria and relevant interface/robotic assembly entries, not all entries. This is a hardware-oriented catalogue and excellent discovery source. | A catalogue specification is not a retrieved qualification curve or a complete lifecycle comparison. NASA's [29 October article](https://www.nasa.gov/humans-in-space/commercial-space/nasas-isam-state-of-play-the-industry-standard-for-space-servicing-assembly-and-manufacturing/) says 368 pages; the retrieved file has **454 PDF pages**. Hash/version controls the citation; discrepancy unresolved. |
| [ARMADAS, Science Robotics, 2024](https://ntrs.nasa.gov/api/citations/20230005194/downloads/SciRobotics-ARMADAS_System_Paper_Distribution.pdf), DOI 10.1126/scirobotics.adi2746 | Read system results, local alignment, build experiment, discussion and hardware/build methods. A 256-voxel shelter was assembled with transport/fastening robots. Structural geometry supplies local reference; automation includes detection and recovery. | Build methods used a seed structure, manual voxel loading, tethered transport power and manually exchanged fastening-robot batteries; a spare fastening robot could substitute during maintenance. Reported 4.2 days is cumulative operation, not uninterrupted autonomy. It does not establish replacement of every enabling resource while preserving an operating payload's thermal service. |
| [ASSEMBLERS, AIAA 2020-4132](https://ntrs.nasa.gov/api/citations/20205007550/downloads/Assemblers_Ascend_v2.7.pdf) | Read modular Stewart-platform hardware, power, kinematics/control/load scaling and conclusions. Reconfigurable six-axis modules, mechanically coupled with power/data routing, provide a serious transferable-support precedent. | The paper describes integration toward a ground demonstration. Its full-load power comes from a wall supply; limited batteries are not the same capability. The 2026 catalogue reports ground prototypes. No inference of closed support-resource renewal follows. |
| [Smith et al., ICRA 2024, Self-Reconfigurable Robots for Collaborative Discrete Lattice Assembly](https://cba.mit.edu/docs/papers/24.05.ICRA.pdf) | Read functional PCB voxels, reversible joints, robot construction, collaborative assembly and limitations. A robot assembled another robot which then contributed to construction; structural electronics and recursive robotic construction are established prior art. | Manually supplied prepared parts, central planning and the build substrate remain boundaries. Joint compliance/cantilever deformation limits later motion, and the planner does not fully incorporate deformation. The demonstration does not certify continuous payload heat rejection or replacement of all physical reference providers. |
| [DARPA NOM4D orbital assembly report, 5 November 2026](https://www.darpa.mil/news/2026/nom4d-program-demonstrates-automated-in-space-assembly) | Read the primary mission report of Caltech's orbital truss assembly, using a gantry/custom joints hosted by Momentus Vigoride. | The host provides power, communication and observation. This is primary programme reporting, not an accessible complete test log. Do not promote it into a demonstration of renewing the host/support itself or infer complete antenna assembly from a headline. |
| [Fu, Gloyd and Kostitsyna, Automated Multi-Robot Assembly of Compliance-Optimized Structures](https://ntrs.nasa.gov/citations/20240000491), 2024 | Read compliance optimization, material movement cost, discrete matching/path planning and the conclusion. Keyframe structures and reconfiguration sequences are co-designed, with a Wasserstein movement approximation. | The authors explicitly retain the problem of controlling structural integrity **between** optimized frames. This is not evidence that all intermediate states preserve all essential services. It also does not supply thermal transfer or complete support-renewal budgets. |
| [Towards scalable on-orbit assembly: Reconfigurable hardware and algorithm design](https://doi.org/10.1016/j.ast.2026.111788), July 2026 | Accessible abstract/highlights identify reconfiguration hardware and hierarchical task/path methods. | Full methods were not successfully retrieved. No correctness, dimensional performance or novelty conclusion is imported from the abstract. |
| [Zhao and Kirkegaard, Sequence planning and physics-informed robotic simulation for assembly of deformable beam structures](https://doi.org/10.1016/j.autcon.2026.107114), October 2026 | Accessible abstract and public-code pointer identify sequence optimization and coupled structural/robotic simulation. | Full article methods were not retrieved or reproduced. It is a close contemporary lead, not evidence for CARTAN's numerical advantage. |

ARMADAS and MIT already invalidate any blanket novelty claim for autonomous,
modular or recursively productive construction. The comparison here asks a narrower
question about continuous useful service and the complete mass of transferring
support. The accessible sources do not prove that this narrower engineering problem
has no existing solution. Conventional bypasses and servicing practices are direct
competitors; absence of a paper using CARTAN's wording is not a research gap.

## Interfaces: keep variants and evidence classes separate

**MOSAR/HOTDOCK primary design record.** Read [Design Definition File v1.1.0,
25 August 2020](https://www.h2020-mosar.eu/wp-content/uploads/2021/08/MOSAR-WP3-D3.7-SA_1.1.0-HOTDOCK-Design-Definition-File.pdf),
mechanical geometry, actuation, sensing, mechanical simulations and thermal design.
Visually inspected Figure 4.1 and Table 4.4. The active interface is 148.5 mm in
diameter, approximately 97.2 mm high, with mass 1.45 kg ±10%; active thermal is
1.60 kg ±10%. Axial/bending values of 2000 N/250 N m are **simulation** results
with the stated factor, not qualification used here. The thermal option is fluid
transfer: 2500 W, 2.12 L/min maximum flow, 15 bar maximum pressure, 2 bar reference
drop, 400 ±10 N connection force and a 1000-cycle minimum specification.
Those values are not necessarily one simultaneous operating point. No dry
contact conductance or CARTAN failure probability is supplied. Locking time
20–30 s is not total transformation duration.

[MOSAR Detailed Design v1.2.0, 24 November 2020](https://www.h2020-mosar.eu/wp-content/uploads/2021/08/MOSAR-WP3-D3.6-SA_1.2.0-Detailed-Design-Document.pdf),
§§5.4.1–5.4.3, distinguishes the 400 mm space concept from the 350 mm ground module.
Its power/thermal ground system uses external power and a fan-cooled fluid loop.
Read module geometry, integration and power/mass budgets; these are design
estimates. They motivate scale but do not provide an on-orbit thermal environment
or a measurement of our imposed 100 W load.

[HOTDOCK User Manual v1.0.0](https://www.h2020-mosar.eu/wp-content/uploads/2020/06/MOSAR-WP2-D2.7-SA_1.0.0-HOTDOCK-User-Manual-.pdf),
§§4.4 and 6.4, has a payload manipulation sequence with two active interfaces and
power/data handover. Its then-current version did not yet include the thermal
interface. This chronological difference matters. The 2026 catalogue instead
lists 2.6 kg, 600 N m and 20–50 W for HOTDOCK; do not silently combine those
entries with the 2020 DDF into a fictitious tested unit. Variant reconciliation
and current test data are open procurement/research inputs, not completed work.

[SIROM 2.0, Acta Astronautica, publisher record](https://www.sciencedirect.com/science/article/pii/S009457652200532X)
describe multifunctional mechanical/electrical/data/fluid interfaces and TRL-6
testing. Accessible abstract/introduction inspected; full test curves were not.
Use it as close prior art, not as a calibrated alternative model.

[iBOSS/iSSI official description](https://www.iboss.space/) provides another direct
precedent for replacement of shared spacecraft infrastructure and interfaces used
as robotic connections. The manufacturer description and NASA's 2026 catalogue
report the 2022 ISS demonstration. A current detailed datasheet was unavailable;
NASA's 5 W/K entry and version-dependent thermal claims are not used as contact
measurements. Multifunctional interfaces and replaceable supporting infrastructure
cannot be claimed as CARTAN inventions.

## Quantitative inputs and stronger thermal alternatives

| Input | Primary/source provenance and use | Limitation |
|---|---|---|
| Aluminum k(T), E(T) | [NIST 6061-T6 material-property fits](https://trc.nist.gov/cryogenics/materials/6061%20Aluminum/6061_T6Aluminum_rev.htm). Thermal integration stays within 285–295 K; elastic modulus evaluated at 293 K. Coefficients retained in code/results. | NIST fit errors are not manufacturing, degradation or system uncertainty bounds. No extrapolation beyond the listed temperature ranges. |
| Aluminum density | Nominal 2700 kg/m³, consistent with the published property table in [Rong et al., Crystals 2021, 11, 205](https://www.mdpi.com/2073-4352/11/2/205). | Nominal material assumption, not measured stock density. No strength qualification borrowed from the welding study. |
| Graphite | [Panasonic PGS properties](https://industrial.panasonic.com/cdbs/www-data/pdf/AYA0000/AYA0000C59.pdf), manufacturer [mirror](https://mediap.industry.panasonic.eu/assets/imported/industrial.panasonic.com/cdbs/www-data/pdf/AYA0000/AYA0000C59.pdf), PDF p.3, dated 27 December 2022. Table visually checked. 25 µm: 1600 W/(m K), 1900 kg/m³; 10 µm: 1950 W/(m K), 2130 kg/m³. | In-plane sheet reference values explicitly not guaranteed. Match density and conductivity from the same thickness. Bending-cycle entries are not assembled-shunt reliability data. Encapsulation, through-thickness coupling, bending, terminations and stock lengths constrain real transport. |
| PCM | [NASA Small Spacecraft Thermal Control, §7.2.9](https://www.nasa.gov/smallsat-institute/sst-soa/thermal-control/) and [Choi, 2012, PCM heat-exchanger mini-panels for ISS payload transfer](https://ntrs.nasa.gov/api/citations/20120015406/downloads/20120015406.pdf). Read handbook discussion and transfer concept/thermal analysis. | Storage through interrupted thermal support is already known. It needs conductive packaging and subsequent recharge/rejection. No complete CARTAN PCM assembly mass is inferred from wax latent heat. |
| 2026 graphite/PCM research | [Yu et al., Flexible Graphite Thermal Strap Integrated with Phase Change Materials](https://doi.org/10.1002/adem.202503214), published 26 July 2026. Accessible abstract describes a graphite/PCM assembly and vacuum testing. | Full methods not read; reported composite properties are not complete device performance for this geometry. This is a further warning against claiming graphite/PCM combinations as original. |

The ECSS Part 10 PCM handbook timed out and Redwire's QStore PDF returned HTTP
520 locally. Browser-accessible QStore information was inspected only as a lead;
no complete device mass or current TRL is taken from it. The source-retrieval log
retains failures. The Panasonic local timeout was resolved once through the
manufacturer's alternate host, not by an unbounded retry process.

## Reliability and joint design precedents

The retained [ISS supportability assessment](../minimum-support/continuation-sources.md)
was reread: NASA's K-factor compares failure categories/counts, not failures per
carrier exchange; MaRS summary access does not supply an event/exposure dataset;
spares models have explicit count-distribution and dependence assumptions.
[Owens's 2019 MCROSS thesis](https://mers-papers.csail.mit.edu/Theses/Andrew%20Owens/Owens%20PhD%202019.pdf),
already inspected in the [inverse-design review](../inverse-renewal/SOURCES.md),
is close prior art for joint hardware, maintenance, redundancy and logistics
design. This phase reuses those method limits, rather than making up failure
rates or declaring a broad optimization formulation new.

## Consequence for originality

Fourier conduction, Cauchy–Schwarz, beam compliance, temporary bracing, thermal
straps, make-before-break support and serviceable interfaces are established.
The modest technical contribution here is the **auditable rejection and complete
overhead boundary for a specified candidate**, strengthened by a competent graphite
comparator. It is not proof of an unexplored scientific field, a patent position,
a globally minimal design or a new physical machine. A subsequent mechanism must
survive this physical accounting and a more specific prior-art comparison before
an originality claim is justified.
