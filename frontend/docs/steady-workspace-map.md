# UI 011 — route, selection and reading map

UI 012 correction: `panel=view` is now a non-modal control strip in the stage
controls row, above navigation. View/Done and Escape preserve adjustments;
part/interface/reading panels still use the shared inspector. The contract link
is in part reading. See [UI 012](ADR-UI-012-visible-view-controls.md).

23 November 2026. Same CARTAN UI worktree and static stack, local candidate only.
Supersedes the UI 007 side-column/stacked-phone presentation, not its research
boundaries, fixture pin, geometry or the approved opening.

| Destination / direct URL | Visible anchor | Detail / return |
| --- | --- | --- |
| Opening `/` | Approved concept film/still and composition | Existing film dialog; Explore architecture enters Laboratory |
| Laboratory `/laboratory/` | Entire prepared-module relationship schematic | First part selection annotates; repeat or annotation button opens part inspector; interface leads to State |
| Research `/research/` | Persistent object and observation/state distinction | Question and scope in inspector; State, Comparisons and Sources links |
| State `/interruption/` | Unchanged schematic beside one verified synthetic report | Authored partial/locked candidates; physical reachability and retention/isolation unresolved; exact receipt in Evidence |
| Evidence `/evidence/` | Pinned-example identity and verification status | Exact fixture link and full receipt; return to State |
| Comparisons `/comparison/` | Persistent object and competent baseline names | Original protocol, conditions and limitations in inspector; return to Evidence |
| Sources `/sources/` | Persistent object and original primary-source links | All four original references and limits in inspector; return to Research |
| Vision `/vision/` | Existing generated assembly concept, explicitly unvalidated | Original vision writing in inspector; research return; readable missing-image fallback |

`workspace-state.mjs` owns URL parsing/serialization. `app.mjs` owns committed
navigation, focus/history, media policy and verified fixture loading. The shell
never invents another route state. `workspace-shell.mjs` moves the original
reading DOM into one native dialog and restores it using DOM placeholders.
`workspace.css` owns the enhanced viewport layout. Original reading remains in
static publication HTML for no-JS routes. No content framework or runtime
dependency was added.

Persistent state: destination; `part`; explicit selection versus default overview;
`panel=part|interface|reading|view`; evidence presentation `record`; return `from`;
camera preset, bounded integer azimuth/elevation, diagram separation and drawing
preference. Part/interface panels are Laboratory-only. Vision has no camera
panel. Invalid queries do not become data. `detail=interface`, earlier notes
queries and legacy section hashes remain readable aliases. Canonical metadata
always identifies the destination URL, not a selected camera or overlay.

First selection preserves camera/layout, presents one function-bound fact, and
does not open a reading panel. Re-selection opens the part panel. The interface
panel uses the original 2D relationship schematic; it does not change the 3D
view. Close/Escape unwinds a panel opened in this history; a directly loaded
panel closes to its own stage. Camera adjustments replace the current view-strip
entry. Explicit Close preserves those adjustments. Native Back/Forward follows
the recorded history. Navigation arriving during an asynchronous close waits
for that traversal and commits the latest request.

History stores focus and inspector reading position. Interior document entry is
zero; native automatic restoration is disabled. There is no heading
`scrollIntoView`. Focus targets inside parked reading DOM or closed dialogs are
ineligible. Close returns to the visible opener; route changes focus the shared
destination heading. Native modality is preferred. The fallback contains Tab,
redirects outside focus, blocks outside activation, and restores background
inert state. Ordinary reflow remains available at very short/zoomed viewports.

`spatial-scene.mjs` still lazy-loads the same SVG/WebGL2 geometry only after an
interior is entered. `scene-annotation.mjs` projects the existing faces, checks
occlusion, and places a leader only if its label fits outside the full silhouette.
Otherwise the same native annotation button occupies the reserved strip/compact
side area. Nothing draws during idle. No geometry, measurements, trajectories,
physical-state reconstruction or qualification were added.

The point-of-use scientific boundary remains explicit: the geometry is an
explanatory schematic; the report and two candidates are synthetic author-assigned
fixture content; physical reachability is unverified; no operational release
recommendation is shown. The pinned contract is unchanged at
`2a4083ac15e64fbf3f6f57355827efd5d2ff0a7a`, fixture SHA-256
`b231fa24f057ce647dbf282ed8233fc88d0bbbed579995213306edac30e65d44`.

All existing art/media retains its provenance in
[the source ledger](interior-provenance-2026-11-23.md). No reference-project
assets, new 3D model, generated imagery, or third-party code were introduced.

Actual reference code was inspected read-only: Nisayon `ec909e81` supplied the
principle of a persistent stage with source-bound readings; avoid its paged deck.
Reiyah Console `1ca96a94` supplied latest-request commitment and retained context;
avoid treating its Console structure as a template. Sentinel `2de873bd` supplied
traceable frame/reading identity; avoid copying gauges or interpolated telemetry
when CARTAN has no such trace. This was local implementation inspection, not a
new live-browser review. Details: [decision record](ADR-UI-011-steady-workspace.md).
# Mobile input refinement — UI 013

The eight URLs, panel states and authored scientific content remain as mapped
below. One shared Pointer Events controller owns transient input only:

| Input state/action | Result |
| --- | --- |
| Primary down on object | Capture stable viewport; retain starting view and visible hit |
| Movement below radial threshold | Remain a tap candidate |
| Drag in either axis | One preview per frame; no history entry or physics change |
| Drag release | Commit URL viewing angles once, replacing current view entry |
| Valid tap on a visible part | Existing selection path; another tap opens part reading |
| Second contact/cancel/capture loss/resize/exit | Discard preview, release capture, preserve committed view |
| Native View direction button | Same URL camera update, without dragging |
| Done/Escape | Close nonmodal View strip; keep camera/layout/selection |

Touch permits a bounded visible-geometry contact allowance; named part buttons
are the alternative. The enhanced stage requests native pinch zoom, while
reading surfaces scroll normally. Small-screen View controls use the annotation
space rather than covering the drawing. Browser/device verification remains open;
see [the mobile release record](../qa/RELEASE-MOBILE-2026-11-23.md).

