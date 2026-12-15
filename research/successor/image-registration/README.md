# The first usable image after renewal

15 December 2026 · [ADR-015](../../decisions/ADR-015.md) ·
[Service and model](SPEC.md) · [Source review](SOURCES.md) ·
[Computation](results.json) · [Engine](../../../backend/registration/)

**Keep the local brackets in the comparison. Test ordinary calibration first.**
An imager can move less and point less accurately. A second reversal is just
as important. If ordinary processing can locate a feature within the required
error on both designs, better mechanical pointing earns no additional credit
for that requirement. It may still prevent a missed scene or a blurred image.

The proposed service is a pair of images of the same feature on each assigned
16-day pass, delivered before the next pass. Use 705 km and at most 30 m of
differential error in one ground coordinate. Allow servicing between passes.
The original service must survive a rejected checkout and a renewal of the
support itself. This study addresses **one condition on one exposure**.
The figures are internal design assumptions. The actual Landsat requirement
is a statistical measure on processed products [with a different meaning](SOURCES.md).

## A test that changes the ranking

One camera looks along a beam. The other has a separate reference. At this
range a microradian of rotation moves the apparent feature by about 0.705 m.
The comparison uses both tip displacement and rotation. The 400 N handling
load and unknown loads left after correction at exposure are separate cases.

| Square member, 2 mm wall | Handling motion at 400 N | Force alone for 30 m | End moment alone for 30 m |
|---|---:|---:|---:|
| 100 mm long, 20 mm wide, local | 0.241 mm | 4.714 N | 0.236 N m |
| 500 mm long, 60 mm wide, shared | 0.909 mm | 6.238 N | 1.560 N m |
| 100 mm long, 22 mm wide, local | 0.176 mm | 6.451 N | 0.323 N m |
| 100 mm long, 40 mm wide, local | 0.026 mm | 43.931 N | 2.197 N m |

These are optimistic intercepts of one error budget. Spending both columns
in full would give 60 m. No solid square in the retained envelopes tolerates
a completely unobserved ±400 N force during exposure. This adverse case says
nothing about the actual loads after work between passes.

With no residual end moment, a local width of 21.7764 mm matches the shared
member in this model. Round up to 22 mm. Its advantage over the 60 mm member
is only 0.1585 m per newton. An extra **0.225 microradians per newton** of
uncorrected local rotation in the adverse direction would consume it. This
sensitivity follows by dividing the difference by 705,000 m. No joint has
been measured to this precision.

Two deliberately constructed checks show why both load components matter.
Here u and v are residual half-widths after the same information, all other
terms are zero and all corners of the box are possible.

| u | v | Worst error, 22 mm local | Worst error, 60 mm shared | Within 30 m |
|---:|---:|---:|---:|---|
| 6.3 N | 0 N m | 29.30 m | 30.30 m | Local only |
| 5.5 N | 0.055 N m | 30.69 m | 27.51 m | Shared only |

