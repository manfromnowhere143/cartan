# UI 014 — recover the deployed source without redeploying

6 December 2026. Integration decision, before source recovery. Daniel requested
that GitHub/main include completed UI work and explicitly prohibited production
publication. The UI owner checkout remains unchanged.

The UI 013 snapshot is preserved at `bfd3c5c` and merged at `b37915b`.
Its rebuilt 42-file package and routing configuration match the owner's retained
manifest exactly. Fresh checks pass: 59 core tests and 617 package assertions.
However, read-only Vercel inspection identifies a newer production deployment,
created 1 December, `dpl_CJfn7gzB66qGXzfB2f1dBiNoPncV`. Public source readback
shows a revised opening, laboratory styling, an exposed exploded-view control,
updated copy and different WebGL shading. The original authoring checkout and
its review record were not found in either approved lane.

## Decision and boundaries

Recover public JavaScript and CSS byte-for-byte. Reconstruct the editable HTML
from the served home page by removing only the existing builder's prerender
transformations. Add the two served stylesheets to the package allowlist. Compare
all eight rebuilt pages and recovered modules against their public bytes; record
any mismatch rather than describing reconstruction as original source provenance.
Keep the earlier snapshot, source history, QA and media. Do not infer new geometry,
research evidence, original tests or physical acceptance from deployed styling.

Update regression assertions only where the deployed design has intentionally
changed its contract, such as icon dimensions and the removed film dialog. Keep
behavioral checks for navigation, input, focus, uncertainty labels and fixture
identity. Run a bounded serial package/core/DOM check and local Chrome inspection.
Use a temporary QA dependency directory; add no application dependency or service.

Alternative: publish only UI 013. Rejected because it would omit the user's live
design. Alternative: copy the generated site as a second runtime. Rejected because
it would create competing sources and prevent normal route generation. If exact
reproduction fails, retain the readback and identify the unrecovered portion.

No deployment, promotion, hosting configuration change or UI redesign is part of
this decision. Read-only inspection found no Vercel Git link, Git deployments
disabled, and no GitHub Actions workflows or repository webhooks. Verify the
production deployment identity again after GitHub publication.

## Bounded correction after exact recovery

Regression checks found that the deployed Escape handler still accesses the
removed film dialog variable. This raises `ReferenceError` and prevents normal
workspace/panel return. Preserve the recovered source in its own commit, then
remove that obsolete guard. Existing Escape, rapid reselection and View tests
exercise the failure and correction. This is a repository-only fix, deliberately
absent from production. The live refinement's changed explanatory wording also
requires one updated text assertion; no evidence content is changed.
