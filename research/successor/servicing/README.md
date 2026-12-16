# When could a repaired camera supply a checkable image?

16 December 2026 · [Decision](../../decisions/ADR-019.md) ·
[Protocol](PROTOCOL.md) · [Observations and sources](SOURCES.md) ·
[Replay](../../../backend/servicing/README.md) · [All chip scores](images.json)

**Three of 35 images had enough evidence to test both detectors at once.**
One of the six fields met a trial limit of 25 milliarcseconds within
900 seconds using ordinary affine registration. Four fields never
provided enough coverage to ask whether they met that limit. An operator
needs to know the difference between an inaccurate image and an image
whose accuracy could not be checked.

On 16 May 2009 astronauts replaced the electronics and low-voltage power
supply of Hubble's Advanced Camera for Surveys. The wide field channel
returned to use. The high resolution channel remained unavailable.
We examined every individual F606W exposure from [a subsequent survey](https://arxiv.org/pdf/1106.4307#page=4)
of six clusters, from August 2009 to July 2010. The archive documents a
real instrument after repair. It does not measure support rotation, give
a causal effect of the repair or record the original commissioning time.

![Seven observation sequences show which images had check stars across both chips. Three images passed. Two of the 30 reserved for the search test passed under each method.](ledger.svg)

## What would have been available by the deadline?

A check star never enters the fit. Each detector needed at least 12
interior reference stars, eight check stars, checks in all four quadrants
and two in the outer strip. The image also had to reject a deliberately
misplaced search often enough under the [frozen rule](PROTOCOL.md).
No combining chips from different times. For an image, take the largest
east or north error on any check star on either chip.

The clock starts when the first selected exposure of each field opens.
The columns below compare different fits to the same measured stars.
The first two use the full unaligned distortion mapping with a fresh
ordinary or robust affine fit. The final two use static polynomial shapes
with an ordinary affine fit. All errors are in **milliarcseconds (mas)**.

| Field and exposure | End (s) | Checks | Ordinary | Robust | Pre-repair shape | Post-repair shape |
|---|---:|---:|---:|---:|---:|---:|
| NGC 6426 · jb1604kxq | 46.04 | 45 | 32.56 | 31.34 | 39.58 | 39.35 |
| IC 4499 · jb1603cqq | 61.02 | 62 | 19.50 | 19.50 | 18.09 | 17.86 |
| IC 4499 · jb1603d1q | 3,108.06 | 46 | 24.06 | 24.31 | 22.15 | 21.76 |

For IC 4499 the first image left **838.98 seconds** of a hypothetical
900-second budget for everything after exposure. Waiting for the second
covered image would have missed that window. Its measured maximum was
also higher. At 10 mas neither field passed the ordinary fit. At 50 mas
both did. No elapsed time can establish a pass for the other four fields
in this sample. [All thresholds and times](results.json) include the
separate 3,600-second comparison.

These are acquisition times. Readout, computation, independent review
and restoration may consume the remaining time. The limits are internal
study choices. They establish no actual end-to-end delivery time, Hubble
requirement or CARTAN ground tolerance.

## Where the evidence ran out

| Field | Planned chips | No association | Too few stars | Partial coverage | Covered chips | Covered images |
|---|---:|---:|---:|---:|---:|---:|
| NGC 6426 | 10 | 0 | 7 | 1 | 2 | 1 |
| NGC 7006 | 10 | 0 | 0 | 7 | 3 | 0 |
| Pyxis | 10 | 1 | 4 | 3 | 2 | 0 |
| Palomar 15 | 20 | 18 | 2 | 0 | 0 | 0 |
| IC 4499 | 10 | 0 | 0 | 4 | 6 | 2 |
| Ruprecht 106 | 10 | 0 | 0 | 8 | 2 | 0 |
| **Total** | **70** | **19** | **13** | **23** | **15** | **3** |

Of 23 partial comparisons, **22 had fewer than two outer checks**.
Four lacked a quadrant. These causes overlap. Nine of the 15 covered
chips had no covered partner at that exposure. Pointing, search limits,
signal, saturation, masks, crowding and the available catalogue all
affect which stars enter the test. The table cannot assign a physical
cause to each miss or estimate instrument reliability.

The primary series contains 2,136 accepted appearances of 992 distinct
Gaia sources, with 722 appearances of 340 identities reserved for
checking. The same star can recur. A search displaced by 25 pixels
accepted 56 of 3,056 candidates, versus 722 of 3,067 at nominal positions.
These controls probe accidental associations without validating every
identity. All 70 delivered chip headers had a separate Gaia EDR3 fit.
We used the solution preceding that extra fit for association. Dependence
on archive geometry and shared calibration remains.

## Can we choose a calibration?

**Keep both shapes under review.** The [published tables](../calibration-transfer/SOURCES.md)
are later models of different eras. We applied them to identical
centroids and refitted each to the same reference stars. The post-repair
shape lowered the maximum error on ten of the 15 covered chips. The
pre-repair shape did better on five. Palomar 15 supplied no covered chip,
so the planned six-field summary is undefined.

| Field with covered chips | Median change of maximum | Median change of outer maximum | Median change of 90th percentile |
|---|---:|---:|---:|
| NGC 6426 | +0.226 | +0.226 | −0.047 |
| NGC 7006 | −0.228 | −0.237 | +0.146 |
| Pyxis | −0.128 | −0.066 | +0.005 |
| IC 4499 | −0.260 | +0.236 | +0.269 |
| Ruprecht 106 | +0.165 | −0.095 | +0.122 |

Values are paired post minus pre differences in mas. Negative favours
the post-repair shape. This table concerns individual covered chips,
including those whose partners lacked coverage.

We next allowed the catalogue positions to vary within a box scaled to
each star's projected formal errors. The [same perturbation](INFERENCE.md)
enters both fits, including their references and withheld stars. On
**12 of the 15 covered chips** we found an explicit perturbation that
reversed the ranking. The other three kept their order throughout the
box under the numerical checks. Each reversal was refitted. A box is
a sensitivity assumption, without a probability of occurrence or a
bound on common bias. Different chip witnesses may be incompatible
with one another.

Across all 38 numerically comparable chips, including partial ones,
33 rankings could reverse. A [separate repeat test](repeats.json)
compared two exposures directly without using catalogue positions as
the target. Only 19 of 56 adjacent chip pairs supplied enough common
stars. Nine favoured pre, seven post and three tied within 10⁻⁶
nominal rectified pixel. Errors common to both exposures can disappear
in a repeat test.

## Would extending the search help?

The [design field](DESIGN-FIELD.md) revealed a possible failure when a
bright peak lies outside the search window. A boundary check recovered
many more check stars there. [ADR-020](../../decisions/ADR-020.md)
then specified a separate test before the other five fields were measured.
The rule extends the search if the original shift reaches seven pixels
on either axis in an eight-pixel window.

On the **30 test images**, that extra trigger never fired. Both policies
used the existing broad fallback on the same 21 of 60 chips and covered
the same two images. Searching broadly from the start on all 60 chips
also covered those two images and lost one individually covered chip.
The [paired results](windows.json) do not support adopting the extra
rule. The test provides no estimate of its benefit on a new boundary
event. The first study and its results remain unchanged.

## Decision for CARTAN

Require a map of **independent checks available at the required time**
before selecting a support or a calibration strategy. Measure the outer
field, common bias and residual curvature separately. The next useful
comparison is a planned check exposure or independent reference against
ordinary reacquisition under the same time budget. Include processing
and restoration and keep the incumbent available. The question remains
whether the extra reference earns its burden through the next change.
