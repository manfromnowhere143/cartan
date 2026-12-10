# ADR-011 research and presentation review

10 December 2026. The README retains the founding mission and earlier scientific
depth, adds the ADR-011/ECA-3 conditional physical decision, and points to the next
joint design envelope. No UI or frozen contract adapter is introduced.

One Mermaid diagram is added: a choice of first upgrades does not guarantee
cumulative growth. The research-path and progression diagrams now include ECA-3
and ADR-011. Four earlier diagram sources remain byte-identical, including the
interface/retention findings. All three changed diagrams render with the existing
Mermaid CLI 11.4.2/Chrome and were visually inspected: labels, branches and status
distinctions are readable, with no clipping observed. Each has an accessible title
and description and linked SVG/PNG exports. The README now contains seven diagrams.

The [render log](render-runs.json) records actual execution. The
[verification receipt](verification.json) checks source/export matching, local
links, preimplementation records, replay and preservation. Scientific checks and
their limitations are retained in [ECA-3](../../../research/successor/eca3/README.md).
No physical validation, external reviewer or NASA compliance assessment is implied.

Publication readback will be added only after the reviewed candidate is pushed.
Local rendering is not itself a check of GitHub's native Mermaid renderer.

The reviewed content is now on GitHub main at
`0cd4f256ce256cbd27c1510fd1b82a5eb89a89f9`. The
[remote readback](publication-readback.json) verifies the complete 830-blob tree
and four independently fetched critical files. The
[native browser check](github-browser.json) verifies all seven diagrams with no
parser error and with accessible titles/descriptions. The
[README screenshot](github-readme.png) was visually inspected. The receipt-only
follow-up leaves README, diagram sources and scientific results unchanged.

[Read-only deployment inspection](deployment-observation.json) finds a separate
production release created at 11:00:05 UTC, before this research push. Its source
and owner are not established here. This session preserves it and makes no site
deployment or rollback; the older publication receipt's deployment ID is historical.
