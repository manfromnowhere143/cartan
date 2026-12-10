# Foundations integration review — 10 December 2026

Daniel authorized integrating the independent foundations result into public
`main`, with README and diagrams updated to the same evidence standard as prior
sessions. The isolated candidate starts at published `38829c3` and merges research
source `692df87`. The architecture worktree's pending setup-owned configuration
is excluded. No existing worktree is switched, reset or stashed.

The content combines two independent constraints: ADR-014's usable support and
reference handover, and the foundations packet's deadline counterexample. It does
not introduce a new shared architecture decision, hardware choice or scientific
novelty claim. Current navigation preserves both lanes and earlier negative results.

## Review plan and bounds

- Preserve all original research bytes from `692df87` except the packet README's
  integration pointer. Preserve all earlier main files outside the explicit
  navigation/instruction list. Preserve the six unaffected Mermaid sources.
- Add the deadline counterexample diagram; update the architecture and research
  progression diagrams. Retain historical exports; create new linked SVG/PNG
  copies with matching sources, accessible titles and descriptions.
- Use the installed Mermaid CLI and Chrome, one renderer at a time, at most
  60 seconds per export and three diagrams/six exports per layout pass. Limit to
  three layout passes and 50 MiB new presentation artifacts. No installation,
  parallel build, new model session or production deployment.
- Replay the small foundations check and compare its retained result bytes.
  Verify links, source/export correspondence, preserved paths, full commit
  metadata and whitespace. No unrelated product rebuild is needed.
- Recheck current remote main immediately before a normal push. If it moved,
  integrate and inspect the new work before publication. Verify the published
  commit/tree, README and result bytes; inspect native GitHub diagram rendering
  in an isolated anonymous browser process.

## Local verification

The merged foundations checker exited 0 in 0.0386 seconds with 15,155,200 bytes
peak child RSS. Its result is byte-identical to the retained research output.
All nine original source-record files outside the packet README remain unchanged
from `692df87`; the README adds only an integration pointer.

The preservation check found 909 earlier main files unchanged and no deletion.
Only the seven declared navigation/instruction documents differ from `38829c3`.
All 343 local links in the reviewed document set resolve. Both staged and working
whitespace checks pass. See [verification.json](verification.json) for exact scopes,
hashes and the changed-path list.

README has nine Mermaid diagrams: one new, two updated and six unchanged sources.
Eight sequential exports succeeded across two layout passes. The first overview
layout placed a branch behind the timing node; the second routes the three
constraints into executable policies without that crossing. All three final PNGs
were visually inspected; no clipped labels or parser errors were observed. SVGs
have accessible titles/descriptions, and their `.mmd` sources match README blocks.
Historical exports remain intact. [Render receipts](render-verification.json)
identify final hashes and the superseded local layout.

## Publication verification

The merge was published to `main` as
[`b51a58b`](https://github.com/manfromnowhere143/cartan/commit/b51a58bef3f21d82d820490d4df099d850d33c2d).
Its parents retain both the prior main and independent foundations histories.
Remote readback confirms the commit and all 939 tree blobs; eight selected
published files match their local bytes, including README, the analytical result,
source ledger, retained computation, ADR-014 and the three diagram sources.
See [publication-readback.json](publication-readback.json).

An anonymous Chrome session received HTTP 200 for that pinned commit. All nine
native GitHub Mermaid frames rendered SVGs with titles/descriptions and no parser
errors. The README opening and all three changed diagrams were visually inspected
in eight retained screenshots; tall diagrams use overlapping viewport sections.
Labels and edges are visible. GitHub wraps text more narrowly than the local
renderer, and linked full-size exports remain available.

The first element screenshots were blank despite successful SVG DOM checks and
were rejected as visual evidence. Direct viewport capture through the Chrome
DevTools Protocol after instant scrolling produced the inspected screenshots.
[github-browser.json](github-browser.json) records this correction, frame metadata
and screenshot hashes. The other six diagram sources are unchanged and passed
DOM/parser and accessibility metadata checks; this is not a new visual inspection
of every historical diagram.

This receipt update changes only delivery records and the integration checkpoint.
Presentation and delivery verification do not establish physical validity.
