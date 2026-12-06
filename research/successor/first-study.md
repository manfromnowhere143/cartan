# Repeated-change assessment: proposed first study

6 December 2026. Research protocol sketch `RCA-0`, governed by
[ADR-006](../decisions/ADR-006.md). **Proposed, unexecuted, not preregistered.**
No fixture, component specification, operating instruction, physical acceptance
limit or customer requirement is established here. This is a successor question,
not a reinterpretation of SYN-RC-1. Source qualifications are in the
[audit](sources-2026-12-06.md).

**6 December analytical continuation:** [RCA-1](rca1/README.md) qualifies the
absolute-inertia gate below. Absolute parameters may be unnecessary when the
requirement depends only on identifiable input/output behavior; physical-load or
absolute-disturbance requirements can still need them. Its exact constructed
calculation does not execute this physical protocol or establish a four-arm benefit.

## 1. Decision before apparatus

Select one revision-specific civilian host/payload change and ask:

> After a permitted change, can the existing controller satisfy the declared
> single-axis tracking/settling and actuator limits over the declared disturbance
> and uncertainty envelope? What new evidence and engineering effort establish it?

This tests re-establishment of a bounded ground performance claim. It does not
demonstrate space qualification, a newly useful scientific payload, indefinite
growth, orbital maintenance or electrical/thermal compatibility. A later study
must connect an actual capability gain to this change assessment. If the real
owner's dominant problem is thermal, electrical or flexible-structure behavior,
do not force it into an inertia rig merely because that experiment is convenient.

Before implementation, record numerical requirements, allowed changes and faults,
controller revision, information/actions available to each method, time budget,
reference uncertainty, useful-effect threshold and conventional workflow.
They are currently **UNKNOWN**. Thresholds must come from the requirement owner
and engineering review, not be chosen after seeing CARTAN's results.

## 2. What the equal-mass example does and does not prove

For two ideal point masses of total mass `m`, both at radius `r`,

\[
J_p=mr^2,\qquad \alpha=\tau/J_p.
\]

The supplied numbers are correct for that model: `m = 1 kg`, `r = 0.15 m`
gives `J_p = 0.0225 kg m²`; `0.01 N m` gives `0.444… rad/s²`; relative to
`0.05 m`, payload inertia is nine times greater. These are illustrative values,
not apparatus dimensions, selected torque commands or measurements.

With nonzero host/support inertia `J_0`, the total-inertia ratio becomes

\[
\frac{J_0+0.0225}{J_0+0.0025}<9\quad\text{for }J_0>0.
\]

Hold measured total payload mass, mounting envelope and center of mass constant
within declared tolerances when varying the distribution. Account for interface
and instrumentation mass/inertia. A change in friction, alignment, compliance,
gravity loading or control software must not masquerade as an inertia effect.
Equal mass is a controlled perturbation, not evidence of a new physical principle.

## 3. Identifiability is a design gate

An illustrative rigid, single-axis model is

\[
J\dot\omega=k_tu-b\omega-c\,\operatorname{sgn}(\omega)-\tau_0+d(t).
\]

Here `u` is a recorded actuator input, `k_t` its uncertain torque conversion,
`b,c` simplified friction coefficients, `tau_0` an offset and `d` unmodeled torque.
Actual applied input, saturation and acquisition times must be distinguished from
commands. This simplified model excludes stiction detail, compliance, thermal
drift and cross-axis dynamics; admission requires a justified treatment of them.

Even in the easier case `d = 0`, if all five coefficients are unknown, multiplying
`(J,k_t,b,c,tau_0)` by any positive constant leaves the same input/output trajectory.
Thus **input commands and angular motion alone cannot identify absolute inertia**
in this model without independent scale information. A sophisticated estimator
does not remove that symmetry. Supply calibrated applied torque, a sufficiently
known reference inertia, or another justified independent constraint, carrying
its uncertainty through the calculation. This obstruction does not apply when
the relevant scale is already known.