Three more metres of error defeat both in the second row. If one physical
load creates both force and moment with a known signed lever, the two terms
can cancel. Use the [joint load model](SPEC.md#in-plane-mechanical-model)
instead of constructing independent worst cases.

## What happens at equal mass?

Count one shared tube and short thermal shunt against four local pairs.
Retain the [thermal assumptions](../../foundations/physical-support/RESULT.md),
including 100 W, a 10 K difference and 0.02 K/W outside the conductor.
For the 25 µm graphite case, the four 22 mm pairs total 766.55 g against
774.84 g shared. For 10 µm, they total 718.95 g against 762.94 g.
Extra local fittings of just 8.29 g or 43.98 g **net across the four bays**
would consume these savings. Complete masses remain unknown.

The two fixed sections change order when the ratio of residual end moment
to residual force reaches **2.148 mm**. That length is a ratio of bounds.
It need not be a physical lever. Giving local supports the unused mass moves
the crossing. Giving **both** designs freedom to change thickness moves it
again.

![At equal mass and 2 mm walls the local-to-shared error crossover is 12.4 or 87.2 mm. With variable walls the ranges are 258.5–821.7 and 650.3–5169.9 mm.](crossover.svg)

| Graphite | Local width at equal mass with original shared tube, 2 mm walls | Variable-wall mass interval | Local wall at 40 mm width | Crossover range |
|---|---:|---:|---:|---:|
| 25 µm | 22.96 mm | 714.37–774.84 g | 0.711–1.077 mm | 258.5–821.7 mm |
| 10 µm | 27.09 mm | 702.47–762.94 g | 0.926–1.297 mm | 650.3–5,169.9 mm |

The lower two rows of the figure use 60 mm shared and 40 mm local envelopes.
The shared wall varies from 1.801 to 2 mm. Below the lower crossing local
gives smaller error throughout the corresponding mass interval. Above the
upper crossing shared does. Inside the band the order depends on mass. At a
given crossing the two errors tie. A pure end moment favors shared in these
equal-mass families. With no residual load they tie. A smaller error alone
does not imply a pass.

The [continuous section argument](SECTION-TRADE.md) was added after seeing
the fixed-wall result. At each area, moving the metal outward maximizes the
second moment of area. A positive derivative bound orders the ratio of the
two stiffnesses over the entire mass interval. The test suite checks 101
points per material independently. The proof supplies the intermediate cases.

One adverse result survives in the original 2 mm family. Reducing the shared
width to the 58.193 mm handling minimum leaves only 20.700 mm for each local
member at equal mass with 25 µm graphite. Matching shared force sensitivity
needs 21.156 mm. Shared then wins even at zero end moment. With 10 µm graphite
the local alternative still crosses at 51.9 mm.

## What ordinary processing can remove

The [reference calculation](REFERENCE.md) withholds the scored feature from
the fit. Two other features can bound its shift if the displacement field is
smooth enough and the features are correctly matched. A common bias survives
the fit. Two references on the same side can magnify error. One remaining
reference cannot bound an unknown slope.

For this one-dimensional model the worst remaining shift after correction
is the smaller of the complete prior bound and the optical bound. The engine
also intersects them for a particular exposure and flags contradictions.
If optical correction plus the remaining product error fits within 30 m on
both designs, stop using this criterion to justify a shared fixture. Charge
the references for their own availability, time and renewal. Later image
processing cannot support a decision made earlier to withdraw a carrier.

## The next decision

**Narrow the design comparison.** A 100 mm member at 40 mm width has a
length-to-width ratio of only 2.5. Local deformation, load introduction,
shear, joint rotation, stability and real gauge limits could dominate the
ideal beam. The larger section may also obstruct access. Neither design has
an established physical envelope.

1. Establish common field, blur, scene content and a residual bound from
   independently scored images across temperature, reference age and a
   support change. Keep data used to bound field curvature separate from
   the two features used for correction. Include reference loss and a
   failed recalibration. Report inconclusive cases.
2. If correction leaves a discriminating requirement, compare measured
   end force, moment and relative optical motion at equal information.
   Count complete connections, stiffness, thermal contact, access and
   restoration time. Test the 40 mm local packaging assumption directly.
3. Use the [renewal protocol](../../foundations/physical-support/PHYSICAL-PROTOCOL.md)
   and [service sequence](SPEC.md#service-and-information) to compare ordinary
   scheduled work, aided calibration, co-mounting, mobile support and service
   migration. Require recovery after rejected commissioning, renewal of the
   relied-upon helper and a subsequent useful change under the same deadlines.
   Keep missed scenes, late products, lost new capability and restoration
   failures separate.

None of these measurements or service trials has occurred. The fixed
[contract](SPEC.md), exploratory [section extension](SECTION-TRADE.md) and
later [calibration challenge](REFERENCE.md) preserve their order. These
calculations apply established methods. They do not establish a new method,
an optimal spacecraft, physical readiness or comparative advantage.

## Reproduce from the repository root

Use Python 3.11 or later with the standard library. The calculation checks
the original result and both numerical specifications by SHA-256. It uses
rational decision arithmetic and reports decimal values for reading. The
reference check has no measured dataset. Its constructed cases live in
[the tests](../../../backend/registration/test_reference.py).

```sh
study=research/successor/image-registration
python3 -B -m backend.registration.study | cmp - "$study/results.json"
python3 -B "$study/figure.py" | cmp - "$study/crossover.svg"
python3 -B -m unittest -v backend.registration.test_registration backend.registration.test_reference
```
