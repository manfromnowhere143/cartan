# Publication and UI source recovery — 6 December 2026

Owner: research/integration, `research/architecture`. Starting public head
`4dacd8be69ce7ad1a9abba0ee1af8926f4fbaaa9`. Daniel authorized GitHub/main updates,
professional README/diagram revision and completed UI reconciliation, while
explicitly deferring production UI publication to himself.

Research is retained in `c380966`: source audit, successor ADR-006/007, REA-1 D2
admission review and RCA-1. Earlier backend, evidence and frozen v1 remain intact.
RCA-1 passes twelve tests and reproduces its retained output. Retention remains
baseline-sufficient within SYN-RC-1 and parked pending applicable physical data.
No physical four-arm experiment, hardware advantage or customer is established.

UI owner snapshot `bfd3c5c` is merged at `b37915b`. A read-only production check
found a newer December 1 deployment missing from both worktrees. Source recovery
`1b70e39` reproduces eight pages and all 43 public files checked. Original
authoring provenance was unavailable. The subsequent Escape fix removes a stale
reference to the removed film dialog. That fix remains deliberately undeployed.
See [UI 014](../../frontend/docs/ADR-UI-014-production-source-recovery.md) and
the [integration review](../../docs/qa/publication-20261206/REVIEW.md).

Checks: 59 core tests; 70 distinct DOM tests verified across the corrected full
run and targeted rerun; 633 package assertions; 23 local Chrome checks; twelve
RCA-1 tests, seven retention controls, sixteen contract negative controls. README
diagrams 2 and 4 updated, 1 and 3 preserved; all four rendered. No physical, AT,
native handset or flight acceptance follows. Exact receipts and failure history
are retained with the review.

Protected state: all 484 inventoried UI-owner files and 24 setup-owner files
unchanged. The pre-existing research `config/environment.json` pin edit remains
uncommitted and excluded; setup retains authority. No global setting, launcher,
new model session, outreach, hardware action or hosting deployment was performed.

Next research action: obtain one accepted change dossier with current revision,
actual decision requirements, ordinary workflow, independent metrology and an
applicable calibration relationship. Continue from the RCA-1 packet; do not build
a new observer merely because the current physical inputs are unavailable.

Next UI action: Daniel can review the undeployed Escape correction and reconcile
the owner lane from main before a separately requested release. Public GitHub
and unchanged-production readback are recorded in the publication receipt.

Publication verified: `be5243d43811166a21d9018cea6fe4788f588a2e` contains the
reviewed content on GitHub main. A following receipt-only commit records exact
remote hashes and successful rendering of all four GitHub Mermaid diagrams.
Post-push Vercel inspection confirms the production deployment and public app
bytes remain unchanged. Resolve current Git refs rather than treating the content
commit as the later receipt commit.
