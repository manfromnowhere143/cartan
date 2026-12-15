# Engineering sample · program 16525

15 December 2026 · Before scoring the four later programs. The [protocol](PROTOCOL.md)
remains fixed. The six exposures were set aside by program before measurement.
[Engineering results](engineering-results.json) · [Per chip](engineering-cells.json)
· [Independent checks](engineering-check.json).

All 12 chips pass the coverage checks. Of 10,218 eligible appearances,
1,949 pass the image cuts. Of those, 646 are withheld and 72 are withheld
in the outer strip. A source appearing twice keeps its role. There are
321 distinct withheld identifiers. Displacing the search by 25 pixels gives
two accepted matches in 3,414 eligible searches. Neither number estimates
a false match probability for a new field.

The strict zero-flag rule removes 8,257 cores. The [ACS calibration description,
Table of data quality flags](https://hst-docs.stsci.edu/acsdhb/chapter-3-acs-calibration-pipeline/3-4-calacs-processing-steps)
identifies warm pixels (bit value 64, present in 5,358 rejected cores), hot
pixels (16, 4,238) and sink pixels or their neighbourhood (1024, 2,115).
Counts overlap. The cut excludes many stars and stays unchanged. The
delivered headers include relative and individual Gaia EDR3 fits as well
as GSC240. Each supplies an unaligned IDC solution for the primary procedure.

An independent forward calculation reads the distortion tables, evaluates
the SIP terms and applies the tangent projection without the WCS routines.
Across both solutions and all 1,949 rows the largest difference from the
propagated catalogue direction is below 0.000009 mas. This tests coordinate
arithmetic after rounding, **not** catalogue accuracy. For each detector and
role, the first, middle and last identifier are refitted by profiling out
flux and sky and searching in two dimensions using Nelder–Mead. All 72
centroids agree within 0.0000001 detector pixel. This shares the empirical
image model. Freeze the same numerical checks for the later sample at
0.01 mas and 0.0001 detector pixel respectively.

The model favours wider placement in eight of 12 cells. Image offsets
favour it in four. In the last pair one held-out identity sets both large
chip 2 maxima. The repeated error could include catalogue, image or association
effects. Do not drop the star, fit the validation sample, choose the winning
program or pool these cases with later exposures.

## Implementation checks

An initial unit test exposed a one-position array indexing error in the
displaced check. A noiseless fixture also let two solvers select different
identities at a numerically tied peak. The numerical maximum is retained
unmodified. Only the diagnostic identifier uses the smallest ID within
10⁻¹² pixel of it. All comparison decisions use the protocol's 10⁻⁶ pixel
tie threshold. Both failures were repaired and tested before the image run.
The spectral and QR solutions agree across the engineering replay.
The run used one worker. Extraction took 7.58 seconds at 312,459,264 bytes
peak RSS. The separate image check took 5.30 seconds at 278,380,544 bytes.
These local timings do not bound operational latency.
