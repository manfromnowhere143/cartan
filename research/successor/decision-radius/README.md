# Can the star catalogue change the decision to accept an image?

16 December 2026 · [Decision](../../decisions/ADR-021.md) · [Protocol](PROTOCOL.md) ·
[Proof and checks](METHOD.md) · [Literature](SOURCES.md) · [Reproduce](../../../backend/decision_radius/README.md)

**Yes, in both directions.** Changing the catalogue within a model of
Gaia measurement errors admitted NGC 6426 and rejected IC 4499 in
separate replays. The original images, detector model, reference roles
and acceptance rule stayed fixed. In each case changing just one star’s
proper motion was also sufficient.

The [previous finding](../servicing/README.md) concerned which of two
calibrations fit better. Here the question is whether **both detectors
on the same exposure** meet the trial limit of 25 milliarcseconds (mas)
by 900 seconds. We use the published ordinary affine fit to the full
unaligned camera mapping. The first eligible exposure ended at 46.04 s
in NGC 6426 and 61.02 s in IC 4499. Readout, validation and restoration
were never observed. These decisions concern evidence available in the
archive. They cannot authorize a handover.

![A change in one star’s motion takes NGC 6426 from 32.564 to 24.874 mas and IC 4499 from 19.501 to 25.113 mas. Separate changes across the catalogue require less total distance.](decisions.svg)

## How far away is a different answer?

One unit measures joint distance in the five-parameter catalogue
ellipsoid, including spatially correlated parallax and proper motion.
Move each star once at epoch 2016.0 and carry it through every exposure.
A unit has no assigned probability. The study does not observe what
Gaia’s actual errors were.

| Field | Original maximum | Fixed-match distance interval | Smallest full replay that flipped | Replayed maximum |
|---|---:|---:|---:|---:|
| NGC 6426 | 32.564453 mas | [1.27442708, 1.27442726] | 1.274445 | 24.999894 mas |
| IC 4499 | 19.500987 mas | [1.81662720, 1.81662724] | 1.816670 | 25.000130 mas |

**What is proved.** With the recorded matches, all eligibility gates
fixed and the specified finite linear model, all six field decisions
survive a unit ball. The first distance in the table bounds the first
change anywhere in that six-field vector. The four fields without
eligible images cannot qualify by moving fitted coordinates alone.
Among 15 covered detectors, 13 decisions survive radius one and eight
survive radius three. Two of three covered images survive radius one.
The most sensitive covered image, IC 4499 `jb1603d1q`, has a fixed-match
radius near 0.444183. It ended at **3,108.06 s**, too late to change
the primary decision. [Every detector and image](fixed.json)

**What was witnessed.** The [full replays](trials/summary.json) repeat
matching, fitting, controls and timing on both timely images in each
affected field. They bracket neither global minimum from below. For
the complete nonlinear calculation, the defensible interval for the
first field change is **[0, 1.274445]**. In the same two directions
the nearer probes 1.274400 and 1.816580 retained the original decisions.
Elsewhere a smaller perturbation could change the matched sample.
No numerical upper witness was established for the other four fields.

The broader-margin examples in the figure can be checked with two
entries of the [executable plan](plan.json). In NGC 6426, change one
star’s east and north proper motions by −0.5 and −1.2 mas/yr. In IC 4499,
change another star’s north motion by +1.02 mas/yr. Leaving all other
parameters fixed costs at most 2.490 and 2.010 units respectively.
Both changes still work without the spatial kernel. These are possible
catalogue corrections. Neither example determines which verdict is true.

## The smallest additional check that can settle a measured case

At joint radius three, zero additional constraints leave each of the
two field verdicts ambiguous. **One scalar can suffice per field.**
Independently locate the specified star in the tangent plane at the
exposure midpoint. Include epoch transfer and reference-frame error in
the uncertainty. The entire independent north interval must lie within
the stated distance of the catalogue prediction.

