# RCA-1 mathematical specification

6 December 2026; written before the executable calculation. Elementary conditional
analysis, not a novelty claim, flight model or physically validated theorem.
See [the packet](PACKET.md) for the missing applicability evidence.

## A. Identify the decision, not every parameter

Consider the declared rigid single-axis model

\[
J\dot\omega=ku-b\omega-c\operatorname{sgn}(\omega)-\tau_0+d(t),\qquad J,k>0.
\]

If `d = 0`, scaling all physical coefficients `(J,k,b,c,tau0)` by any positive
factor preserves the differential equation after division by `J`. Where the
solution convention is well-defined, initial conditions and the same command
history therefore give the same motion. The identifiable behavioral quantities
can be ratios `(k/J,b/J,c/J,tau0/J)`, even if the absolute coefficients are not.
This does not establish their practical identifiability under poor excitation/noise.

A decision that is constant on each such equivalence class needs no distinction
between its members. A decision taking different values on one class cannot be
settled from those observations alone: a rule receiving identical observations
must give the same answer for both members. This is an information limitation,
not an observer comparison or a claim about all possible added measurements.

For the frictionless subset `J*alpha = k*u`, define `a = k/J` and `|u| <= U`.
The ideal instantaneous acceleration-capability predicate is `a*U >= alpha_req`.
Absolute `J` is unnecessary. With an independent absolute torque ceiling `L`,
the additional condition `J*alpha_req <= L` can differ between equivalent pairs.
Likewise a known physical disturbance bound `D` gives available worst-case
acceleration `a*U - D/J`; this is not invariant under scaling `J` with fixed `D`.
Do not extrapolate the instantaneous predicate to tracking, settling or stability.

These examples qualify the earlier absolute-inertia gate. They do not remove the
need for measurement validity, applicable disturbance coverage or independent
adjudication of any claimed physical result.

## B. Known change can supply scale, if its assumptions hold

Use the frictionless subset, or independently justify equivalent compensated
response gains. Let the initial inertia be `J`, the known positive increment
`delta`, initial actuator gain `k0` and subsequent gain `k1 = r*k0`. Then

\[
a_0=k_0/J,\qquad a_1=r k_0/(J+\delta),\qquad
J=\frac{\delta a_1}{r a_0-a_1}.
\]

The denominator must be positive. If `r = 1` is valid, a known nonzero increment
can determine scale without a direct torque measurement. If the gain relation is
unrestricted, any positive `J` can be explained by choosing an appropriate positive
`r`; the second observation does not resolve scale. If `delta` is also unknown,
the scale ambiguity likewise persists. A nominally equal-mass replacement does
not provide a known inertia increment by itself.

For independent rectangular positive bounds on `a0,a1,delta,r`, write their
endpoints with subscripts L/U. Define

\[
D_{\max}=r_U a_{0U}-a_{1L},\qquad
D_{\min}=r_L a_{0L}-a_{1U}.
\]

If `Dmax <= 0`, the feasible positive-inertia set is empty: evidence/model is
inconsistent. Otherwise its attained lower endpoint is

\[
J_L=\frac{\delta_L a_{1L}}{D_{\max}}.
\]

If `Dmin > 0`, the attained upper endpoint is

\[
J_U=\frac{\delta_U a_{1U}}{D_{\min}}.
\]

If `Dmin <= 0 < Dmax`, the set is unbounded above. The result follows by
monotonicity: `J` increases with `delta,a1` and decreases with `r,a0` on the
positive-denominator domain. The positive-denominator feasible domain is connected
(equivalently compare positive products/ratios); approaching a zero denominator
from above makes `J` diverge. The formulas are exact for this rectangular model.
For correlated physical inputs they may be conservative, and are not admissible
if the individual bounds themselves lack evidence.

An independent forward membership check for a candidate `J > 0` is overlap of
the observed `a1` interval with

\[
\left[\frac{r_L a_{0L}J}{J+\delta_U},
      \frac{r_U a_{0U}J}{J+\delta_L}\right].
\]

This checks the original response relation without evaluating the inverse endpoint
formula. Rational arithmetic avoids rounding-dependent boundary decisions.

## C. Decision and error allocation

For an illustrative upper-inertia requirement `J <= Jcap`, a nonempty feasible
set supports it if `JU <= Jcap`; contradicts it if `JL > Jcap`; otherwise the
answer is unresolved. An empty feasible set is invalid, not supported. Unknown
gain relation leaves scale unresolved unless other evidence restricts it.

For a specified positive `Jcap`, an adequate lower gain-ratio bound must satisfy

\[
r_L\geq\frac{a_{1U}}{a_{0L}}
       \left(1+\frac{\delta_U}{J_{cap}}\right).
\]

For the additional symmetric hypothesis `r in [1-rho,1+rho]`, with `0 <= rho < 1`,
this becomes an upper bound on permissible `rho`. If the derived value is negative,
even zero symmetric drift does not meet that worst-case target; improve other
evidence or change the requirement. A positive value is a conditional engineering
target, not a measured capability or a general optimum.

Near `r*a0 = a1` the inverse is highly sensitive. A local linear uncertainty
approximation can conceal an unbounded feasible set; the exact interval check is
used instead. Unknown dependence must not be replaced with independent noise.

Repeated changes add a further obligation. If each gain ratio is merely bounded
by `[1-rho,1+rho]`, the cumulative ratio after `m` changes can range from
`(1-rho)^m` to `(1+rho)^m`. There is no square-root averaging guarantee for such
bounded systematic drift. Recalibration or a justified common reference may be
necessary. The physical design's ability to preserve that relationship is precisely
what needs measurement.

## D. Comparison and falsification

The conventional endpoint calculation already uses all the information in this
simple rectangular model. A candidate verifier given the same model and data
cannot truthfully eliminate a feasible endpoint merely by being more sophisticated.
Extra measurements, validated dependence or a narrower physically supported
uncertainty set can change the answer; credit those inputs and their cost.

The illustrative fixture will contain exact-recovery, finite-uncertainty,
gain-drift, singular/unbounded and inconsistent cases, plus equivalence-class
counterexamples. Values are constructed normalized units, not Astrobee parameters,
hardware targets or held-out experimental data. A clear algebraic advantage of a
known reference over no reference is not a CARTAN performance win.
