# UI 011 — local steady-workspace review

Successor: [UI 012 corrected production release](RELEASE-STEADY-2026-11-23.md).
Daniel approved deployment and then identified the View-card occlusion in a
screenshot. View was moved into the normal control strip before shipping.
The pre-correction local findings below remain historical.

The local candidate is **http://127.0.0.1:4182/laboratory/**. Opening remains at
http://127.0.0.1:4182/. Package:
`/private/tmp/cartan-steady-candidate-20261123-ui011-r2`.
The existing production site was not changed by this refinement. No publication,
hosting change, Engine edit, new model session or setup modification occurred.

Ownership: UI worktree, `ui/visual-laboratory`, base `dcc8d8e7b6af3df797eea32fc27dc5bba187eb5e`,
common Git directory `/Users/danielwahnich/workspace/cartan/.git`. Existing pending
work was retained. The unrelated launcher change in `config/environment.json`
has the same SHA-256 as the entry baseline. No commit or remote write was made.

## Entry diagnosis and implementation

The previous narrow/short layout stacked the article after the object. Route
focus then called `scrollIntoView` on that article. Back restored stored document
offsets while native automatic restoration was also enabled; initial direct entry
did not normalize an inherited offset. All three application regressions failed
before the change and pass afterward. This reproduces the code paths in a DOM
harness, not independently observed native-browser pixels.

One viewport shell now holds the destination, visual anchor, available controls
and eight-destination navigation. The old competing responsive interior layout
was removed. Detailed writing moves into one centered inspector with its own
scroll area. Selection adds a concise annotation; repeated selection opens the
part. Source-bound leaders use visible faces of the unchanged schematic and
fall back to compact labels when there is no clear space. Reading and view
controls remain outside the scrollable summary. The instant path is the baseline.

See [route/state map](../docs/steady-workspace-map.md),
[decision record](../docs/ADR-UI-011-steady-workspace.md), and the
[implementation diff against UI 010](steady-2026-11-23/implementation-vs-ui010.patch).
The diff compares sealed public artifacts; it excludes unrelated setup changes
and local QA files. The earlier production package remains intact as the baseline.

## Results

| Check | Result and practical limit |
| --- | --- |
| Existing Node checks plus annotation geometry | 53 passed; [receipt](steady-2026-11-23/core.tap) |
| Application DOM and interaction checks | 56 passed; [receipt](steady-2026-11-23/dom.tap) |
| Laboratory → part → annotation → interface → State → Evidence → return | Passed with the same scene/viewport nodes, selection, camera and layout |
| All eight destinations | Route entry, own anchor, details, exit, history and focus exercised; widths/heights modelled at 1440×900, 390×844, 320×568, 844×390. These are not browser layout tests |
| Selection, rapid reselection, Escape, Back/Forward, direct panels, legacy URLs | Passed; close/traversal race queued; reading position and focus restored |
| Pointer-outline regression and interrupted drag | Existing shared focus/capture checks passed; actual native input not observed |
| Keyboard/native modal fallback | Heading/return focus, fallback containment, inert restoration and blocked outside activation passed in DOM models |
| Reduced motion, forced-colors policy, Save-Data, missing renderer, missing vision image, unavailable fixture | Application branches passed; visual CSS effects not rendered in browser |
| Contract | Valid; all 16 negative controls rejected; no scientific validation implied. [Receipt](steady-2026-11-23/contract.json) |
| Static package | 598 assertions; eight crawlable paths, meaningful no-JS content, canonical metadata, source links, allowlist, true 404 configuration. [Receipt](steady-2026-11-23/package-verification.json) |
| Local HTTP | 88 assertions: served bytes, selected direct URLs, missing-route 404, media range, correct package. [Receipt](steady-2026-11-23/local-http.json) |
| Preservation | 25 byte checks passed: opening DOM, film dialog/integration/controller, media/art, theme/focus behavior files, geometry, adapters, fixture and setup change. [Receipt](steady-2026-11-23/preservation.json) |
| Contrast / glass / reflow | Solid opaque text material and inherited full-contrast theme tokens; optical frame gated by support/preferences/Save-Data. CSS audited; actual pixel contrast, zoom and filter rendering not tested |

## Weight and performance

Host: Apple M1 Pro, 16 GiB RAM, macOS 14.4. No browser CPU/network throttle was
available. Package size is 29,558,437 bytes across 41 public files: +36,397 bytes
against UI 010, including eight generated documents. Initial modules plus styles
add 7,133 bytes when each file is gzip-compressed independently. Lazy scene
modules total 21,635 uncompressed bytes. These are package/source measurements,
not a browser resource waterfall or a loading-time claim.

The added weight pays for the shared inspector, route anchors, deterministic
focus/history and responsive shell. Existing media and geometry bytes are
unchanged. Tests verify zero new scene-module or fixture requests on opening.
Annotation placement reuses one projection for its occlusion checks instead of
re-projecting the mesh per candidate. No dependency or idle drawing loop was
added. Cold browser entry, repeated-selection interaction delay, dropped frames
and long tasks remain unmeasured; there is no speed, device or field-performance
claim. [Full weights](steady-2026-11-23/weights.json).

## Captures and support limits

Fresh CUA inventory returned no enabled surfaces: native pipe startup failed and
the browser access host was unavailable. Daniel explicitly asked to proceed with
code verification and open the finished local preview. No current browser or
phone before/after captures could be obtained. Earlier user screenshots are
historical dark-interface evidence, not the current UI 010 light baseline.

Eight [before/after schematic SVG/PNG renders](steady-2026-11-23/) at 1280 and 320
drawing pixels, in light and dark, are retained. They use the unchanged geometry
and actual annotation placement code. The wide light and narrow dark results
were inspected. They demonstrate drawing/annotation placement only, **not page
screenshots, viewport layout, native fallback rendering or phone testing**.
Generate them with `node frontend/qa/render-steady.mjs`, then librsvg. The drawing
geometry remains an explanatory relationship, not a measured system.

Installed versions were read from app bundles: Chrome 158.0.8127.36 and Safari
17.4 (19618.1.15.11.12). Neither was exercised through the unavailable bridge.
[WebKit's dialog introduction](https://webkit.org/blog/12209/introducing-the-dialog-element/)
documents Safari 15.4 support; native modality is feature-detected and has a
fallback. [Safari 18's release notes](https://developer.apple.com/documentation/safari-release-notes/safari-18-release-notes)
add unprefixed backdrop filtering and View Transitions. Therefore the installed
Safari 17.4 is expected to take the solid inspector path under this unprefixed
support query; that is an inference from documentation, not an observed result.
The design does not require View Transitions. The
[W3C Level 1 specification](https://www.w3.org/TR/css-view-transitions-1/) was
reviewed; a document-wide transition is unnecessary here. The Filter Effects TR
fetch failed in this session; no fresh implementation claim is based on it.

Not run: native Safari/Chromium rendering, fresh opening/interior/evidence browser
captures, physical touch, real Back/Forward layout, 200%/400% browser zoom,
VoiceOver/other actual screen reader, painted forced colors/reduced transparency,
GPU/device performance, cold/repeated-entry browser timing and field performance.
The preview is ready for Daniel's visual review; these limits remain open rather
than being described as accepted device behavior.