| Field and chip 1 check | Zero-based pixel (x, y) | Sufficient north agreement | Verdict then fixed |
|---|---:|---:|---|
| NGC 6426 · `4376297728730163072` | (1505.45, 28.36) | <5.83 mas | Fail |
| IC 4499 · `5771812558310891904` | (1842.61, 1083.62) | <4.53 mas | Pass |

For example, an independent determination 2 mas from the NGC 6426
prediction with a defensible ±3 mas bound settles that rejection in
the fixed model. A measurement well away from the prediction may
leave the decision open. The [sharp limits and counterexamples](evidence.json)
account for moving the fitted reference stars too. A marginal error
bar, a repeated fit to the same Gaia data or a check used to select
the correspondence cannot supply this independent evidence.

![On the first detector, the pivotal NGC 6426 check is near the lower edge and the IC 4499 check is in the interior.](locations.svg)

## When a new edge check could matter

The [sample reconciliation](PROTOCOL.md) leaves **four additional timely
images in three fields** with a passing control and surviving measured
scores that could change a field verdict. All four still meet the
measured score limit throughout the fixed radius-three ball. This says
nothing about the missing stars. Each proposed check must be distinct,
withheld and independently verified. Keep the same image and the original
control. Never combine chips from two times.

| Field and exposure | Seconds remaining | Extra checks on chips 1 / 2 | Example sites by chip | Remaining allowance per site (mas) |
|---|---:|---:|---|---|
| Pyxis · `jb1601g8q` | 848.97 | 0 / 1 | — / right | — / 22.55 |
| NGC 7006 · `jb1605iuq` | 853.96 | 1 / 1 | bottom / top | 23.12 / 22.94 |
| Ruprecht 106 · `jb1602ttq` | 843.94 | 2 / 1 | bottom, left / top | 23.47, 23.22 / 23.30 |
| Ruprecht 106 · `jb1602tuq` | 154.16 | 2 / 1 | bottom, left / top | 23.13, 23.08 / 23.05 |

[Four prospective sites](sites.json) sit 32 pixels inside the midpoints
of the four sides of each detector. For example, Pyxis chip 2 at
(4063, 1023.5) spends 2.441 mas or less on the reference fit. The
**observed discrepancy plus all remaining bounded errors** must fit in
the allowance in each coordinate. No star or residual is assumed there.
The counts are geometric minima, conditional on preserving the remaining
gates. They are not estimates of how many new exposures would succeed.

The other timely opportunities are IC 4499 `jb1603crq`, already preceded
by a pass, and NGC 7006 `jb1605ivq`, whose control fails at equality.
Palomar 15 requires more than outer coverage. No ordinary second
exposure supplied a qualifying alternative within the deadline. In
IC 4499 the same pivotal star also moved the later score above 25 mas.
An available independent position is the smallest information request
for a measured ambiguity. Pyxis requires the fewest new checks to gain
coverage. Time, availability and monetary costs cannot be ordered from
this archive.

## Why keep the outer strip?

Hide the outer checks on all 15 covered detectors. Twelve retain enough
interior checks and all quadrants. Eleven then appear to pass. **One
of those passes is wrong** against the actual withheld maximum. In NGC
6426 the maximum rises from 12.39 to 32.56 mas when the edge is restored.
This exploratory test omits no real failure from the primary result.

There are 36 outer appearances of 33 identities across only five fields
with covered chips. The six deliberately selected fields share calibration
and repeated stars. A field-level effective sample size is unknown.
Even granting six independent exchangeable calibration groups, the usual
split conformal 95% rank would be seven, beyond the six finite scores.
Location selection, masks and crowding also undermine local exchangeability.
[Spatial and hierarchical prediction methods](SOURCES.md) cannot convert
a marginal new-point statement into control of the worst selected error
or of false acceptance given a pass. A physical extrapolation would need
independent limits on spatial variation, common bias and measurement
error over the unobserved region.

**Next decision.** First seek independent, epoch-matched astrometry
for the two named stars. Establish the frame tie without recycling the
same Gaia solution. Compare its real cost and latency with ordinary
reacquisition before commissioning any new acquisition system. Keep the
incumbent available. A controlled change with demonstrated delivery and
recovery remains the engineering test.
