# UI checkpoint — mobile input correction in production

23 November 2026. UI lane, `ui/visual-laboratory`, base `dcc8d8e`; source remains
uncommitted. Daniel's mobile interaction complaint steered the continuing,
explicitly authorized production refinement. No particular phone/action was
supplied in reply to the optional clarification. The browser bridge again failed.

UI 013 fixes vertical-drag abandonment from the old scrolling layout, delayed
capture, secondary-touch takeover and displaced-release selection. One Pointer
Events controller captures the persistent viewport on down, uses a radial tap
threshold, coalesces previews, commits final angles once and rolls back cancelled
input. Touch allowance is bounded to nearby visible faces. Four native direction
controls make dragging optional; phone View controls use annotation space, with
no covering card. Valid object taps explicitly set the inspector's focus return.
Pinch zoom is permitted by CSS; native operation remains untested.

Live https://cartan.danielwahnich.dev/. Existing project
`prj_yxSRyqClUe89HnLu7H2oQ39TPV5I`, deployment
`dpl_A5gNp9ev6Febby2cQDN26cuBzSbp`,
`https://cartan-qd9rdz5ir-daniels-projects-ca65133a.vercel.app`.
Public readback 2026-11-23T14:15:34.440601+00:00; canonical deployment independently
confirmed READY. Rollback UI 012: `dpl_8dezgqarduVj2TFKVwPio7hpbA3b` /
`https://cartan-fbgzvkscc-daniels-projects-ca65133a.vercel.app`.

Package `/private/tmp/cartan-production-20261123-ui013`, 42 public files,
29,574,808 bytes. Preview 4182 serves that exact package, owned server session
62399. Opened local View URL with macOS for Daniel; no browser observation claimed.

127 tests (57 core, 70 DOM), 617 package assertions, 16 rejected negative controls,
35 preservation checks, 208 staged and 326 public HTTP checks pass. Six targeted
tests reproduced failures before the correction. Explicit scene dimensions now
exercise mobile picking rather than jsdom's old desktop-size fallback. Raw
package growth 15,043 bytes, changed entry files +2,705 bytes. No new hero scene
load, dependencies or idle loop. No actual native touch/pinch, phone layout,
screenshots, VoiceOver, contrast/zoom inspection or browser/field performance test.

Read `frontend/docs/ADR-UI-013-mobile-input.md`,
`frontend/qa/RELEASE-MOBILE-2026-11-23.md` and `frontend/qa/mobile-2026-11-23/`.
An accidental unlinked Vercel command created a temporary project after a
relative-path preflight failed; interrupted, temporary project/deployments removed,
absence verified, canonical UI 012 independently confirmed unchanged, then correct
project linked/verified and released. Complete incident receipt retained. Always
inspect/assert package project identity in a separate successful step before
deployment; never let a failed shell preflight fall through to Vercel auto-link.

No engine, fixture, geometry, media, DNS or global setup changes; no Git push.
Unrelated setup SHA remains
`f14595ffd2f9fb435094f780dbbb9b2625c6ad47eface83ce3d838f70a6d647b`.
Next: user mobile review and actual device/AT/performance checks when available.
Preserve all pending work and the scientific/physical limitations.
