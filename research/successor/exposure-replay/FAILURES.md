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
