# A search can agree on the wrong edge

16 December 2026 · NGC 6426, the first of six fields. The first four
images suggested [ADR-020](../../decisions/ADR-020.md). All five belong
to the original [ADR-019](../../decisions/ADR-019.md) study. They are
excluded from the subsequent search-policy test.

The initial 45-second image gave a shift near (−15, +9) detector pixels
on both chips after the eight-pixel search failed. Three subsequent
500-second exposures passed that small search. The estimated offsets all
fell within 0.2 pixel per coordinate of (−8, +8). Few accepted check
stars remained after association. A similar count failure can have quite
different causes, including saturation, crowding or defects.

In a [synthetic check](../../../backend/servicing/checks/test_window.py),
24 smooth bright profiles are displaced by exactly (−15, +9). The
smaller window contains the wing of every profile and none of the peaks.
All 24 support (−8, +8). The wider search recovers the known shift.
The actual image matches have no such truth labels.

| Exposure | Original checks on chips 1 / 2 | With boundary rule | Both chips covered |
|---|---:|---:|---|
| jb1604kxq | 25 / 20 | 25 / 20 | Both methods |
| jb1604kyq | 1 / 0 | 17 / 15 | Neither |
| jb1604l0q | 1 / 0 | 19 / 16 | Neither |
| jb1604l2q | 1 / 1 | 11 / 17 | Neither |
| jb1604l4q | 13 / 2 | 13 / 14 | Neither |

![Positions after searching farther. On the second exposure each chip still has a quadrant without a withheld star.](positions.svg)

On the second image the broader method still lacked a check in one
quadrant of each detector. A larger matched list did not deliver a
second covered image. The short image missed the 25 mas test after
an ordinary affine refit of the full unaligned mapping.

The original four tables and receipts reproduced byte for byte after
the second method was added. Direct boundary extraction agreed with
selection from the original and broad tables on all ten detector cases.
The [catalogue sensitivity check](INFERENCE.md) also matters on the
first image. On chip 1 the post-repair shape stayed ahead under the specified
perturbations. On chip 2 the pre-repair shape initially led. A shared
catalogue perturbation exchanged that order. An earlier draft reversed
the label for chip 1. The signed differences and scores are unchanged.