With independently characterized torque, identification also needs informative
data: constant speed contains no acceleration information about `J`; in one
direction Coulomb friction and a constant offset can be confounded. Assess rank
and conditioning of the appropriate regressor over the selected experiment.
Integral formulations may reduce direct differentiation noise, but also integrate
offsets and correlated errors. Give the competent conventional method the same
option. Physical excitation values require a separately reviewed fixture and
limits; none are prescribed here.

Independent adjudication must use a metrologically justified reference, such as
a separate measurement principle or mass/geometry determination with an uncertainty
budget. Merely rerunning the decision estimator on the same channels is not truth.
Review shared calibration, geometry, clock and modeling errors between reference
and decision channels; “different sensor” alone does not establish independence.

## 4. Conditional evidence, not universal certification

Let `c` be a confirmed installed configuration, `E` admissible observations, and
`Theta(E,c)` a nonempty set of parameters consistent with the validated observation
and discrepancy bounds. Let `W` be the declared disturbance set and `g_j >= 0`
the requirement margins. A possible conservative assessment is

\[
\inf_{\theta\in\Theta(E,c),\,w\in W} g_j(c,\theta,w)\geq0
\quad\text{for every requirement }j.
\]

This becomes meaningful only if the physical system is covered by the abstraction
and the numerical bounds/checker are valid. An empty consistency set is an invalid
model/data condition, never vacuous success. A single compatible model failing a
margin prevents this universal certificate; it does not prove the real device
fails. Distinguish an established guarantee, an independently supported violation,
an unresolved decision and invalid/inconsistent evidence.

Keep intended configuration, installed configuration, evidence dependencies and
global requirements distinct. Mechanical, electrical, thermal and informational
graphs can help organize dependencies, but shared resources and system modes
require explicit global constraints. Local recomputation is a hypothesis to test,
not a permission to ignore those constraints. Record unchanged evidence reused,
new evidence acquired, invalidated assumptions and every global check repeated.

No GR(1), optimizer or specialized observer is selected. Start with an independently
reviewable ordinary dynamics calculation and uncertainty budget. A later formal
tool must earn its complexity on a specific missed obligation or measurable burden.

## 5. Four arms with a competent comparator

| Hardware / verification | Conventional method | Candidate method |
|---|---|---|
| Conventional architecture | A | B |
| Architecture designed to aid verification | C | D |

“Candidate hardware” must name one testable property before building: for example,
a constrained and characterized attachment condition. Do not bundle alignment,
extra sensors, improved bearings and a new controller into one unexplained factor.
If multiple changes are necessary, call it a hardware bundle and add ablations
before attributing the benefit to any constituent mechanism.

The conventional method includes ordinary inertia identification, suitable robust
control, legitimate change-impact/heritage reasoning and normal engineer judgment.
An unnecessary full requalification after every swap is not a fair default.
Preserve B0 procedure/interlock sufficiency, B1 competent engineer review and B2
additional sensing/passive constraints from CARTAN's baseline discipline; these
are not equivalent to labeling every non-CARTAN method “conventional.”

Within each hardware row, both verification methods receive identical ordinary
channels, calibration information, excitation opportunity and resource limits.
New hardware sensors are available to both methods in that row. Reference-only
channels stay hidden from both. Report sensor, integration, mass and calibration
costs; they are part of the treatment, not free information.

Initially freeze the controller and acquisition sequence, so both verification
methods can be assessed on paired recordings. This isolates assessment benefit.
If a candidate chooses adaptive measurements or changes control, a separate
prospective comparison must give both policies equal action/time authority;
replaying one policy's data cannot establish another policy's closed-loop value.

For a lower-is-better cost endpoint, estimate separately:

\[
B-A,\quad C-A,\quad D-C,\quad D-B,\qquad
I=D-C-B+A.
\]

