# Reliability and supportability: next methods review

**Continuation:** [ADR-014](../../decisions/ADR-014.md) and the
[updated packet](README.md) supersede this note as the current work selection.
The original requirements and unresolved research below remain historical context;
the full stochastic extension is not claimed complete.

10 December 2026. Added after Daniel's latest instruction. **Discovery only:**
the records/excerpts below were located through primary NASA sources; their full
methods have not been read in this block. Do not cite this queue as a completed
assessment, use its excerpts as calibrated CARTAN parameters or infer database
access from a public description.

Immediate priority is now [the concentrated problem](next-problem.md), including
[ISS induced K-factor analysis](https://ntrs.nasa.gov/citations/20090033144)
(publication 14 September 2009) and [ISS operational supportability](https://ntrs.nasa.gov/citations/20200002558)
(publication 8 July 2018; acquired 2020). Their metadata/abstracts were checked;
full methods remain unread here. Do not equate aggregate induced-failure factors
with per-renewal probabilities. The wider queue below is deferred background.

| Primary starting record | Question for the full-method review |
|---|---|
| [MaRS, NTRS 20160005891](https://ntrs.nasa.gov/citations/20160005891), publication 2 May 2016 | What underlying operating-hours, failures, configuration and mass data are actually accessible? The description combines multiple ISS sources; a database description is not the data. |
| [MaRS project, 20160005652](https://ntrs.nasa.gov/citations/20160005652) and [MaRS database, 20170011660](https://ntrs.nasa.gov/citations/20170011660) | Reconcile versions and the different System/Source expansions in titles; identify uncertainty and provenance rather than treating MaRS as one universal model. |
| [Challenges of Sustaining the ISS, 20120014060](https://ntrs.nasa.gov/citations/20120014060) | How are predicted and observed failure rates, exposure, error factors and spares sufficiency combined? What assumptions would fail after upgrades? |
| [2020 ORU upgrade/failure analysis presentation, 20205005515](https://ntrs.nasa.gov/citations/20205005515) | How does the method retain useful historical evidence while accounting for a changed failure mechanism? Check small samples, censoring and applicability. |
| [Supportability paper, 20110015914](https://ntrs.nasa.gov/citations/20110015914) | Trade spares granularity against diagnosis, crew time, tools, work area and logistical support. |
| [CLEAR recommendations, 20110006369](https://ntrs.nasa.gov/citations/20110006369) | Which component repairs are feasible, under which design and training requirements? |
| [CLEAR PRACA analysis, 20110007100](https://ntrs.nasa.gov/citations/20110007100) | Inspect failure taxonomy, denominator and selection rules before using any repairability percentage. |
| [Component Repair Experiment-1, 20120003735](https://ntrs.nasa.gov/citations/20120003735) | Separate demonstrated microgravity tasks from whole-system fault isolation, reliability and supportability. |
| [Lower Level Repair Can Easily Fail Due to High Complexity, 20205005158](https://ntrs.nasa.gov/citations/20205005158) | Adversarial comparator: when does extra repair machinery, diagnosis and maintenance erase spares savings? |

Next locate current primary methods and standards for repairable systems,
common-cause/dynamic failures, physics of failure, uncertain reliability and
architecture optimization. Verify actual revision/date and model scope. Compare
renewal, imperfect repair/virtual-age, semi-Markov, dynamic fault-tree/Petri-net,
robust and evidence-updating formulations only where they represent the governing
problem. No probability family is selected by this list.

Seek a useful-service/lifecycle result under explicit causal logistics and
degradation, not another synthetic failure simulation. A finite reserve can be
exhausted by an admitted supply delay; a repair can consume its own remaining
support; an added interface can create a common failure. Conversely, strong
external supply or inexpensive replacement can eliminate the supposed benefit of
recursive renewal. Each is a hypothesis to bound or refute, not a conclusion
about all missions. Compare LEO, GEO, cislunar, lunar-surface and large-construction
regimes before selecting a demonstrator or market.
