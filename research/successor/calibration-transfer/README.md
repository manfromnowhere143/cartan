# How much calibration can survive a spacecraft change?

15 December 2026 · [Decision](../../decisions/ADR-016.md) · [Protocol](PROTOCOL.md) ·
[Sources](SOURCES.md) · [First result](results.json) ·
[Follow-up](CHALLENGE.md) · [Engine](../../../backend/calibration/)

**Where the references lie can matter more than adding another term to
the fit.** In this comparison a quadratic correction using nine points
misses a corner by 0.02757 pixel. Move the outer points closer to the edges
and the worst discrepancy falls to 0.01699 pixel. Even an affine correction
given the entire field cannot get below 0.023425 pixel.

This is a comparison of **published Hubble calibration models with simulated
reference readings**. The result concerns neither a measured error on Hubble
images nor the accuracy of CARTAN hardware. It shows what a test of the
first image after renewal needs to control.

![Two maps of the chip 2 horizontal residual. Moving the outer rows and columns from one eighth to one sixteenth of a side from the edge reduces the peak discrepancy by 38.4 percent.](spacing.svg)

## The comparison

STScI published separate [Hubble ACS/WFC reference tables](SOURCES.md)
for periods before and after Servicing Mission 4. We took the static
fifth-degree distortion terms for one filter, F606W, on both detector
chips. At the same detector coordinate, how well can a correction to the
earlier table reproduce the later one?

We score the largest absolute coordinate difference anywhere on either chip,
in nominal rectified pixels. The full rectangle includes the space between
pixel centres. The two coordinates and two chips have separate fits. An
affine correction can translate, rotate, stretch and shear. A quadratic adds
curvature. The simulated reports supply the exact change at the selected
reference positions unless an error bound is specified.

| Correction | Ordinary least squares, nine points per chip | Best possible with full field knowledge |
|---|---:|---:|
| Keep the earlier model | 0.328913 px without using points | Same unchanged model |
| Constant shift | 0.323144 px | 0.319351–0.319352 px |
| Affine | 0.036797 px | 0.023425–0.023426 px |
| Quadratic | 0.027574 px | 0.009333–0.009334 px |

The last column brackets the optimum for each family. A team with only the
nine readings cannot assume it attains that result. Installing the entire
new calibration reproduces it exactly by construction. Obtaining, validating
and delivering that replacement is a different task.

A separate pair of post-servicing files accounts for a later subarray
change. All 80 selected full-frame coefficients agree exactly in that
control. A file change alone would have been a poor reason to invalidate
this part of the calibration.

## A design choice the calculation can settle

After seeing the first result, we [specified a follow-up](CHALLENGE.md).
Keep three rows and three columns. Halve the distance from each outer row
and column to the edge. This reduces how far the fit must extrapolate.

| Layout | Affine maximum | Quadratic maximum | Amplification of individual errors, affine / quadratic |
|---|---:|---:|---:|
| Original | 0.03680 px | 0.02757 px | 2.11 / 3.44 |
| Original, one corner lost | 0.03686 px | 0.02932 px | 2.78 / 8.78 |
| Original, top row lost | 0.05047 px | Unidentified | 3.67 / — |
| Wider | 0.02851 px | 0.01699 px | 1.86 / 2.38 |
| Wider, one corner lost | 0.02940 px | 0.01699 px | 2.45 / 6.51 |
| Wider, top row lost | 0.04130 px | Unidentified | 3.29 / — |

The wider placement lowers the noiseless quadratic maximum by **38.4%**.
It also reduces the amplification of bounded reference errors. It is not
known whether suitable features are available this near the edge. A corner
loss barely changes the wider fit's noiseless maximum while nearly tripling
its sensitivity to individual errors. A quiet calibration run can conceal a
fragile layout.

**Six surviving references can still be insufficient.** Out of 84 ways
to keep six of these nine points, 76 identify a quadratic and eight do not.
For instance, with only two distinct rows a nonzero quadratic that vanishes
on both rows can change the predicted corners without changing any reading.
These are counts, with no assumed probability of a loss. An affine fit still
works on those two rows. One surviving line cannot identify a general
two-dimensional affine correction.

## What precision would change the choice?

Let ε be the largest permitted error of each reference component and c a
common bias bound, both in nominal pixels. For the original full grid the
maximum error and maximum sensitivity occur at the same location for each
fit. That makes the following worst-case values exact up to displayed rounding
for the full error box. Each fit has its own adverse corner on chip 2.

| Original grid | Worst absolute difference |
|---|---:|
| Affine | 0.036796558 + (19/9) ε + c |
| Quadratic | 0.027574370 + (31/9) ε + c |

They tie at **ε ≈ 0.00691664 pixel**. The quadratic has the smaller worst
error below that point. The affine fit has the smaller one above it.
This is a choice between the two fixed procedures. It gives no accuracy
requirement for a real camera and no estimate of its reference noise.

For the wider quadratic, a *sufficient* condition to outperform every affine
correction in this table comparison is

```math
c + (1051/441)\varepsilon < 0.023425418 - 0.016987558 = 0.006437860.
```

At zero common bias, ε ≤ 0.002701 pixel suffices. Above this conservative
boundary the comparison alone is inconclusive. The [exact output](challenge.json)
keeps the amplification and the original tie as rational numbers.

## Why a finite search was insufficient

A grid can miss a peak. The [search](../../../backend/calibration/discover.py)
proposes a correction and a small set of signed points. A separate
[verifier](../../../backend/calibration/verify.py) checks that their weighted
sum cancels **every** polynomial of the chosen degree. The discrepancy left
in that sum gives a lower bound for any correction in the family. A
[Bernstein enclosure](../../../backend/calibration/enclosure.py) bounds the
exhibited fit across the entire detector. The interval between these two
values is the remaining optimization uncertainty.

The first search missed the requested 0.00001 pixel gap on chip 2, Y,
quadratic. Its interval was 0.004426518–0.004444036 pixel. The verifier
located a missed peak near (0.091, 0.319) in normalized coordinates. A
separate search fed the witness back into the optimization and closed the
gap at **0.004427653–0.004427748**. This did not change the worst axis
across both chips. Both the [original witnesses](witnesses.json) and the
[new witness](exchange.json) remain available.

## What this changes for CARTAN

A renewal procedure should record which reference points remain observable
and whether their geometry supports the intended correction. Preserve a
simpler fallback when it still meets the service requirement. A missing
reference may require a new acquisition or a delayed return to service.
A later fit cannot justify withdrawing support earlier.

The strongest remaining test is a blinded replay on individual exposures.
Freeze the catalogue, match rule, first available calibration and acquisition
deadline. Hold out entire exposures and spatial regions, including edge
features. Keep partial coverage, wrong matches, reacquisition delays, smear
and unusable scenes in the denominator. Compare ordinary processing, a fresh
calibration and an independent reference with the same inputs and deadline.
Score both corrected images and missed opportunities.

The present calculation omits time-dependent terms, detector irregularities,
the filter residual maps, absolute sky projection and actual star positions.
The two fitted models are related. Their difference cannot establish a
mechanical cause or a new flight method. The [Earth-image requirement](../image-registration/SPEC.md)
uses different geometry and units. No conversion to that 30 m assumption is
warranted.

## Reproduce

Use the [replay instructions](REPLAY.md) for the standard-library verifier,
the optional FITS audit and the two numerical searches. The complete
[protocol](PROTOCOL.md) gives the equations, bounds, stopping rules and
failure criteria.