`I < 0` denotes a beneficial interaction on that declared additive cost scale.
`D < A` alone does not show synergy. Specify the scale before analysis; an
interaction on log cost is a different claim. Compare error outcomes separately,
and interpret each contrast with uncertainty, not just the best observed average.

## 6. Repeated changes and validation design

An initial sequence might include `C0 → C1 → C2 → C1`, a reinstall, and an
unchanged/sham-change control. The catalog, change order and permitted carryover
must be justified and frozen after pilot work. The return to `C1` tests whether
identity and previous evidence actually remain sufficient after history changes.
This short sequence cannot establish asymptotic scaling or lifetime durability.

Include ordinary easy cases, near-boundary cases and cases outside the claimed
model's applicability. Candidate challenges include calibration drift, stale
revision identification, clock mismatch and previously excluded compliance.
These are review categories, not instructions to introduce hazardous faults.
Physical examples require a qualified test envelope; software-only injected
faults must remain labeled synthetic and cannot be counted as physical reliability.

Separate pilot/calibration, development and held-out validation records. Freeze
models, tolerances, exclusions, budgets and analysis before unblinding. Randomize
or counterbalance physical architecture/change order where feasible, block by
assembly/unit/day, and retain wear and reinstallation history. Include every
attempt, abort, missing channel and deviation with its reason. Time samples from
one installation are not independent trials; repeated changes within a unit may
also be correlated. Blinded adjudication and an independent reviewer reduce
method-favoring judgments. Sample size must follow pilot variance, the useful
effect and the required error bound; it is not yet set.

Independent reference uncertainty creates a gray zone around requirement limits.
Do not force that zone into pass/fail truth. Report reference-unresolved cases
and rule for adjudication before evaluating algorithm performance. A reference
or acquisition failure is not automatically an algorithm failure or a clean pass.

## 7. Endpoints, economics and stopping

Report false acceptance, false rejection, unresolved and invalid decisions
separately from task performance, engineering hours, measurement duration,
interventions, computation and hardware burden. Define denominators, the unit of
analysis and confidence/coverage interpretation. Do not offset a violated hard
limit with lower average cost or fewer false rejections.

Zero observed false acceptances does not establish zero risk. Under an explicitly
justified independent Bernoulli sampling model, zero in `n` relevant trials gives
one-sided 95% upper bound `1 - 0.05^(1/n)` (about 4.95% for 59; 1.00% for 299).
These illustrative counts are not a proposed spacecraft acceptance criterion;
dependence, unrepresentative trials and unknown failure modes defeat that inference.

Record initial characterization effort separately from incremental per-change
effort. Time researchers spend manually preparing contracts and resolving edge
cases counts. Report lifecycle tradeoffs as a vector/Pareto comparison until a
real owner supplies costs and priorities. A faster solver is not sufficient if
it requires more calibration, added mass or costly recurring engineering.

Advance only if the held-out comparison meets predeclared error/coverage criteria
and shows a practically useful net benefit for the permitted change family.
If A matches D within the useful-effect threshold, retain A. If C accounts for the
benefit, favor the hardware improvement and avoid claiming an algorithm win. If
B wins with existing interfaces, a software/service offering may be the right
result. An unsupported claim of synergy is unnecessary for a useful business.
If uncertainty remains too broad, determine whether a specific measurement can
resolve it; otherwise narrow the scope or stop. Preserve null and negative results.

## 8. Review packet before implementation

G0/G1 must produce a revision/requirement manifest, physical model and applicability
limits, identifiability analysis, channel/error budget, comparator specification,
configuration/change catalog, reference adjudication plan, full cost accounting
and a bounded compute plan. A qualified independent review must assess the proposed
physical study before G2. No procurement, bench operation, external collaboration
or publication has occurred in this review.

The immediate deliverable is that packet. Building a rig, importing a solver or
writing a new estimator before it would leave the decisive assumptions unresolved.
