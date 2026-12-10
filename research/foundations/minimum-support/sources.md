# Primary evidence and method applicability

Accessed 10 December 2026. This is a bounded review for a physical design question,
not an exhaustive novelty assessment. [File receipts](source-retrievals.json)
retain original URLs and hashes. Dates below identify records/versions, not
assumed dates of hardware qualification. No source PDF is republished.

## ISS: power infrastructure supporting its own repair

The 2017 event was not initially a complete power failure. The 2019 event was.
The public daily reports establish operations and dependencies, but do not expose
complete as-flown schematics, all connector sequences, calibrated load traces,
robotic power budgets or every abort procedure.

| Primary record, relevant paragraph read in full | What it establishes | Limit for CARTAN |
|---|---|---|
| [25 April 2017](https://www.nasa.gov/blogs/stationreport/2017/04/25/iss-daily-summary-report-4-25-2017/) | MBSU 2 lost command/telemetry while still supplying downstream 2A/2B converters. Five of seven DDCUs had parallel units; the other two could use contingency jumpers. Two spares were aboard. | Loss of observability/control differs from loss of delivery; spares alone are not an executable repair. |
| [5 May 2017](https://www.nasa.gov/blogs/stationreport/2017/05/05/iss-daily-summary-report-5-05-2017/) | SPDM moved the spare from ESP-2 to its temporary platform, worked retention bolts and performed replacement on S0. The plan included DDCU switching to remove temporary jumpers. | Planned converter power cycling prevents interpreting general station continuity as zero interruption at every load. |
| [8 May 2017](https://www.nasa.gov/blogs/stationreport/2017/05/08/iss-daily-summary-report-5-08-2017/) | Replacement and checkout succeeded. The failed unit was stowed; the crew removed Lab SPDA and Lab Truss contingency jumpers after checkout. These had maintained downstream supply during replacement. Nominal configuration was restored. | Actual temporary support, commissioning and restoration; no proof the temporary-support mechanism itself was renewed. |
| [29 April 2019](https://www.nasa.gov/blogs/stationreport/2019/04/29/iss-daily-summary-report-4-29-2019/) | MBSU 3 bus loss affected channels 3A/3B, Ku-band, AMS, CMG-3 and SSRMS redundancy. Ku-band returned; AMS moved to 4A. An attempted CMG heater supply tripped, with thermal deadlines active. A power-supply fault was being considered. | Prior service loss and recovery, not universal uninterrupted service. A plausible cause is not a confirmed root cause; an alternate path can also fail. |
| [30 April 2019](https://www.nasa.gov/blogs/stationreport/2019/04/30/iss-daily-summary-report-4-30-2019/) | Node 1 Y/contingency jumpers and removal of channel isolation restored loads except those on DDCU P13A. Robotic replacement was planned. | Recovery was incomplete at this checkpoint. Do not erase the exception. |
| [2 May 2019](https://www.nasa.gov/blogs/stationreport/2019/05/02/iss-daily-summary-report-5-02-2019/) | Ground robotic controllers installed and checked the spare overnight. MSS redundant power returned and the associated restriction on SpaceX-17 launch was removed. | Successful servicing depended on usable robotic capability and restored its redundancy; it was not autonomous self-construction. |

[Van Cise et al., *Experiences with Extra-Vehicular Activities in Response to
Critical ISS Contingencies*, NTRS 20160003091](https://ntrs.nasa.gov/citations/20160003091):
read the abstract, selected lessons passages in §§III–V, MBSU case in §VI and relevant future-work
passages in §IX. Its earlier MBSU loss-of-communication case retained delivery;
damage to a bolt receptacle complicated spare installation. The report distinguishes
repair preparation from preparation for an additional failure. It explicitly
identifies power to the robotic arm as a reason MBSU failure could require EVA,
and discusses jumpers to reduce that dependency. Those are historical plans in
this paper, not proof that every later configuration used a particular jumper.

**Engineering extraction:** draw the failed utility, protected loads, alternate
paths, servicing machinery, attachment/retention, ground/crew authority, checkout
and recovery resources together. The useful precedent is dependency-aware servicing.
Do not claim the ISS demonstrated CARTAN's proposed G0–G4 sequence.

## Temporal graph papers: full method bodies read, applicability restricted

[Michail et al., arXiv:2608.02227v1, 3 August 2026](https://arxiv.org/abs/2608.02227v1).
Read §§1–6 including constructions/proofs; inspected PDF page 3 visually. The
model has a fixed directed footprint and one time label per edge. A move changes
one label; strict temporal paths use increasing labels. Each designated source
must reach all nonsources. Theorem 1 constructs a shortest sequence for one source
using a merged-label temporal Dijkstra. Theorem 2 reduces directed edge-disjoint
path reconfiguration to prove PSPACE-hardness for two sources. DAG and
almost-tournament results exploit particular footprint structures; moves are
reversible. This is not a hardness result for spacecraft power-path replacement.
Its transferable lesson is to specify allowed moves and intermediate obligations;
capacities, durations, material removal, irreversibility and uncertainty are absent.

[Sievers et al., arXiv:2510.15593v3, 6 October 2026](https://arxiv.org/abs/2510.15593v3)
(original submission 17 October 2025). Read §§1–6 and Appendix A, including proofs;
visually inspected page 6's bridge partition. Undirected temporal-edge occurrences
are relabeled between a fixed number of snapshots; every snapshot must remain
connected, and edge multiplicity per vertex pair is conserved. Bridge partitions
yield changeability layers and Theorem 4's O(M³) decision/construction algorithm,
with sequence length at most 2M². Theorem 10 reduces Set Cover for logarithmic
inapproximability of shortest sequences; Appendix A relates spanning-tree sequences.
Snapshot connectivity differs from source temporal reachability in the other
paper. Neither is a voltage, thermal, isolation or service guarantee. Their
reconfiguration index also differs from time inside a temporal graph.

These results justify explicit intermediate-state analysis, not importing an
algorithm or a new mathematical vocabulary before matching the physical model.
Reading the proofs is not independent replication or a complete novelty search.

## Strong established engineering comparisons

[Zhang et al., arXiv:2101.06512v2, 10 June 2021](https://arxiv.org/abs/2101.06512v2),
*A Two-Level Simulation-Assisted Sequential Distribution System Restoration Model
With Frequency Dynamics Constraints*. Read abstract, formulation in §III,
equations (2)–(37), rolling-horizon method in §IV and conclusion; not a full
replication of numerical experiments. MILP switching/load restoration is coupled
to transient inverter simulation. The model uses linearized unbalanced DistFlow,
radial isolated microgrids and monotone restoration constraints. This already goes
beyond final-topology connectivity. A DC parallel-source replacement with removals,
hot connection and common-return faults does not meet those assumptions. Transfer
the requirement to verify transients, not its feeder equations or parameter values.

[Ongaro and Ousterhout, *In Search of an Understandable Consensus Algorithm*,
extended paper](https://raft.github.io/raft.pdf): read §§5.6–6, including joint
consensus, separate majorities, new-member catch-up and retiring-member effects.
Consistency and timely availability are distinct. Membership handover is prior
art; it does not establish continued power or absence of a physical common cut.
No Raft implementation is selected for the demonstrator.

[Hasseeb and Asfoor, AMPS thermal analysis, TFAWS 2026 / NTRS
20260007817](https://ntrs.nasa.gov/citations/20260007817): read slides 3–18,
summary/next steps 29–31 and selected backup modeling tables; detailed temperature
plots were not independently reproduced. Government reference modules use shared
chassis/backplane and heat-removal interfaces. The work distinguishes prototype
design from flight designs; conduction, trace mapping, inter-module heating and
thermal-interface geometry matter. Testing was a next step in this presentation.
Modular spacecraft power electronics and their thermal co-design are established
competitors. A common chassis or cold plate must be counted if CARTAN proposes
renewing the support mechanism itself.

Robotic construction: retain the earlier [ADR-013 method audit](../renewability/sources.md)
of MIT's 2024 assembler, MIT/NASA reconfiguration and NASA ARMADAS. Those methods
were read in the preceding block and are not newly replicated here. Do not
restate robot construction as CARTAN novelty or omit feed, power, fixtures and
planning assumptions. The inaccessible June 2026 paper remains inaccessible at
the method level; its institutional description is not a substitute.

## Component reference; no purchase or design release

[TI LM74800EVM-CD guide SLVUBU3A, revised October 2020](https://www.ti.com/lit/ug/slvubu3a/slvubu3a.pdf):
read introduction and connector/control descriptions; visually inspected page 4
schematic. Full test procedures, layout, BOM tolerances and two-board operation
remain to review. The local circuit is a possible ingredient, not a demonstrated
mutual-support assembly. The [LM7480 datasheet SNOSDD8, December 2022](https://www.ti.com/lit/ds/symlink/lm7480.pdf)
shutdown/application sections identify the always-on intermediate-node body-diode
path. Complete operating-corner and SOA review is unfinished.

Retrieval correction preserved: an initially tried guide URL returned
**LM76005QEVM**, a different converter. It is explicitly excluded in the receipts;
the correct LM74800 guide was then obtained through TI's product-page link.
No specification from the wrong guide enters the candidate.

## What remains unresolved

The reviewed literature establishes powerful precedents. It does not establish
a new CARTAN contribution, minimum total lifecycle cost, a physically executable
G0–G4 sequence or an architecture without permanent internal anchors. Before
ADR-014, review the candidate's actual current paths, physical removal geometry,
measurement limits, fault recovery and conventional competitors. Expand literature
only where a specific uncertainty could change that decision.
