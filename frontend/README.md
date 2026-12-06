# CARTAN visual laboratory

A static concept laboratory for spacecraft serviceability research. It presents
prepared-module relationships, an interrupted exchange and a verified copy of a
visibly synthetic evidence fixture. It does not represent validated geometry,
measured recovery performance or flight hardware.

## Source and production — 6 December 2026

The live site is [cartan.danielwahnich.dev](https://cartan.danielwahnich.dev/).
Its December 1 refinement was missing from both approved worktrees. Integration
preserved the UI 013 owner snapshot, then recovered the deployed source in
`1b70e39`. All eight generated pages, 26 other non-media files and nine media
assets matched public bytes. The original authoring checkout was not recovered.
[UI 014](docs/ADR-UI-014-production-source-recovery.md) records that distinction.

**One fix is intentionally not deployed:** the Escape handler referenced the
removed film dialog, breaking workspace return and some panel dismissal. The
repository removes that obsolete reference. Daniel will decide when to deploy.
No production deployment or hosting configuration change accompanies this update.
See the [integration review](../docs/qa/publication-20261206/REVIEW.md) for checks,
source receipts and the exact difference from production.

## Interface

The opening links to research and the laboratory. The interior maintains one
spatial workspace with contextual reading, eight destinations, a saved light/dark
preference and browser Back/Forward. View controls remain beside the drawing;
the exposed exploded-view control presents relationships without asserting
validated separation geometry. Optional WebGL2 and an SVG fallback use the same
schematic. Rendering materials are illustrative.

Pointer input rotates on two axes. Cancellation, multiple contacts and history
changes discard an uncommitted preview. Native part, camera and rotation controls
provide alternatives to dragging. Reduced motion and data-saving policies remain
available. The removed standalone film is retained as a repository asset but is
excluded from the current public package.

Engineering v1 is pinned to `2a4083ac15e64fbf3f6f57355827efd5d2ff0a7a`.
The adapter verifies the canonical fixture's SHA-256 before presenting it.
**SYNTHETIC FIXTURE — NOT EVIDENCE** remains the data boundary. RCA-1 and later
research are not connected to the interface. Missing or unmeasured outcomes do
not become successful results.

## Build and verify locally

No application package installation or backend service is required. From the
repository root, use a new, empty output directory:

```sh
cartan_package="$(mktemp -d)"
python3 frontend/release/build_site.py "$cartan_package"
python3 frontend/release/verify_package.py "$cartan_package"
node --test frontend/tests/*.test.mjs
python3 frontend/vendor/cartan/v1/validate.py \
  frontend/vendor/cartan/v1/fixture.json --self-test --manifest
```

The validator uses Python `jsonschema`. Optional DOM tests use jsdom 26.1.0 in a
separate QA installation, never a runtime dependency:

```sh
CARTAN_JSDOM_MODULE=/absolute/path/to/jsdom \
  node --experimental-vm-modules --test --test-concurrency=1 frontend/qa/*dom.test.mjs
```

The old aperture DOM suite is retained as `qa/aperture-dom.historical.mjs`; it
requires the earlier aperture implementation, available at `4dacd8b`. It is not
part of the current UI suite. Its recorded results remain unchanged. Current
focus tests exercise the workspace inspector instead of the removed film dialog.

The allowlisted package contains eight prerendered routes, canonical metadata,
structured data, sitemap, robots, a manifest, favicon, 404, routing and response
headers. QA, local credentials, source notes and research data are excluded.
Build output is not deployment authorization. Native phone/pinch, assistive
technology, full accessibility and representative performance acceptance remain
open; local Chrome and DOM checks do not complete those reviews.

## Earlier decisions and records

[UI 007](docs/ADR-UI-007-spatial-instrument.md) establishes spatial context;
[UI 011](docs/ADR-UI-011-steady-workspace.md) the persistent workspace;
[UI 012](docs/ADR-UI-012-visible-view-controls.md) non-modal View controls;
[UI 013](docs/ADR-UI-013-mobile-input.md) mobile input.
The [UI 013 README](README-UI013-20261123.md) preserves its dated operating and
release description, including older previews and superseded film behavior.
[Asset provenance](docs/asset-registry.json), the
[frozen contract](../contracts/cartan/v1/README.md) and
[licensing boundary](../LICENSING.md) continue to apply.
