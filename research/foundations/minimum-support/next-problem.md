# Immediate investigation: induced failure, capability gain and future renewal

**Continuation:** [ADR-014](../../decisions/ADR-014.md) and the
[updated packet](README.md) supersede this note as the current work selection.
The original requirements and unresolved research below remain historical context;
the full stochastic extension is not claimed complete.

10 December 2026, latest operator instruction. This **supersedes the broad
reliability/mission survey as the immediate task**. Retain ADR-009 and ADR-013.
External scores are subjective criticism, not scientific measurements. No company
pivot or cassette selection follows from them.

Start from ADR-013's actual alternating-renewal semantics, not a superficially
similar two-unit reliability diagram. Find the smallest model that can distinguish
a useful capability-acquiring transformation from identical-component replacement,
while representing service, a subsequent renewal obligation and finite support.
Keep reliability, recoverability, renewability and evolvability distinct.

## Verification baseline, not the CARTAN model

For two simultaneously active units, each failing independently at constant rate
λ > 0, one exponential repair at rate μ ≥ 0 when exactly one unit is down, and
absorbing mission loss when both are down, let T₂ and T₁ be mean times to that
loss from two and one working units. First-step conditioning gives

    T₂ = 1/(2λ) + T₁
    T₁ = 1/(λ+μ) + μ T₂/(λ+μ)
    T₂ = (3λ+μ)/(2λ²).

These equations algebraically reproduce the external review's formula under its
stated assumptions. They are not the stochastic version of ADR-013: scheduled
withdrawal, support-dependent repair, nonzero commissioning duration, changing
capability, inventories and an attainable next operation are absent. The λ=0
case has no such failure in this model and is not evaluated by division by zero.
An infinite-stock constant-rate repair model cannot silently represent finite
spares or delayed resupply. An independent derivation/check of the applicable
models remains part of the next investigation; no numerical test was run here.

## Concentrated work

1. Specify transition and observation semantics before equations: which provider
   is active/supporting/withdrawn, what ages during inactivity, what changes after
   repair, what reserve/spare is consumed and how new capability becomes useful.
   Policies must be causal. Do not require every complication simultaneously in
   the first solvable subcase; add one only if it changes the decision boundary.
2. Examine constant and age-dependent hazards, dormant degradation, induced and
   common-cause failures, finite inventory, supply delays and epistemic uncertainty
   through established reliability/renewal methods. Probability laws are conditional
   mathematical assumptions until supported by applicable evidence. Where evidence
   is absent, derive robust/conditional bounds instead of fabricated estimates.
3. Read the full methods of [ISS induced K-factor analysis, 2009](https://ntrs.nasa.gov/citations/20090033144),
   [MaRS, 2017](https://ntrs.nasa.gov/citations/20170011660) and
   [ISS operational supportability, 2018](https://ntrs.nasa.gov/citations/20200002558).
   The last record was acquired in 2020 but published 8 July 2018. Only record
   metadata/abstracts were checked in this handoff block. Establish accessible
   data, failure/exposure definitions and transfer limits. An aggregate induced
   K-factor is not automatically a per-renewal failure probability.
4. Derive reliability, useful-output and future-feasibility improvement/degradation
   conditions against competent conventional alternatives. Retain maintenance-only
   and actual capability-gain cases separately. Include the cost and risk of the
   transformation itself and its externally supplied support. A memoryless
   identical replacement does not rejuvenate the same exponential lifetime;
   this says nothing by itself about a valuable capability upgrade.
5. Seek analytical dominance, impossibility and counterexample results first.
   Implement a bounded check only to verify a consequential result. No arbitrary
   numerical example, comprehensive new survey, general simulator or platform.
   Stop at the next substantive scientific decision and record its architectural
   consequence, including whether to retain or reject the physical candidate.

## Pre-analysis rejection rules

These rules precede any new stochastic numerical study. Before applying one,
freeze its comparator, service/capability obligations, admissible parameter and
logistics set, uncertainty semantics and cost boundary. This is not yet a fully
preregistered numerical protocol; those domains remain to specify. Record any
amendment before using results from the amended domain.

| Level | Rejection criterion | Consequence |
|---|---|---|
| Mechanism | No admitted policy meets service and next-renewal obligations, or a conventional policy is no worse on reliability, useful output, future feasibility and complete cost and strictly better on at least one across the declared comparison domain. | Reject alternating renewal in that domain; retain the counterexample and domain limits. |
| Physical organization | Its unavoidable shared dependency, interface degradation or induced failure defeats the declared obligations or makes it dominated after all support overhead is included. | Reject that organization; investigate another only if the governing result justifies it. |
| Application | Optimized conventional replacement dominates credible renewal alternatives under that mission's declared physical/logistical/economic conditions. | Reject the application; do not generalize its environment to all spacecraft. |
| Founding thesis | All credible renewal organizations are dominated across the intended, explicitly declared mission classes after adversarial alternative search and accounting. | Reconsider the thesis. One restricted mechanism failure cannot establish this claim. |

Do not claim dominance from one favorable nominal sample or collapse output,
reliability and future capability into an arbitrary weighted score. Where tradeoffs
remain, report their boundary. The desired outcome is a result that changes what
CARTAN should build, even when it favors established engineering.
