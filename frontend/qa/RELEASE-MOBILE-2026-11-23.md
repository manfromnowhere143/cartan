# CARTAN UI 013 — mobile interaction correction

**Live: https://cartan.danielwahnich.dev/**. Public readback passed on 23 November
2026 at 14:15:34 UTC.

23 November 2026. Refinement of the existing site in `ui/visual-laboratory`, base
`dcc8d8e`, following Daniel's report that mobile engagement differs from desktop.
The specific phone/browser and failing gesture were not supplied. The browser
bridge again returned no available browser/native app. This report distinguishes
reproduced controller failures from unavailable device observation.

## Correction

The old scene still used vertical page-pan arbitration from its earlier scrolling
layout. It discarded vertically led drags. Capture began after horizontal motion,
a second finger could replace the gesture, and a displaced release could select
geometry. Six new regression tests failed on that implementation; all now pass.
The old phone DOM tests also had zero-sized scene elements and silently drew at
960×720. New tests explicitly supply narrow scene dimensions.

The fixed shared controller captures the persistent viewport immediately and
accepts rotation in both axes. A radial movement threshold tolerates tap jitter.
Drawing previews coalesce to one frame; release commits the final angle once.
Second touches, capture loss, cancellation, resize, route exit and window blur
discard the preview. Valid object taps explicitly establish a stable focus return
point. Native page pinch zoom is permitted by the enhanced scene's CSS; reading
surfaces and the unenhanced scene keep normal browser scrolling/zooming.

Touch picking has a bounded 12 CSS px allowance around visible geometry. Exact
hits take precedence, hidden faces cannot become targets, and equally near
competing parts yield no selection. Four named part controls remain available.
Four 44 px direction buttons in View provide rotation without dragging. They are
disabled until the scene controller is ready. Camera/diagram controls remain
outside the inspector and never cover the object. On phones, View uses explicit
control rows and temporarily replaces the annotation area; closing it restores
the selected annotation. The compact interior heading frees more stage space.
The opening's composition, media behavior, theme, geometry and evidence are fixed.

Decision: [UI 013](../docs/ADR-UI-013-mobile-input.md).
Implementation: [diff from sealed UI 012](mobile-2026-11-23/mobile-correction.patch).
URL destinations and selection schema remain unchanged; see
[route and input state map](../docs/steady-workspace-map.md).

## Verification

| Check | Actual result |
| --- | --- |
| Core Node tests | 57 passed, including visible/occluded/assisted picking |
| Application and renderer DOM tests | 70 passed; no test skipped |
| Regression before/after | Six failures before; eight focused input tests pass after, plus two complete touch-flow tests |
| Modelled phone scenes | 288×180, 358×400 and 720×160 CSS px; actual controller dimensions, not CSS layout measurements |
| Complete research path | Touch geometry selection → annotation → part/interface → interrupted synthetic state → evidence → return; persistent object and focus retained |
| Every destination | Touch native controls, reading/close, rotation where applicable, opening return; no document scroll induced |
| Interruption and alternatives | Vertical/diagonal input, jitter, two contacts, lost capture, terminal movement, resize, route exit, blur, reduced motion, forced colors, Save-Data, SVG and modal fallback covered in modelled tests |
| Package | 617 assertions passed; 42 public files; all relative module dependencies present |
| Pinned scientific contract | Valid; all 16 negative controls rejected; not scientific validation |
| Preservation | 35 byte checks against UI 012/Git pin, including all assets, opening DOM/film, adapters, geometry, route state, SEO and unrelated setup change |
| Staged deployment | 208 authenticated HTTP checks passed before promotion |
| Public production | 326 unauthenticated HTTPS checks passed; canonical domain independently resolves to READY UI 013 |
| Local preview | Exact package on http://127.0.0.1:4182/; owned server session 62399 |

Receipts are in [mobile-2026-11-23](mobile-2026-11-23/). Package:
`/private/tmp/cartan-production-20261123-ui013`, 29,574,808 raw bytes. The 15,043-byte
increase across the entire release includes repeated static route markup. Changed
initial-entry files add 2,705 raw bytes; this is file accounting, not measured
network transfer. The new picking module remains behind the existing lazy scene
import. No new asset or scene code loads for hero entry, no new runtime dependency,
and no idle loop. Scheduling assertions show bounded preview work, not measured
frame rate. Host: Apple M1 Pro, 16 GiB, macOS 14.4. Browser throttles, cold entry,
interaction delay, long tasks, dropped frames and physical-phone/field performance
were not measured.

Not run: actual iOS/Android touch or pinch arbitration; native Safari/Chromium
rendering; desktop/390/320/landscape browser screenshots; device orientation and
browser-toolbar layout; optical contrast measurement; real zoom/reflow; VoiceOver
or another screen reader. No new before/after phone captures exist. Native browser
access failed; Daniel previously accepted code verification. Those limitations
remain open rather than being relabelled as device acceptance.

## Release incident and recovery

A relative-path preflight was mistakenly run from the package directory. Its
failure did not stop the following shell command. Vercel auto-linked the unlinked
package to a new temporary project, `cartan-production-20261123-ui013`, and began a
deployment. That command was interrupted. The unintended project and all its
deployments were removed; a subsequent project inspection confirmed absence.
An independent domain readback confirmed the canonical CARTAN domain still used
UI 012. The release package was then explicitly linked to the verified existing
`cartan` project. Identity preflight and deployment now execute as separate,
checked steps; the package was verified again before staging. No global settings,
DNS, existing project settings, research artifacts or credentials were changed.
The incident and cleanup are retained in `temporary-project-incident.json` and
`domain-after-cleanup.json`. The temporary resource was fully reversed.

Current production deployment: `dpl_A5gNp9ev6Febby2cQDN26cuBzSbp`,
`https://cartan-qd9rdz5ir-daniels-projects-ca65133a.vercel.app`.
Rollback retains UI 012, `dpl_8dezgqarduVj2TFKVwPio7hpbA3b`,
`https://cartan-fbgzvkscc-daniels-projects-ca65133a.vercel.app`.

The local View URL was opened with macOS `open` for Daniel to review. This is a
handoff, not an observed browser rendering result. No Git commit or push.
