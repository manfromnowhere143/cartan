# Image calibration and reference loss

15 December 2026 · Research architecture · [Verified science revision](https://github.com/manfromnowhere143/cartan/commit/111cf8ab9625c82b99c675f1f05f57efa56a5ea2)

The [image comparison](../../../research/successor/exposure-replay/README.md)
and [reference loss study](../../../research/successor/reference-loss/README.md)
answer different questions. Wider spacing reduced the largest error in
19 of 21 model comparisons and nine of the same 21 measured comparisons.
Neither regular nine-point grid gives a uniform quadratic error bound
with one missing report and one undetected wrong report. Retain the
incumbent until the replacement has demonstrated the required image.

## Decision sequence

* [ADR-017](../../../research/decisions/ADR-017.md) at `b0c831f` initially
  selected 16 observations by metadata. After an interrupted transfer,
  all 16 requests for individual FLC products returned HTTP 404. The
  [inventory](../../../research/successor/exposure-replay/SOURCES.md)
  showed only FLT products for those entries. The amendment at `5853b29`
  selected all 36 eligible 40-second exposures before examining any
  pixels. The [measurement protocol](../../../research/successor/exposure-replay/PROTOCOL.md)
  at `ac62f6b` preceded the six engineering exposures at `1c7ff61`.
* [ADR-018](../../../research/decisions/ADR-018.md) at `5a73b00` followed
  the engineering sample. The geometry search at `95c789b` and exact
  bounds at `5750b28` preceded the [single substitution test](../../../research/successor/reference-loss/SUBSTITUTION.md)
  at `6437a7b`. The estimator, engineering choices and evaluation code
  at `47b7508` and `a3cbe27` preceded the later images. The engineering
  [indexing and tie corrections](../../../research/successor/exposure-replay/ENGINEERING.md)
  and two mistaken synthetic expectations remain documented.
* A wrapper expected 60 measured cases and stopped after extraction.
  Both chips of three exposures had too few matches. A separate
  [diagnostic](../../../research/successor/exposure-replay/FAILURES.md)
  specified at `9760a4a` reproduced the six failures and six successes
  in that visit. All failures stayed in the denominator. Reference choices
  and availability at `6718d6c` preceded scoring at `425b534`.
  The README and roadmap followed at `111cf8a`.

## Reproduction and limits

[Image replay](../../../backend/exposures/README.md) ·
[Exact verification](../../../backend/reference_loss/README.md) ·
[Hashes, timings and measured memory](replay.json)

* Verified 36 archive digests. A second extraction reproduced 36 tables
  and 36 receipts byte for byte. A separate forward projection checked
  both header solutions for 11,080 star appearances. The largest
  disagreement was below 0.000009 milliarcsecond. Independent numerical
  refits of 396 centroids agreed within 0.00000011 detector pixel. These
  checks share input data and calibration assumptions.
* Replayed both samples, the failed match diagnostic, the exact nominal
  and available-position bounds, the interval examples, the two selections
  and their measured scores. Regenerated both figures exactly. The two
  previous ADR-016 reports also reproduced byte for byte.
* 124 distinct tests passed. Backend discovery ran 65, the separate
  certificate, interface and observation suites ran 12, 11 and 11, and
  the image and substitution checks ran 22 and three. The 14 standard
  library and 11 optimized repeats are excluded from the total.
  Ruff lint and format checks passed on 30 files.
* Runs used one worker. The largest recorded process reached 321,634,304
  bytes resident. The older certificate runner reported that macOS did
  not enforce its requested 256 MiB address-space limit. Its observed
  peak was 21,577,728 bytes. Observed memory and wall times exclude
  network transfer and rendering and give no flight latency guarantee.

The 30 later images provided 60 chip cases. Six lacked an association,
one further case lacked overall coverage, 21 more lacked edge coverage
and 11 more could not fill both layouts. Only 21 supported a paired
score. One field, recurring stars and shared astrometric calibration
limit independence. No physical support change was observed. The
geometric bounds require credible limits on ordinary errors and on
departures from the assumed field model.

## Public readback

The isolated candidate preserved site inputs, setup, contracts and
foundations. The 14 research commits passed author, committer, message,
diff and redacted Gitleaks checks. [GitHub readback](readback.json)
matched all 1,472 paths, modes and object identifiers at the science
revision and all 14 selected raw downloads. The production deployment
was unchanged.

The updated [Mermaid source](progression.mmd) rendered locally to
[SVG](progression.svg) and [PNG](progression.png). Eleven other README
diagrams were unchanged. GitHub [rendered](render.json) all twelve with
titles and descriptions. The first equation counter looked for a MathJax
container. GitHub exposed MathML instead. Repeated the check on both
pages and required a visible renderer and a matching math element for
each equation. Both passed. Reviewed the published
[mission path](github-progression.png), [measured comparisons](github-positions.png)
and [ambiguity example](github-ambiguity.png) at the pinned revision.
