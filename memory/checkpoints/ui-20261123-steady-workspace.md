# UI lane checkpoint — steady workspace

23 November 2026, UI-owned `ui/visual-laboratory`, base `dcc8d8e`. Latest operator
request: refine the existing site locally, preserve opening/media, no publication
or hosting change. Browser bridge remains unavailable; Daniel accepted code
verification and asked for the completed preview to be opened.

UI 011 replaces the local presentation at http://127.0.0.1:4182/ with one bounded
interior shell, contextual annotations, a shared native inspector and explicit
route/selection/panel history. It fixes competing document restoration and
heading scrolling. All eight destinations have an anchor, reading and exit.
The earlier UI 010 production package/site is unchanged. No engine, schema,
fixture, qualified geometry or setup edits. Existing dirty work is preserved.

Package `/private/tmp/cartan-steady-candidate-20261123-ui011-r2`; loopback preview
session 17823. Baseline `/private/tmp/cartan-production-20261123` retained.
109 tests (53 core + 56 DOM), 598 package assertions, 88 local HTTP assertions,
16 contract negative controls and 25 byte-preservation checks pass. No commit,
push, deployment, hosting change or external message.

[Review](../../frontend/qa/REVIEW-STEADY-2026-11-23.md),
[route/state map](../../frontend/docs/steady-workspace-map.md),
[ADR](../../frontend/docs/ADR-UI-011-steady-workspace.md),
[receipts and artifact diff](../../frontend/qa/steady-2026-11-23/).
Current browser/phone captures, native layout/zoom/touch/AT and performance are
not verified. Schematic PNGs are drawing renders only. Next action: Daniel's
local visual review; resume native device checks if browser access returns.
Do not publish this candidate without a new instruction.
