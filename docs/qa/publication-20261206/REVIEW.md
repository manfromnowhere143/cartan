# Repository integration — 6 December 2026

Daniel authorized updating GitHub/main, the README and diagrams, and reconciling
completed UI source. He explicitly deferred production UI publication. This review
covers research preservation, source recovery and one undeployed correction.

## What changed

- `c380966` retains the successor review, source audit, REA-1 D2 admission card,
  ADR-006/007 and RCA-1 analytical packet. Earlier evidence remains unchanged.
- `bfd3c5c` captures 234 pending UI files from owner base `dcc8d8e` without editing
  that checkout; `b37915b` merges them. The rebuilt UI 013 package matches the
  owner's manifest and routing configuration. Conflicts resolve to this newer
  owner snapshot; current research engineering documents were not overwritten.
  Duplicate `candidate-http` transport caches (142 files) are omitted; their
  manifests and release receipts remain. Raw recorded test/patch whitespace is
  preserved rather than altering evidence to satisfy a formatting check.
- `1b70e39` recovers the December 1 production refinement, discovered through
  read-only project inspection and public-file comparison. Eight generated pages,
  26 other non-media files and nine media assets match public bytes. The source
  HTML is reconstructed by inverting the existing builder. Original authoring
  provenance is unavailable. The standalone film returns 404 and is excluded
  from packaging; its original repository asset is preserved.
- The recovered Escape handler referenced the removed film dialog. Removing that
  stale guard fixes workspace return and panel dismissal. **This correction is
  intentionally not deployed.** The final package differs from the recovered
  public files only in `app.mjs` (13 bytes removed).
- The root README exposes the successor decision, completed analytical work,
  proposed four-arm comparison and physical evidence gate. Updated diagrams
  retain accessible Mermaid, SVG and PNG forms. Earlier findings and the two
  still-current scientific diagrams are preserved.

## Verification

[Machine-readable verification](verification.json) records scope and counts.

| Check | Result |
|---|---|
| RCA-1 | 12 tests pass; fresh output matches retained SHA-256 `753c519c…aff83`. |
| Retention | Fresh enumeration passes the distinct checker and all seven controls. |
| Frozen contract | Valid; 16 negative controls rejected. |
| Frontend core | 59 tests pass. |
| Current DOM behavior | 70 distinct tests verified: 69 passed in the full corrected run; one stale copy assertion was corrected and its eight-test suite rerun successfully. |
| Final static package | 43 files, 10,096,478 bytes; 633 assertions pass. |
| Local Chrome | 23 grouped checks pass at 1440, 390, 320 and 844 widths, including direct routes, Escape, exploded view, theme, synthetic inspection and no-JavaScript content. No uncaught exceptions. |
| Preservation | 133 research/contract/configuration files unchanged from task start; 484 UI-owner files and 24 setup-owner files unchanged. |

The current DOM checks target the existing inspector and new home links. The
eight-test aperture suite targets a retired implementation and is retained as
`frontend/qa/aperture-dom.historical.mjs`; its original runnable context is
`4dacd8b`. The prior film-focus checks now exercise the workspace inspector while
preserving touch, assistive activation and focus-return requirements. Icon checks
accept the deployed bounded sizes and preserve accessible names. No failed
runtime assertion was suppressed to preserve a pass count.

Initial runs are retained: 31 DOM failures included obsolete selectors and the
actual Escape error; one core assertion assumed every decorative icon was 16 px.
After correcting selectors and the runtime guard, only the changed copy assertion
remained. The first Chrome harness timed out waiting for network-idle during
looping video; the completed run uses DOM readiness and explicit state waits.
The original failed harness receipt remains in `browser-failure.json`.

DOM checks use jsdom 26.1.0 installed only in a temporary QA directory, with
lifecycle scripts disabled. Browser checks use isolated Chrome 158 under the
package CSP. Screenshots are actual local captures, not generated mockups. The
390 px opening and laboratory and 1440 px laboratory were visually inspected.
Native phone/pinch, assistive technology, full accessibility and representative
performance acceptance remain open. None of these checks validates spacecraft
physics or establishes a comparative research advantage.

## Publication boundary

`deployment-guard.json` records a null Vercel Git link and disabled Git deployment
creation. GitHub reports no repository webhooks and no Actions workflows. The
production deployment is `dpl_CJfn7gzB66qGXzfB2f1dBiNoPncV`, created 1 December.
Publication is a normal fast-forward push to the verified CARTAN remote. No
deployment, promotion, project-setting change, global configuration change or
new model session is performed. Post-push readback is retained separately.

The pre-existing `config/environment.json` pin edit remains local and excluded.
Setup owns its review. The UI lane remains dirty and unchanged; it must reconcile
against integrated history before any later release. Do not deploy that older
checkout on the assumption that it contains the recovered December refinement.

## Verified GitHub publication

Content commit `be5243d43811166a21d9018cea6fe4788f588a2e` is published on main.
[Remote readback](remote-readback.json) confirms exact README, RCA-1 result, ADR,
UI module/style and updated diagram bytes. Anonymous Chrome receives HTTP 200;
all four native GitHub Mermaid frames contain SVG without a parser error.
[Browser receipt](github-browser.json) and the actual README capture are retained.
A following documentation commit records these receipts without changing source.

Read-only post-push inspection confirms the same December 1 production deployment
and exact public `app.mjs` hash. The Escape correction remains undeployed. Local
main and research are synchronized with GitHub; setup's pending pin remains local.

GitHub About now describes the successor research direction and links to the
existing live laboratory. [Metadata readback](repository-metadata.json) confirms
the description, homepage, public visibility and main default branch. The README
capture is positioned at its stable introduction. The owned local preview server
was stopped after review; no pre-existing process was stopped.
