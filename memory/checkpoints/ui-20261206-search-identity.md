# Search identity candidate — 6 December 2026

Owner: unified search identity session. Branch: `feat/unified-search-20261206`.
Baseline: `b4b2b71897eb3b2ae059ae9a62cabb0020807bef`.

The Research and Evidence pages now describe repeated spacecraft reconfiguration,
physical architecture/evidence co-design and the conditional RCA-1 results. Source
links pin the completed analytical packet. The original synthetic viewer retains
its limitations. Metadata and the existing runtime route table agree. Daniel's
canonical Person ID is shared without asserting Nisayon ownership.

Changed sources: `frontend/index.html`, `frontend/routes.mjs`,
`frontend/seo.json`, `frontend/workspace-shell.mjs`; rationale in UI ADR-015.
No research record, contract, media, dependency or fixture changes.

Verification retained by the unified search audit: 59/59 frontend core tests,
633 package assertions, and 18 Chromium page states covering three pages at
desktop, mobile and narrow widths with JavaScript enabled and disabled. All
returned 200 without horizontal overflow or reported JavaScript errors. These
checks do not establish flight readiness or physical experimental results.

Reproduce with `node --test frontend/tests/*.test.mjs`, followed by the existing
`frontend/release/build_site.py` and `verify_package.py` over a fresh package.
Production remains explicitly deferred by the current owner handoff and UI 014.
This candidate does not lift that hold. The owning UI/integration lane can review
and merge it without changing the deployed release. Roll back independently by
reverting this source commit; retain the existing production package.
