# What must be true of the first image after a support change?

15 December 2026 · Pre-computation contract for [ADR-015](../../decisions/ADR-015.md).
This is a necessary design screen for one proposed optical arrangement.

## Service and information

Use one civilian Earth-observation site with a stable, identifiable check feature.
At each assigned repeat opportunity the original channel must acquire the
scheduled scene. Once the additional channel is commissioned, require both to
cover that feature in the same acquisition and deliver the co-registered pair
before the following opportunity. The internal test uses a 16-day repeat, 705 km
nominal height and **at most 30 m absolute differential error in one ground
coordinate** at the feature. No assigned acquisition may be skipped. An invalid
or missing product remains in the record. Count a missed original scene, failed
new capability, late product and failed restoration separately.

These are internal choices. [Landsat](SOURCES.md) supplies the scale. Its actual
inter-instrument requirement is a population statistic on processed products.
CARTAN tests a deterministic conditional bound at one feature. Neither implies
the other. This screen omits absolute geolocation, the other coordinate,
swath distortion, radiometry, cloud availability and delivered information gain.
A scene outside the field of view cannot be recovered by better registration.

Allow handling outages between acquisitions. Do not impose uninterrupted exposure
under a connector force. A camera can be re-registered after exposure using
information available by the product deadline. A decision to withdraw support can
use only observations available **before withdrawal**. Later ground truth belongs
to adjudication. Keep these two times separate.

1. Verify the original service and a feasible return before changing processing.
   Credit faster processing only for additional correct products delivered in time.
2. Transfer support and renew the primary carrier. Reject one checkout, recover
   on the old or alternate path and count the consumed time and stock. A restored
   component ID does not restore its calibration.
3. Renew a relied-upon helper or reference element. If its only witness was
   removed with it, require independent reacquisition. Include setup, access,
   availability and uncertainty of any external reference.
4. Add the second channel. Check both the first paired product and the next
   assigned product after a further support transfer. The analysis below tests
   one necessary condition at each exposure. It does not simulate this sequence.

Physical state includes the actual end wrench, deformation and thermal state.
Reports include synchronized, calibrated force, moment or optical information,
plus the declared period of validity. A transfer command establishes none of
them. The inference is the set of residuals allowed **after** the same chosen
correction and observations. Common sensor loss removes all dependent reports.
With no justified enclosure the status is unknown. No independent distribution,
zero bias or zero moment is assumed for hardware.

## In-plane mechanical model

One imager is on the moving tip, the other defines a separate reference. Use
a straight prismatic cantilever, linear elasticity, small planar bending and a
boresight along the span continuing away from the root. The reference plane is
H metres beyond the tip, normal to the undeformed ray. Translation and rotation
then add in the measured coordinate. Other layouts need a new projection.
Write L for free span, b for outer square width, t for wall, E for Young's
modulus and I for the second moment of area. For transverse end force F and
an additional signed end couple M, integration of curvature gives

```math
I=\frac{b^4-(b-2t)^4}{12},\qquad
\begin{bmatrix}d\\\theta\end{bmatrix}
=\frac{1}{EI}\begin{bmatrix}L^3/3 & L^2/2\\L^2/2 & L\end{bmatrix}
\begin{bmatrix}F\\M\end{bmatrix}.
```

The first-order ray intercept is d + Hθ. Define positive numerators
A(L) = L³/3 + HL²/2 and B(L) = L²/2 + HL. A/(EI) is in m/N and B/(EI) in
m/(N m). M is an **end couple**, not the root reaction FL already included
in bending. For this arrangement the small-angle approximation applies to the
linearized mapping. Actual angular excursion, camera alignment, timing, joint
motion, distortion and heat-induced changes require a bound on model discrepancy.

For a centered rectangular residual set with force half-width u, end-moment
half-width v and additive ground error half-width w, the exact minimax error
of this linear subproblem is

```math
R=\frac{A(L)u+B(L)v}{EI}+w.
```

The triangle inequality is tight. Opposite corners attain ±R and give the same
reports by hypothesis. Any common correction has worst error at least R. The
midpoint attains it. Above 30 m this refutes a uniform guarantee **for that
set**, not an individual exposure. A loose outer bound alone cannot establish
the existence of the adverse states. If the loads are correlated, use the
support of their actual joint set. With a known signed lever a and M = aF,
replace A u + B v by |A + aB|u. Two imagers with identical simultaneous common
motion cancel that term in the difference. Two independent disturbances do not.

## Comparison fixed in advance

Reuse the [physical study](../../foundations/physical-support/RESULT.md) at
`4fc3d17`, including 6061-T6 at 293 K, four bays, 2 mm walls, a 500 × 60 mm
shared span and width and 100 × 20 mm local members. Retain the 40 mm comparator.
The 400 N end-force case with no added couple and 1 mm handling limit stays a
**separate** check. Treat a ±400 N unobserved exposure residual only as an
adverse conditional stress case. No such load history has been observed.

Compare one shared and four local 100 mm heat shunts, 100 W per active path
between 295 and 285 K. Use both retained graphite references at 0.02 K/W
aggregate nonbulk resistance. Use the inherited continuous sheet volume,
150 mm width and 10 mm stack envelope. Count the fixture and all shunts.
For density ρ the tube mass is 4ρtL(b−t). Each ideal strap mass is
ρ_g Q l² / [k(ΔT − Q R_c)]. Reject a nonpositive thermal headroom or excess
stack. Report the net other mass H_S−H_D needed for parity separately. Its
value is unknown. Real spreading, clamps, shear, thermal gradients, end fittings,
stowage and service equipment can overturn a bulk result.

* Compute each member's force-only and couple-only residual allowances with
  the full 30 m available. These optimistic intercepts cannot be spent together.
  Test even a solid section inside each retained width under the adverse force.
* For zero end-moment uncertainty find the smallest local width in [20,40] mm
  matching the shared member's projected sensitivity. Round **up** to the next
  whole millimetre as a design witness, without implying stock availability.
  Check handling and mass at that width. Report a bracket if equality is irrational.
* Let e = v/u for u positive. The exact crossover between two fixed members
  solves (A_D + e B_D) I_S = (A_S + e B_S) I_D. Evaluate the rounded witness and
  the widest local section allowed at shared bulk mass for each graphite case.
  Test both sides, zero force and equality. A positive e is a ratio of bounds,
  equivalent to an adverse aligned lever, not an inferred physical offset.
* Challenge the fixed 60 mm reference by allowing the shared width to shrink
  to its handling minimum at the same wall. Refit the local alternative at
  that reference too. This tests endpoint sensitivity. Do not infer global
  optimality or qualification from these ideal tubes.

Keep B0 ordinary scheduled servicing and image correction, B1 operator-assisted
recalibration with real delays, B2 a passive resizing, common support or direct
metrology, and C transferable support. All get the same usable observations.
The comparison is analytic, without invented operator times or sensor accuracy.
An external servicer or full-service replacement must meet the same acquisition,
common-field, deadline and recovery requirements and include transfer and support
renewal costs. The existing thermal rejection, power, collision, operation
accuracy and finite-logistics gates still apply independently.
