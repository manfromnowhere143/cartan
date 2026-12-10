# CARTAN: direction after the frontier review

10 December 2026. Research decision under Daniel's explicit instruction to lead
the evaluation and select the reference mission. Starting HEAD
`b4b2b71897eb3b2ae059ae9a62cabb0020807bef`.

## Judgment

**Continue the long-term mission; sharpen and redirect the next technical work.**
CARTAN is a disciplined early research program. It is not yet a demonstrated
frontier technology, a validated spacecraft architecture or a differentiated
space company. No evidence supports ranking it above NASA, SpaceX or the best
academic teams. That judgment is about demonstrated capability, not the limit
of what this project could become.

The valuable destination is **spacecraft whose useful capabilities can improve
after launch without replacing the whole asset**. The candidate contribution is
more specific: design the replaceable assemblies, their physical coupling and
their evidence together, so a bounded upgrade can be assessed with substantially
less recurring engineering while preserving explicitly checked system margins.
The advantage must include the cost of creating and maintaining that evidence.

This is a research hypothesis, not an invention established by this review. The
[source ledger](frontier-sources-2026-12-10.md) identifies substantial overlap.
The decision is recorded in [ADR-008](../decisions/ADR-008.md); the concrete
selection is [CPR-0](reference-mission-2026-12-10.md).

The [design screen](design-screen-2026-12-10.md) adds an important restriction:
do not build a compression-only replacement product. An existing accelerator
can receive a useful in-orbit update. Physical upgrades must beat software,
reprogrammable acceleration and initial headroom as well as conventional swaps.
The selected cassette is a research reference, not proof of a necessary purchase.

## What the repository actually establishes

| Layer | Present evidence | Missing for the selected direction |
|---|---|---|
| Interrupted exchange | Five separate offline studies; retained null/baseline-sufficient findings | Applicable physical observations and a consequential recovery gap |
| Information after change | RCA-1's exact conditional calculation; ordinary algebra sufficient | Measured uncertainty and recurring engineering benefit |
| Physical architecture | ADR-006/007 hypotheses and proposed study | Characterized interfaces, integrated resource margins, representative hardware |
| Software architecture | Explicit truth/observation/command separation and frozen v1 fixture contract | A deployed, validated post-change assessment system |
| Visual laboratory | Integrated presentation and synthetic fixtures | It supplies no physical or comparative evidence |
| Company thesis | A plausible problem and several product routes | Customer demand, acquisition economics, repeat usage and defensible advantage |

The earlier single-axis work should remain a useful information/calibration
reference. It should no longer be the mandatory first apparatus. A real upgrade
must add useful function, and the first discriminating study should expose at
least one unchanged subsystem affected by the change. Another scalar calculation
cannot establish that property.

## Where the frontier really is

Three boundaries matter more than a list of new algorithms.

