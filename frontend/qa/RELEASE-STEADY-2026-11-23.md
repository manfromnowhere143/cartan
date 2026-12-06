# CARTAN UI 012 — corrected workspace production release

Historical release; succeeded by [UI 013 mobile correction](RELEASE-MOBILE-2026-11-23.md).
The deployment below is retained for rollback.

**Live: https://cartan.danielwahnich.dev/**. Daniel explicitly approved deploying
the reviewed refinement. During release preparation he supplied a localhost
screenshot showing View's camera card covering the hardware and requested a fix.
That correction was completed before any deployment was submitted.

View now exchanges the part-selector row for compact camera/diagram controls
below the object and above destination navigation. It has no modal, backdrop or
floating card. The stage and navigation remain usable. Done/Escape retains the
chosen camera, layout and rendering mode; Back/Forward and direct `panel=view`
URLs remain supported. Part, interface and evidence reading retain their shared
inspector. The contract link now belongs with part reading. See
[UI 012 decision](../docs/ADR-UI-012-visible-view-controls.md) and
[the exact correction diff](steady-production-2026-11-23/view-correction.patch).

## Identity and release

- Existing project `cartan`, `prj_yxSRyqClUe89HnLu7H2oQ39TPV5I`, scope
  `daniels-projects-ca65133a`; no project or domain creation, DNS change or Git push.
- Deployment `dpl_8dezgqarduVj2TFKVwPio7hpbA3b`,
  `https://cartan-fbgzvkscc-daniels-projects-ca65133a.vercel.app`.
- Exact prebuilt package `/private/tmp/cartan-production-20261123-ui012`:
  41 public files, 29,559,765 bytes. Source remains the uncommitted UI worktree
  on `ui/visual-laboratory`, base `dcc8d8e`.
- Rollback deployment retained:
  `dpl_D3MPn2yBqaVwxfnfvxY4iduWgxQy`,
  `https://cartan-n6ji354k1-daniels-projects-ca65133a.vercel.app`.
- Local preview 4182 serves the same corrected package, owned server session
  20838. The screenshot's exact selected View URL was opened through macOS.

Followed the existing prebuilt release procedure: inspect the current project
and live deployment; verify the isolated package; stage with production targeting
and domain assignment skipped; verify the deployed bytes; promote that exact
deployment; read back the canonical domain and verify ordinary public HTTPS.
Vercel CLI 50.1.3's link step wrote a temporary `.env.local` in the earlier
candidate directory. It was deleted without reading; only the verified three-field
project identity was copied into the corrected package. No environment file,
credential, private research, QA or source-control metadata was published.

## Verification

| Check | Result |
| --- | --- |
| Core tests | 54 passed |
| Actual application handlers in DOM models | 60 passed, including four new View-control cases |
| Screenshot URL regression | Fails on retained UI 011 because View opens a modal; passes on UI 012 |
| Package | 598 assertions passed; eight static routes, canonicals, native links, no-JS content and real 404 configuration |
| Pinned contract | Valid, all 16 negative controls rejected; no scientific validation implied |
| Preservation against reviewed UI 011 | 34 byte checks passed, including opening DOM/media integration, geometry, adapters, fixture, assets and unrelated setup change |
| Staged artifact | 203 authenticated HTTP assertions passed before promotion |
| Canonical production | 320 unauthenticated HTTPS assertions passed at 2026-11-23T13:57:21.476988+00:00 |
| Production identity | Canonical-domain inspection resolves to the new READY deployment |

Public checks cover exact release-file hashes, six state/tracking query URLs,
unique canonical metadata, indexing/security/cache headers, slash/index aliases,
true 404s for unknown/private paths, HTTPS redirect and three exact video ranges.
SEO content and sitemap scope are retained; no ranking or indexing claim.
No Search Console reauthentication or submission was attempted in this release.

The first new test file had a missing brace. That test-authoring error is retained
as `view-test-syntax-error.tap`; it was corrected before the actual before/after
regression was run against the immutable UI 011 package and corrected source.
Adding the contract link to part reading also required the fallback Tab test to
use the new final focusable link. All final suites passed.

Receipts, source hashes, manifests, before/after regression, user-screenshot
provenance, staged/public readback and rollback identity are in
[steady-production-2026-11-23](steady-production-2026-11-23/).
Earlier UI 011 architecture and local results are retained in
[its review](REVIEW-STEADY-2026-11-23.md).

The supplied screenshot is actual user-provided desktop evidence of the original
occlusion. No independently operated after screenshot, native phone/zoom/VoiceOver,
GPU or browser/field performance test is claimed. Browser access remained
unavailable; Daniel explicitly accepted code verification. The corrected DOM
structure and CSS put the view controls in normal grid flow, outside the scene
and native dialog. Existing research limitations, concept labels and synthetic
fixture boundaries remain unchanged. No engine or setup configuration was edited.
