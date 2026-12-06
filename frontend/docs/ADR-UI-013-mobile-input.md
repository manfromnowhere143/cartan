# UI 013 — direct touch belongs to the object

23 November 2026. Daniel reports that mobile engagement does not work like the
desktop experience. No specific handset/action has yet been supplied. Audit all
object input and the complete native-control path; preserve the approved opening.

The current controller abandons a vertically led drag and the viewport declares
`touch-action:pan-y`. That policy came from the earlier scrolling page and conflicts
with the fixed workspace. Capture begins only after a horizontal movement, a
second contact can replace the first, and picking requires a pixel-perfect hit.
Earlier narrow DOM tests changed window dimensions but left scene dimensions at
jsdom's zero, invoking the 960×720 fallback. They did not validate mobile picking.

Decision, before implementation:

- Keep one Pointer Events path for touch, pen and mouse, and one URL state owner.
  Capture the stable viewport on down, before regenerated SVG children can lose
  their implicit capture. A small radial threshold distinguishes taps and drags.
  One finger or pointer can rotate both axes. Commit the final view once, not on
  every event. Render at most once per animation frame during a drag, with no
  inertia or idle animation. Reduced motion still permits direct manipulation.
- Only the enhanced object region requests `touch-action:pinch-zoom`. Native page
  zoom remains the browser's job; reading surfaces retain normal scrolling.
  Unsupported CSS falls back to ordinary browser gestures and native controls.
  A second touch anywhere, cancellation, capture loss, resize or route change
  abandons the preview without selecting a part or committing an accidental view.
- Exact visible hits win. Touch may use a bounded 12 CSS px contact allowance
  around visible geometry; empty space and hidden parts must not become targets.
  The four named part buttons remain the reliable alternative to small geometry.
  Add native direction controls for rotation without dragging, in the View strip,
  never on top of the object. No custom pinch, double-tap timing or hover gate.
- Keep controls in normal flow. Compact the interior heading on phones and keep
  View controls arranged in explicit rows; retain all eight destination links,
  44 px control targets, ordinary overflow at short heights/zoom, high contrast,
  stable selection and the existing non-modal View behavior. No hero CSS changes.
- No dependencies, new geometry, physical claims, evidence changes or assets.
  The same SVG/WebGL projection and explanatory labels remain authoritative.

Rejected: a separate mobile scene, touchstart/click duplication, disabling browser
zoom, inertial spinning, fake telemetry, and enlarging the hardware itself to
make its unverified geometry look more convincing.

Primary implementation references checked on 23 November:
[Pointer Events 3](https://www.w3.org/TR/pointerevents3/) for capture/cancellation;
[WHATWG Compatibility](https://compat.spec.whatwg.org/#touch-action) for
`pinch-zoom`; [WebKit Safari 13](https://webkit.org/blog/9674/new-webkit-features-in-safari-13/)
and [Chromium](https://developer.chrome.com/blog/pointer-events) for their shared
Pointer Events model; [WCAG dragging alternatives](https://www.w3.org/WAI/WCAG22/Understanding/dragging-movements.html)
and [target size](https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html).
These sources establish API semantics, not validation on Daniel's phone.

Falsify with vertical/diagonal input, jitter, two contacts, lost capture, terminal
movement without a move event, rapid reselection, orientation change, hit tests
at explicitly modelled small scene sizes, touch-only complete research flow,
Back/Forward, no-GPU/reduced-motion, and route/package/contract regressions.
The native browser bridge failed again. Retain code/DOM results honestly; do not
describe mocked dimensions as phone screenshots, pinch behavior or device speed.
