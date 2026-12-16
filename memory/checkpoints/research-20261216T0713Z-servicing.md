# Research · images after a physical repair

16 December 2026, 07:13 UTC · `research/architecture` through isolated
`integration/observatory-20261215` · [Published measurement and guide](https://github.com/manfromnowhere143/cartan/commit/32670dec83ab30ae986b6bb738c11299fe8a2670)

[ADR-019](../../research/decisions/ADR-019.md) extends the
[previous question](research-20261215T2120Z-exposures.md) to 35 Hubble
images of six different fields after the May 2009 ACS electronics repair.
[Results](../../research/successor/servicing/README.md) ·
[Engine](../../backend/servicing/README.md) ·
[Replay and public checks](../../docs/qa/servicing-20261216/REVIEW.md)

Three images provided simultaneous coverage. Ordinary affine registration
met a trial 25 mas limit within 900 s in IC 4499. NGC 6426 exceeded the
limit. Four other fields lacked a covered image. The end of an exposure
cannot establish delivered service. Of 15 covered chips, 12 admitted a
shared catalogue perturbation reversing the order of the two static
calibrations. No physical error bound follows.

[ADR-020](../../research/decisions/ADR-020.md) separately tested a
boundary rule suggested by NGC 6426. It added no covered image on the
30 test frames. The extra trigger never fired on those five fields.
The original result stands. Both studies preserve their failures.

One interrupted product was completed by byte range on resumption.
All 35 files passed integrity and image checks. Two repeated extractions
matched 140 files. The direct search comparison agreed on all 70 chips.
169 tests passed. The prior site, setup, shared contracts and foundations
are unchanged. The existing setup pin stayed unstaged.

**Next test.** Compare reserving an independent edge measurement with
ordinary reacquisition and a deliberately different exposure. Hold total
time fixed and include readout, validation and restoration. A controlled
physical change with independent metrology is still missing. Keep the
incumbent usable through rejection and recovery.
