# UI checkpoint — corrected steady workspace in production

Superseded for current release/preview by [UI 013](ui-20261123-mobile-production.md).
The deployment and findings below remain retained.

23 November 2026, UI lane `ui/visual-laboratory`, base `dcc8d8e`. Daniel explicitly
approved production, then supplied a screenshot reporting View's modal covering
the object. Corrected before upload: View uses the normal controls row with no
backdrop; Done/Escape retains camera/layout, and direct URLs/history work.
This supersedes UI 011's local-only status and its camera-modal decision.

Live https://cartan.danielwahnich.dev/. Existing project
`prj_yxSRyqClUe89HnLu7H2oQ39TPV5I`; new deployment
`dpl_8dezgqarduVj2TFKVwPio7hpbA3b` at
`https://cartan-fbgzvkscc-daniels-projects-ca65133a.vercel.app`.
Rollback `dpl_D3MPn2yBqaVwxfnfvxY4iduWgxQy` / `cartan-n6ji354k1` retained.
Package `/private/tmp/cartan-production-20261123-ui012`, 41 files / 29,559,765 bytes.
Local preview 4182 is identical, owned exec session 20838.

114 automated tests (54 core, 60 DOM), 598 package assertions, 16 negative controls,
34 preservation checks, 203 staged HTTP and 320 public unauthenticated HTTPS
checks pass. Public readback: 2026-11-23T13:57:21.476988+00:00. Exact View URL
regression fails on retained UI 011 and passes on correction. User screenshot
observed; no fresh native browser/phone/zoom/AT/performance acceptance claim.

Read `frontend/qa/RELEASE-STEADY-2026-11-23.md`, UI 012 ADR, and receipts under
`frontend/qa/steady-production-2026-11-23/`. Preserve uncommitted changes.
No Git push, engine/contract/geometry/media change, DNS edit or global settings
change. Setup file retains SHA f14595ffd2f9fb435094f780dbbb9b2625c6ad47eface83ce3d838f70a6d647b.
CLI-created temporary environment file was deleted unread before upload.
Next: user review of the corrected live workspace; native device/AT/performance
checks when browser access returns. Do not imply automated DOM/HTTP checks are
those observations.
