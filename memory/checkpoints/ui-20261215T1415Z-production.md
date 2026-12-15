# 15 December 2026 · Observatory in production

Daniel approved the direction, kept the film entrance, requested smaller
white type and authorized mobile, PWA, production and search work.
[UI 022](../../frontend/docs/ADR-UI-022-release.md) supersedes the preview
scope of [the initial checkpoint](ui-20261215T1327Z-direction.md).
The approved CARTAN work stays isolated on `ui/evolution-study-20261215`.
Source `9c63761` is live on [CARTAN](https://cartan.danielwahnich.dev/).
Laboratory opens [Evolution](https://cartan.danielwahnich.dev/evolution/).
The original studies and their limitations remain. No GitHub push.

[Production record](../../frontend/qa/evolution-20261215/README.md) includes
deployment and rollback IDs, input and file digests, browser limits and search
status. All 748 package, 395 staging and 566 public checks passed. The
[search receipt](../../frontend/qa/evolution-20261215/search.json) distinguishes
ten processed sitemap URLs from four confirmed indexed URLs. Google declined
the individual request at the daily limit. Recheck Evolution after the next
crawl. Native phone installation and assistive technology remain unverified.

Local deliverables in the evolution worktree are
`output/CARTAN-Observatory.html` and `output/Daniel-portfolio-CARTAN.patch`.
The latter was checked against isolated files from the portfolio main commit.
Use the separate portfolio session for integration and publication.
The existing research checkout's pending environment edit was preserved.
