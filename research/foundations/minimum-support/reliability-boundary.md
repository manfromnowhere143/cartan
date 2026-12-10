# Renewal can add capability while reducing survival margin

10 December 2026. Conditional analysis extending ADR-013's operational semantics.
No rate, probability, lifetime or cost is estimated for CARTAN hardware. NASA's
records motivate the distinctions below; they do not calibrate this model.

## Define the operation before its probability law

At a renewal decision, A supports required service and the work on B. B is withdrawn
for a duration d that includes installation, checkout and admission. A's active age
is a; dormant age and installation history must be separate when consequential.
After admission B may have a different capability, hazard and support envelope.
Its accepted state must permit the next required operation. A failed checkout may
leave A operating and B quarantined: that is not automatically mission loss.

Keep four events distinct: required service remains available; failed service is
recoverable; support can be physically renewed; useful capability can increase
without losing the next feasible change. They correspond to reliability,
recoverability, renewability and evolvability. Neither one implies all the others.

For one fixed, causally chosen withdrawal, suppose a conditional model supplies
the total service-loss intensity h(t|history) during the interval and an additional
conditional probability q_loss of intervention-caused service loss given survival
of that interval. If this continuous-hazard-plus-terminal-event model applies,

    S_withdraw = exp(−∫₀ᵈ h(t|history) dt) (1−q_loss).       (1)

This is a model declaration, not a fitted law. If the conditioning history itself
evolves randomly, marginal survival requires averaging the conditional result;
exponentiating an expected hazard is not generally equivalent. A sum of component intensities is
valid only with an appropriate competing-risk model; independence cannot be
inferred from a block diagram. A common-cause event can remove both support and
recovery. Failure to admit B can be benign, costly or fatal, and needs a separate
branch; q_loss must not be replaced by the probability of failed checkout.

If defensible uniform bounds h_lower≤h≤h_upper and q_lower≤q_loss≤q_upper exist,
(1) gives conditional lower/upper survival bounds by substituting upper/lower
values respectively. Without such evidence, [0,1] is an honest probability range.
Hard robustness instead requires a feasible response to every admitted failure;
a nonzero probability of an uncovered event is not a hard service guarantee.

The deterministic ADR-013 conditions L_A≥d_B and L_B≥d_A only cover the stipulated
age limit and duration. They do not establish these failure/checkout/observation
conditions. Nor does the conventional two-active-unit MTTF formula in
[the earlier brief](next-problem.md) describe a scheduled support-dependent withdrawal.

## A dominance boundary for identical healthy replacement

Consider only a finite interval d: two initially healthy units, either sufficient
for service, independent identical exponential lifetimes of rate λ≥0, no repairs,
no aging benefit, no other demands or common-cause effects. Leaving both available
gives

    S_keep(d) = 1 − (1−exp(−λd))².

Withdrawing one for the entire interval gives at most exp(−λd), even before adding
any intervention-induced service loss. The gap is exp(−λd)(1−exp(−λd))≥0. It is
strict for λd>0. At λd=0 there is no intrinsic gap; induced loss can still worsen it.
This compares the same mission interval and initial information. It is a restricted
negative result, not a universal rejection of preventive maintenance or upgrades.
Age-dependent hazards, improved new hardware, other repair policies and future
capabilities change the comparison and must be modeled explicitly.

## Capability acquisition and failure containment

Let W₀ be expected useful output of a competent comparator over a fixed horizon.
Let W_s and W_f be conditional useful outputs if a proposed change is admitted or
not admitted, respectively; include time spent changing, lost observations and
recovery in those branches. For conditional admission-failure probability q_admit,

    W_change = (1−q_admit) W_s + q_admit W_f.                 (2)

When W_s>W₀>W_f, output improves precisely when

    q_admit < (W_s−W₀)/(W_s−W_f).                           (3)

This is elementary conditioning. It requires no independence, but all conditional
outputs and the event definition must refer to the same horizon and policy. It
does not turn q_loss into q_admit. Costs, reliability and future feasibility remain
separate objectives; do not disguise their tradeoffs with an arbitrary weighted
score. If q_admit is unknown on [0,1] and W_f<W₀, a guaranteed expected-output
advantage cannot be claimed from W_s alone. If failure containment preserves
W_f≥W₀, that specific obstacle disappears; extra hardware/logistics cost remains.

This gives a physical design target: retain the useful old function until the new
function is demonstrably usable, and preserve a failed-commissioning branch. The
calibration ambiguity in [the overlap derivation](service-overlap.md) is one reason
an apparently working replacement may not be admissible. Abstention can preserve
service while missing a renewal deadline; those outcomes must be reported separately.

## Successive operations and finite logistics

For renewal k, suppose every surviving history has conditional mission-loss
probability at least p>0. Then P(survive N renewals)≤(1−p)^N, without assuming
independence. The bound tends to zero. A claim of indefinite reliable renewal
cannot simply repeat a mechanism with a uniformly positive irrecoverable risk.
This does not prove that CARTAN has such a p, or that every failed operation is
irrecoverable. Conversely, conditional loss upper bounds p_k give the conservative
union bound P(any loss by N)≤Σp_k, capped at one. Neither calculation creates data.

If each accepted change consumes one nonrecoverable spare, cumulative accepted
changes cannot exceed initial stock plus arrivals. For every prefix, planned use
must fit stock already arrived, not expected future deliveries. If a support's
remaining life is L and the next necessary arrival has delay at most D, a schedule
requiring that delivery and a subsequent operation of duration d needs L≥D+d in
the simplest serial subcase. Failed checkout, retries and dormant degradation can
tighten it. “Unlimited fresh replacements” in ADR-013 is an external-supply
assumption, not a property of the construction.

## Consequence

Do not fit an exponential repair model or convert ISS K-factors into per-swap
probabilities to rank the candidate. First establish whether its common support
and calibration losses can be contained without stopping useful service or losing
the next operation. Collect operation counts, exposure, censoring, fault cause,
repair outcome and configuration history before selecting statistical laws.
The full age-dependent, common-cause, finite-stock stochastic extension remains
open. These conditional boundaries suffice to reject “fresh component means
better reliability” and “successful swap means usable new capability.”
