# CARTAN production · 15 December 2026

[Opening film](https://cartan.danielwahnich.dev/) ·
[Observatory](https://cartan.danielwahnich.dev/evolution/) ·
[Compare instruments](https://cartan.danielwahnich.dev/evolution/?step=3&reveal=31) ·
[Research](https://cartan.danielwahnich.dev/research/)

Daniel requested production publication after reviewing the observatory,
smaller white typography, the original entrance, mobile behavior and search.
[UI 021](../../docs/ADR-UI-021-evolution.md) records the interaction and
research boundaries. [UI 022](../../docs/ADR-UI-022-release.md) superseded the
preview restriction and selected the release and offline behavior.

## Release identity

The [receipt](RELEASE.json) binds the release, verification records and local
deliverables by digest. The source is the clean CARTAN commit
`9c63761cae9a0d2fb45d000467f90e91698a396f` on `ui/evolution-study-20261215`.
The subsequent QA commit records this release. To replay the exact build,
use a clean checkout at the source commit and the [builder instructions](../../evolution/README.md).
The [manifest](release-manifest.json) specifies the toolchain and input hashes.
The builder verifies its research projections against `4fc3d17`.
A change in committed HEAD changes the recorded build identity.

Only the prebuilt static output went to the existing CARTAN project.
The production target was staged without moving the domain. After the
[protected checks](candidate-http.json) and a second check of the old alias,
the exact deployment `dpl_9gV9SEUzm7muE767J1y7zFdx2J8R` was promoted.
The alias then resolved to this ready production deployment. For rollback,
restore the previous deployment `dpl_DCQAtZ2bwqqSHDDS2XgRiQo9h8ZX` after
confirming project and current alias. Recheck public routes and existing
installed clients separately. A domain rollback cannot clear browser caches.

## Verification

- 79 Node tests and 7 release identity tests passed. The fixture validator
  rejected all 16 negative controls. The illustrated geometry supplies no
  physical measurements. Scientific results and their limitations stand.
- [748 package checks](package-verification.json), 395 protected checks and
  [566 unauthenticated public checks](public-http.json) passed. The public
  server returned the reviewed bytes for 84 ordinary files and the exact
  error document on nine invalid paths. The checks include canonical redirects,
  preserved links, HTTPS, security headers and partial media responses.
- Desktop Chromium covered 320 × 568 through 1440 × 900, keyboard access,
  reduced motion, camera and component controls, context recovery and a
  no-WebGL fallback. Mobile checks included portrait and landscape, synthetic
  touch gestures, opening links, a separate upgrade worker and offline reopening.
  Chromium reported no installability errors. The WebKit rehearsal used a fresh
  context with the local origin withdrawn. The persistent WebKit harness did
  not retain a control cache entry. Live WebKit also played the opening film
  and reached the 3D laboratory, the graphite comparison and Research.
  [Portrait](chromium-mobile.jpg) · [Comparison](chromium-compare.jpg) ·
  [Landscape](webkit-844.jpg). These are rehearsal captures. Physical phone,
  native Home Screen and assistive technology testing remain open.
- The root worker verifies 53 files totaling 4,132,484 bytes. Once installed,
  it can reopen the entrance, Research and Evolution. The film streams online.
  The separate portable HTML includes the film, local 3D modules and their
  license. A clean offline Chromium context loaded it and exercised the
  comparison, component, alignment calculation and film without HTTP requests.
  The new review tool reproduced the same bytes. Outside links require a
  connection. Neither local deliverable is part of the hosted package.

## Search and identity

The [public audit](identity-audit.json) covered 33 sitemap pages at six
origins, with 271 passing page checks and no duplicate titles or descriptions.
The portfolio retained “Daniel Wahnich” and “AI Systems Engineer”. CARTAN's
project and creator identifiers agree across its opening, Evolution and
Research pages. Links to the portfolio work page are live.

[Search Console](search.json) accepted the CARTAN sitemap for the domain and
verified URL prefix with HTTP 204. Both properties reported ten submitted
pages, zero errors and zero warnings after processing. Inspection confirmed
the home, Research, upgrade laboratory and Evidence URLs were indexed.
Their last crawls predate publication. Google had yet to confirm the new
versions. The browser listed Evolution as discovered via the sitemap, while
the inspection API still returned unknown. Neither showed it indexed.
Google declined the single manual request because the daily quota was
exhausted. No further requests were made. Recheck coverage before any later
manual request. Submission carries no ranking or timing guarantee.

The local portfolio patch targets `3c818736d981d2ddf4c28bf84cb0c916196bb4bd`.
It updates the work page, research listing, search description, registry and
material edit dates. An isolated copy passed a clean patch application,
TypeScript parsing and identity checks. The separate portfolio was neither
built nor deployed. Its repository rule requires a portfolio-rooted session.
