# CARTAN · Research to Laboratory

15 December 2026 · [Research](https://cartan.danielwahnich.dev/research/) ·
[Laboratory entrance](https://cartan.danielwahnich.dev/evolution/) ·
[Decision](../../docs/ADR-UI-025-observatory-entry.md) · [Release](RELEASE.json)

## What jumped

Daniel's screen recording shows four changes of camera on entering Laboratory
from Research. The clearest is 4.950 to 4.967 seconds. The browser displayed
a still made from the wide camera (43° azimuth, 32° elevation), then drew the
compact camera (53°, 37°). A 350 ms opacity transition on each layer allowed
both positions to be visible. The document transition additionally blended
the outgoing observatory and text with the incoming page.

[Frame measurements](recording-match.json) compare a fixed 207 × 182 region
around the telescope to two independent browser references. The origin of
that region was aligned once using the stationary final view. All subsequent
frames used the same offset. These are normalized grayscale correlations
after scaling the recording to 440 × 956. They measure image similarity.
The source recording and its frames remain outside of this repository.

| Recording time | Wide preview | Compact model |
| --- | ---: | ---: |
| 2.867 s | 0.950 | 0.551 |
| 2.900 s | 0.635 | 0.950 |
| 4.950 s | 0.961 | 0.566 |
| 4.967 s | 0.605 | 0.954 |
| 6.967 s | 0.961 | 0.563 |
| 7.000 s | 0.609 | 0.960 |
| 9.067 s | 0.956 | 0.557 |
| 9.083 s | 0.610 | 0.951 |

[Isolation runs](controls.json) used the old release locally with the scene
module held for 320 ms. The original mobile Chromium run and a second run
without the page transition both had 16 samples with both illustrations
above 3% opacity. Disabling the two opacity transitions as well caused a
direct change of angle. Hiding the preview removed that angle altogether.
The latter two controls separately rule out the document fade as the only
cause. The final two rows are trial captures with a 550 ms module delay.

## Correction and checks

Two [locally rendered previews](../evolution-entry-images.cjs) use the
camera's projected extents. Both layers now share one size predicate.
The first completed draw replaces the preview in a single operation. Only
the shared destination control animates across the pages. The approved
interactive camera, scientific values and film are unchanged. The independent
upgrade walkthrough has the same files and worker as before.

The [regression test](../evolution-entry.cjs) delays the scene import and
captures before and after at the same screen coordinates. It samples both
layers on animation frames, checks the outgoing document, and compares the
central 80% × 76% of the stage at 160 × 112. The threshold requires
correlation above 0.94, a mean absolute green-channel difference below
7 on a scale of 255, and sufficient contrast to reject blank images.
These browser comparisons are separate from the operator recording above.

[Previous release](before.jsonl) · [Final package](local.jsonl) ·
[Production](live.jsonl) · [WebKit preview](webkit-440-preview.png) ·
[WebKit first view](webkit-440-live.png). All 14 local combinations
passed across seven screen sizes per engine, including landscape and reduced
motion. No repeated illustration or empty handoff was observed in the frame
samples. Browser emulation cannot establish physical iPhone acceptance.

## Reproduction

Use the [build guide](../../evolution/README.md) with the source commit in
the manifest. Start the local server, then run the following in sequence.
The comparison mode records the earlier release without expecting a pass.

```sh
BASELINE=1 QUICK=1 node frontend/qa/evolution-entry.cjs "$previous_origin"
node frontend/qa/evolution-entry.cjs "$new_origin"
node frontend/qa/evolution-revisit.cjs "$new_origin"
node frontend/qa/evolution-upgrade.cjs "$previous_package" "$new_package"
```

## Publication and rollback

Source `f0aaa0b2c229d9c8198843f3d83e110746d4f8b2` produced the
[manifest](release-manifest.json) for 93 files, 13,985,025 bytes.
The [tests](tests.txt) passed 84 Node checks and seven release identity tests,
and rejected all 16 invalid fixtures. The [package](package-verification.json)
passed 832 checks. After 431 [protected deployment checks](candidate-http.json),
the same deployment `dpl_Fizw1iDK5ootz8nJGWF38sNgZgdH` was promoted.
All 610 [public checks](public-http.json) passed across 129 requests without
credentials on the custom domain.

The [rehearsal](rehearsal.txt) confirmed that an open window stayed on the
prior version until the new worker could activate. Revision
`df0accef56f59c14df76dce4` saves 59 entries totaling 4,474,670 bytes.
After all CARTAN tabs and installed windows close, reopening lets a waiting
update take over. Both engines completed four [live round trips](revisit-live.txt)
each with the worker active. The [replay test](../evolution-revisit.cjs)
also checks the fallback without JavaScript. WebKit passed a fresh
[offline reopening](offline-live.txt) of both application scopes after a
network cut. These checks used browser profiles on a Mac.

The opening page, film, routing, headers, sitemap, titles and project data
are unchanged from the [Research release](../research-20261215/README.md).
The earlier Google indexing observations retain their date. To roll back,
verify the project owner, current domain assignment and readiness of
`dpl_5QmwhiSqY3eXcoWXt4Likqv1FUzU` before restoring that deployment.
Compare the domain to its prior manifest and repeat the worker update test.
