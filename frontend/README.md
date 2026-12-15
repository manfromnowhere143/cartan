# CARTAN visual laboratory

A static concept laboratory for spacecraft serviceability research. It presents
prepared-module relationships, an interrupted exchange and a verified copy of a
visibly synthetic evidence fixture. It does not represent validated geometry,
measured recovery performance or flight hardware.

## Current production · 15 December 2026

The original film is the entrance. Laboratory opens the new
[observatory](https://cartan.danielwahnich.dev/evolution/). Follow the
[current build and mobile checks](evolution/README.md) with
`--evolution-release` to include the root PWA, the new study and all
previous routes. The [Research article](https://cartan.danielwahnich.dev/research/)
opens the mission, findings, proposed test and original sources. See the
[release record](qa/inspection-20261215/README.md) for exact source, graphics
verification and rollback. The [Research release](qa/research-20261215/README.md)
records the search results.

## Retained December 10 baseline and December 12 recovery

The live site is [cartan.danielwahnich.dev](https://cartan.danielwahnich.dev/).
The 12 December source review recovered the retained December 10 authoring
snapshot for the standalone Research page and upgrade Laboratory. All **59 public
files** and the routing configuration rebuilt byte-for-byte; read-only public
verification passed 419 checks. No deployment was made during this recovery.
[UI 020](docs/ADR-UI-020-source-bound-review.md) and the
[source inventory](docs/source-recovery-2026-12-12.json) record its provenance.
The snapshot is retained authoring source, not a recovered original Git commit.

The existing builder now records source-input digests, clean/dirty Git identity,
Python/Node versions, build options, public routes and a deterministic build ID.
Dirty inputs are explicitly identified and cannot claim a clean source commit.
These receipts establish software provenance and package identity, not physical
validity, independent authorship authentication or device acceptance.

Earlier [UI 014](docs/ADR-UI-014-production-source-recovery.md) describes the
December 1 reconstruction. [UI 016](docs/ADR-UI-016-authorized-identity-release.md)
records the later authorized deployment, including the Escape correction. Its
old production hold is historical; this review makes no new publication.

## Earlier workspace interface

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
**SYNTHETIC FIXTURE — NOT EVIDENCE** remains the data boundary. The separate upgrade Laboratory displays a constructed ECA-2 analytical case,
with its original assumptions and source links. It does not execute the physical
experiment or establish later architecture findings. Missing or unmeasured outcomes do
not become successful results.

## Reproduce the earlier Research release

No application package installation or backend service is required. From the
repository root, use a new, empty output directory:

```sh
cartan_package="$(mktemp -d)"
python3 frontend/release/build_site.py "$cartan_package" --research-release
python3 frontend/release/verify_package.py "$cartan_package"
node --test frontend/tests/*.test.mjs
python3 -B -m unittest discover -s frontend/tests -p test_release_identity.py -v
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

The allowlisted package contains eight primary routes and the upgrade Laboratory,
including the standalone Research document and preserved legacy query view,
canonical metadata,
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
