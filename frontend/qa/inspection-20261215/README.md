# CARTAN · Spacecraft inspection

15 December 2026 · [Assembly](https://cartan.danielwahnich.dev/evolution/?view=assembly&step=3) · [Mission](https://cartan.danielwahnich.dev/research/#mission) · [Decision](../../docs/ADR-UI-026-inspection.md) · [Release](RELEASE.json)

Daniel confirmed the [previous entry fix](../entry-20261215/README.md).
The shared renderer now draws a recessed optical seat, separated cooling
hinges and convex front elements on the imager. Fixed studio emitters have
a soft falloff. The spacecraft remains a concept illustration in arbitrary
units. No analytical results or physical qualification changed.

The assembly opens wider around the central frame. Keyboard focus and
pointer hover illuminate the corresponding leader. The two arrows beside
the selector step through the parts available at this stage, including in
isolation. Research carries the chosen component into Assembly. The short
landscape layout keeps the mark, instrument and selector in view. The
opening film retains its original footage and entrance.

## Rendered comparison

| Matched browser view | Previous | Current |
| --- | --- | --- |
| Complete assembly, Chromium 1440 × 875 | [Earlier](pairs/previous-assembly.jpg) | [Current](pairs/current-assembly.jpg) |
| Phone, WebKit 390 × 844 | [Earlier](pairs/previous-phone.jpg) | [Current](pairs/current-phone.jpg) |
| Isolated cooling, Chromium 1440 × 875 | [Earlier](pairs/previous-cooling.jpg) | [Current](pairs/current-cooling.jpg) |
| Research imager, Chromium 1440 × 875 | [Earlier](pairs/previous-imager.jpg) | [Current](pairs/current-imager.jpg) |

The [local comparison](comparison.py) takes the pairs directory and a
destination HTML path. It writes one offline file with the above captures.
The [review](review.txt) checked all views and both versions at three sizes.
No operator recording or Nisayon assets enter this release.

## Graphics measurements

The [draw test](../evolution-draws.cjs) observes WebGL2 submissions for the
fully separated configuration at step 3, 1440 × 875 and 1× scale. Compare
the [previous build](before.jsonl), [candidate](graphics.jsonl) and
[public build](graphics-live.jsonl). Both engines returned these counts.

| Measurement | f0aaa0b | d1b9da2 |
| --- | ---: | ---: |
| Initial buffer uploads, bytes | 7,794,192 | 2,381,432 |
| Draws for one camera step | 109 | 55 |
| Offscreen draws in that step | 54 | 0 |
| Triangle submissions during that step | 162,162 | 91,262 |
| Draws for a comparison slider step | 188 | 95 |
| Draws during the stationary sample | 0 | 0 |
| Triangle submissions when moving the parts | 162,162 | 182,522 |

Finer details add triangles when the geometry moves. Changing separation,
tilt, phase or which components are isolated must refresh depth. Camera
movement alone reuses it. Comparison retains an extra shadow map until
leaving that view. These counts measure work submitted by the browser.
They cannot establish frame rate, latency, energy use or total GPU memory
on an actual phone.

The [intermediate change](indices.jsonl) at 1c67f38 reproduced all 25
reference framebuffer hashes per engine before detailing. The [final
comparison](shadows.jsonl) matched all 25 poses per engine with depth
redrawn for every pass, including a change under a fully closed wipe.
The [globe check](globe.jsonl) turned the Research globe to three angles
per engine. Reusing the parallels and unit meridian reduced explicit sine
and cosine calls during a step from 20,877 to 50. The largest observed
difference in the recorded run was one channel level out of 255.

## Verification and reproduction

Use the [build guide](../../evolution/README.md) for the previous and current
release commits, each served on its own loopback port. Use the separate
Playwright installation, with pngjs available to the globe check.

```sh
BASELINE=1 node frontend/qa/evolution-draws.cjs "$previous"
node frontend/qa/evolution-draws.cjs "$current"
node frontend/qa/evolution-shadow.cjs "$current"
node frontend/qa/research-grid.cjs "$previous" "$current"
node frontend/qa/evolution-inspection.cjs "$current"
node frontend/qa/evolution-entry.cjs "$current"
node frontend/qa/evolution-revisit.cjs "$current"
node frontend/qa/evolution-upgrade.cjs "$previous_package" "$current_package"
```

The [tests](tests.txt) passed 84 Node and seven release identity checks
and rejected all 16 invalid fixtures. The [rehearsal](rehearsal.txt)
covers the film, reduced motion, focus modality, handheld sizes, comparison,
direct links, WebGL loss, offline update and both portable files. The
[local](local.jsonl) and [live](live.jsonl) entry checks saw no double
spacecraft or blank handoff in 14 local and four production comparisons.
See [public inspection](inspection-live.txt), [repeated navigation](revisit-live.txt)
and [WebKit offline reopening](offline-live.txt). Device sizes and touch
were emulated on a Mac. Physical phone performance remains unmeasured.

## Publication

The [manifest](release-manifest.json) identifies source
`d1b9da297104e078bfd08fa3c9d52cd35f91da00` and the 93 public files.
All 832 [package checks](package-verification.json) passed. Deployment
`dpl_9aUc7cGMTU9mTdwVPmcWPwwBq7as` passed 431 [protected checks](candidate-http.json)
before promotion. All 610 [public checks](public-http.json) passed on the
custom domain without credentials. The root worker now saves 59 entries
and 4,497,296 bytes at revision `6d60d5f21d1f109278310052`. The site
grew by 23,475 bytes. The two refreshed social images use the new geometry.
Search metadata, sitemap, routing and headers are unchanged. Previous
[Google observations](../research-20261215/README.md) retain their date.

Before rollback, confirm the domain still points to this release, verify
the same project owner and check readiness of the previous deployment
`dpl_Fizw1iDK5ootz8nJGWF38sNgZgdH`. Restore that deployment and repeat
the public manifest and application update checks.