**Assembly versus sustained useful operation.** MOSAR already integrated multiple
modular subsystems in a laboratory. Arkisys publicly describes both persistent
hosting and integration support. A CARTAN demonstration that merely connects two
modules or generates their paperwork would leave the central competitive question
unanswered. [MOSAR](https://cordis.europa.eu/project/id/821996/reporting),
[Arkisys](https://www.arkisys.com/nihonbashi-2026).

**Prediction versus a justified decision.** Compositional learned models can
accelerate design exploration. They do not automatically bound an unseen
configuration's worst error. The opportunity is to determine when old evidence
remains applicable, which measurements resolve the remaining uncertainty, and
which global obligations must be checked again. [TFCN](https://arxiv.org/html/2610.00237v1).

**Autonomy versus authority.** Flight learning experiments already exist.
Their demonstrated value comes with particular sensors, actuators, timing and
fallback conditions. A large model can propose a configuration, inspection or
analysis; it cannot make its own physical assumptions true. Use a separately
checked decision path and explicit operating authority.
[LeLaR](https://arxiv.org/html/2512.19576v5),
[incremental testing](https://arxiv.org/html/2610.20433v1).

These observations justify an ambitious physical systems program. They do not
justify adding a foundation model, differentiable simulator, new connector and
flight controller to the first prototype at once.

## Choice of initial application

The following is an engineering trade, not a numerical market ranking. No
customer interviews or private cost records were obtained.

| Candidate | Why it matters | Main obstacle for CARTAN now | Decision |
|---|---|---|---|
| Persistent civilian instrument host with replaceable processing | Useful upgrades; measurable thermal/power/data interactions; functional ground analogue possible | Must beat software updates, conventional modular integration and whole-host replacement | **Select as reference mission** |
| HWO-class instrument servicing | Long-lived science assets and replacement instruments give a strong destination | Optical stability, contamination, access and mission-specific acceptance greatly exceed the present evidence | Retain as later applicability challenge, not first host |
| Autonomous assembly of large apertures/structures | Can enable geometries unavailable at launch | Established programs; coupled flexible dynamics and robotic operations would dominate the first study | Later extension only if the first interface/evidence benefit transfers |
| Orbital data center for terrestrial workloads | Very large potential scale and rapid processor obsolescence | Economics require simultaneous closure of heat rejection, power, networking, reliability and replacement | Do not make this the initial business assumption |
| Generic servicing robot or universal connector | Broad ecosystem relevance | Crowded scope; no specific unmet mechanism requirement identified | Integrate/evaluate existing approaches first |
| Change-assessment software alone | Lowest physical capital; potentially useful engineering service | Can collapse into report automation without a differentiated technical benefit | Keep as a legitimate outcome if it wins the comparison |

NASA's HWO material supports the long-term servicing motivation, not CARTAN's
access to that mission. The orbital-compute analysis supports studying constraints,
not an investment return. [HWO](https://science.nasa.gov/astrophysics/programs/habitable-worlds-observatory/engineering/),
[compute feasibility](https://arxiv.org/html/2604.27197v1).

## What changes in the design

1. **Choose coarse functional replacement boundaries.** Begin with a processing
   cassette while retaining the instrument and host. Study the cost of heat and
   power paths, access, calibration and reinstall history. Do not assume maximum
   modularity is optimal.
2. **Reserve and measure system resources.** The allowed change family includes
   useful-output, power, heat, timing and mechanical envelopes. An installed module
   can be compatible at its connector yet incompatible with the whole platform.
3. **Make evidence reuse conditional.** Keep configuration identity, model validity,
   measurements, uncertainty and requirement decisions as separate records. A
   successful self-description or signature proves neither installation nor physics.
4. **Use conventional engineering as the real competitor.** Include similarity
   arguments, robust margins, existing telemetry, passive separation and additional
   sensing. NASA already permits scoped heritage arguments; “retest everything”
   is not the baseline. [GEVS B §2.2.3](https://standards.nasa.gov/node/791).
5. **Earn advanced computation.** Start with interpretable coupled models. Admit
   learned surrogates or active measurement selection when they save total work
   at maintained decision quality. Use separate validation for a policy that changes
   what is measured; passive replay cannot establish its prospective value.

## What would constitute an important result

For a finite family of functionally different replacements, show that an unfamiliar
upgrade can be accepted, restricted or rejected using less new characterization
and engineering than a strong conventional method. Demonstrate the resulting
useful capability and preserve the unchanged payload's requirements. Test withheld
revisions, reinsertion, drift, lost history and exhausted shared resources. Report
the cases where the model correctly refuses to conclude.

Then show where the benefit came from: physical separation, ordinary extra sensors,
automated reasoning or their interaction. Count upfront characterization and every
manual contract repair. A benefit that disappears when these are counted is not
the proposed advantage. A valid new result need not involve a novel algorithm;
a characterized interface with reproducibly lower integration burden could matter.

There is currently no evidence for an asymptotic claim such as constant-cost
qualification as a spacecraft grows. Even unchanged interfaces can shift global
modes or exhaust radiator capacity. A future scaling claim needs a declared size
range, topology, change distribution and full recurring cost function.

## Beyond 2026: scenarios, not predictions

| Scenario | Consequence for the chosen direction | Evidence to revisit the decision |
|---|---|---|
| Launch and whole-spacecraft production become much cheaper | Replacing the entire asset may dominate servicing, even though module delivery also improves | Delivered lifecycle cost and service availability for the same useful output |
| Persistent hosts and delivery become routine | Repeated, bounded upgrades become easier to monetize | Real revision histories, operator effort and procurement cadence |
| AI inference becomes cheaper and more capable | Planning/report preparation improve; electrical and thermal coupling remain | Measured end-to-end latency, energy, recovery and analysis labor |
| Interfaces converge on existing standards/vendors | Compatibility may matter more than a proprietary connector | Representative interoperability tests and supplier terms |
| Resource demands outgrow each accepted envelope | Periodic host expansion or replacement is necessary | Measured marginal value versus the full upgrade/replacement cost |

The architecture should tolerate these scenarios. No prediction of Starship cost,
market size, universal servicing demand or future model capability is required to
run the selected research comparison.

## Investment verdict

**Continue** the upgradeable-spacecraft mission. **Redesign** the next study around
a functional payload upgrade and coupled resources. **Park** new retention
observers, a universal connector and a complete spacecraft build. **Preserve** all
negative results and the frozen UI contract. **Stop or narrow** if conventional
engineering provides the same result at lower total burden.

Daniel has delegated reference selection; no new permission to choose the mission
is needed. Selecting a reference is complete. Acquired hardware, calibrated data,
independent physical review and customer acceptance remain separate facts that
cannot be supplied by that delegation. The next engineering artifact is a closed
error/resource budget for CPR-0, followed by the smallest discriminating pilot;
the research should not return to an indefinite “Daniel must pick a host” loop.
