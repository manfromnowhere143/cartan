# Association failures · diagnostic plan

15 December 2026 · Written after the first full extraction, before the
later matched rows were scored. The [primary protocol](PROTOCOL.md)
remains unchanged. Both chips of jfln02qpq, jfln02qrq and jfln02qtq missed
the 20-supporter minimum. The extraction completed normally. A wrapper
expecting 60 measured cases stopped. The continuation checks the available
rows and requires both chips of every exposure to be accounted for.

Reconstruct the coarse search independently on every exposure of the
affected visit, including the three that passed. Use the same unaligned
projection, catalogue roles, image cuts, 17 × 17 search, histogram,
neighbourhood and minimum. Record counts, mode, pointing-quality header
keywords when present, the two WCS names, number of candidates, peak
failures and how many support the mode. Compare with the archived results.
Use the original FITS hashes. Keep the search size fixed. Do not perform
a second fit, reassign the visit, infer a physical fault from a label,
or admit a failed case on the strength of the diagnostic. No new sources,
hardware, services or dependencies. One worker, 120 seconds and the
existing memory limit.

## Observed outcome

The [diagnostic](../../../backend/exposures/diagnose.py) reproduced all
six failures and the six successful supporter counts in the same visit.
See the [per-chip record](association.json) for the candidate totals and
first rejection reasons.

| 30 April 2026 UTC | Exposure | Chip 1 supporters | Chip 2 supporters |
|---|---|---:|---:|
| 20:10:41 | jfln02qpq | 0 | 1 |
| 20:19:30 | jfln02qrq | 1 | 1 |
| 20:28:19 | jfln02qtq | 9 | 6 |
| 21:43:37 | jfln02qzq | 512 | 581 |
| 21:52:26 | jfln02r1q | 554 | 631 |
| 22:01:15 | jfln02r3q | 561 | 635 |

The first two exposures have very few bright, unflagged candidate peaks.
In the third exposure enough peaks exist on chip 1 but just nine support
the local mode. Its partner later in the visit succeeds on both chips.
Both members of that pair contain the same QUALITY text, including
LOCKLOST and SLEWING. The first two failures have empty QUALITY text.
Neither the warning text nor an ordinary exposure flag would reproduce
the observed distinction. No cause is assigned. The appropriate next test
would compare independently retained pointing and acquisition records.

Reproduce the diagnostic using the [raw-input instructions](../../../backend/exposures/README.md)
and `"$py" -B -m backend.exposures.diagnose "$raw"`.
