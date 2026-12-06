# UI 011 — steady stage, contextual inspection

23 November 2026. Daniel requests a refinement of the existing implementation,
locally only. No publication, hosting change, Engine edit or contract update.
He explicitly accepts code-level verification while browser access is unavailable
and asks for the finished local preview to be opened for his review.

## Inspected cause and baseline

UI 010 is retained in `/private/tmp/cartan-production-20261123`. Current source is
uncommitted on `ui/visual-laboratory`, base `dcc8d8e`; preserve all existing work.
The source has three conflicting reading-position mechanisms: narrow/short CSS
stacks the scene above the article; `showState` scrolls to that article heading;
history stores/restores document offsets while native scroll restoration is still
automatic. Initial direct entry does not normalize an inherited document offset.
The narrow heading-scroll and restoration paths can be reproduced with DOM event
instrumentation. Native direct-entry pixels cannot be observed with this bridge.

Fresh browser inventory again returns no surfaces, native-pipe startup failure
and browser-host unavailable. No screenshots are invented. The supplied earlier
screenshots are historical views, not current light-theme baseline captures.
Retain baseline bytes, source hashes and the failed/passing regression receipts.

## Decision before implementation

Use the existing semantic document, route parser, pinned adapter and optional
same-mesh renderer. Refine its interior into one grid with a destination heading,
bounded stage, reachable controls and eight-destination navigation. No body scroll
is needed for ordinary interior entry; long reading stays inside one inspector.
Allow ordinary overflow at extreme zoom/short viewports rather than clipping.
The approved opening DOM, images, film controller and media behavior stay fixed.

Keep a persistent module for spatial context. Each route gets its own concise
anchor: module, research question, observed report, pinned receipt, baseline
definitions, actual source links or the existing vision image. No new hardware,
telemetry, physical states or outcome claims. State inspection shows the exact
synthetic acknowledgement and authored partial/locked candidates; it explicitly
does not establish physically reachable states or electrical isolation.

The URL remains the only route/selection/panel authority. Represent an explicit
part selection separately from the default module overview; first selection shows
a fact, repeat selection opens details. Add a panel field independent of the
destination. Normalize legacy `detail=interface` and notes links. Back closes an
opened panel; direct panel links have a deterministic close to the same stage.
Queue newer navigation behind an already-requested history dismissal so rapid
input cannot commit an obsolete action. Preserve camera/layout/part on return.

Project a leader from a visible face of the selected schematic, using the actual
same-mesh projection and occlusion test. Use a line only when a readable label
fits outside the object footprint; otherwise show a compact annotation in the
reserved reading strip. Never connect through hidden geometry or claim CAD.
No label-following idle loop or new media. Renderer absence retains native part
selection and the same facts, with no fabricated spatial connection.

Move existing reading DOM into one native dialog, with placeholders for return;
do not duplicate IDs or build a separate touch/screen-reader interface. Keep
navigation and overlays distinct. Focus enters a heading, Escape closes only the
active panel, and return focus is restored to the actual trigger or selected part.
The dialog has an opaque reading surface. Optional optical treatment is confined
to its small frame, never the stage, video or text; forced colors, contrast,
reduced transparency, data-saving and unsupported filters retain solid material.
No new motion is necessary. The existing bounded camera motion stays optional.

## Reference inspection and alternatives

Read-only actual local implementations, same revisions as the prior review:
Nisayon Laboratory `ec909e81` (`App.tsx` part selection / persistent stage,
`research/GlassCard.tsx`, `ui/PhysicalInspector.tsx` source-bound readings);
Reiyah Console `1ca96a94` (`App.tsx` latest-request commit and persistent DOM);
Sentinel portfolio `2de873bd` (`SentinelDecisionArc.tsx` real-frame selection and
source-derived spoken values). Adopt explicit selection, retained context and
source access. Do not copy paged evidence decks, dashboards, gauges, cinematic
trace interpolation or perpetual motion. No sibling modification or asset copy.

[HTML history](https://html.spec.whatwg.org/multipage/nav-history-apis.html#dom-history-scroll-restoration)
provides manual restoration; one owner now restores document versus inspector
positions deliberately. [WAI dialog guidance](https://www.w3.org/WAI/ARIA/apg/patterns/dialog-modal/)
supports native modality, heading focus and a clear close/return path. The Filter
Effects TR fetch failed this turn; no fresh support claim is inferred. Use
feature detection and a solid baseline, not a required backdrop effect.

Reject scrolling the article into view as an entry fix, whole-page transitions,
duplicate mobile content, mandatory WebGL, new frameworks and unmeasured claims.
Serial builds/tests on the existing M1 Pro. Target <50 kB lazy scene code and no
new initial scene assets. Verify all eight destinations and route/panel state,
not only the laboratory. Report modelled layout separately from real rendering.
