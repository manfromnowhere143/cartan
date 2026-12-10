# Inverse renewal integration review

10 December 2026. Integrates research source `5a9d2dc` into the isolated candidate
based on published `3a57efa`. Daniel authorized continuation toward inverse physical
architecture synthesis and normal reviewed publication. This phase does not establish
a minimum physical intervention or novel general theorem; these limits are prominent
in the packet and README. The architecture lane's ADR-014 and pending work remain
separate.

## Review scope and bounds

Preserve all scientific source content; nine additions remain byte-identical.
The new RESULT.md and previous renewal-boundaries RESULT.md receive only math
presentation corrections: fenced math preserves literal LaTeX, and six equation
labels move outside the new result's math blocks. Equations and findings are
unchanged. Preserve earlier findings,
ADRs, contracts, setup and UI. Update README, research navigation/roadmap, handoff and
memory index. Add one explanatory diagram and update two overview diagrams; retain
seven previous Mermaid source blocks and all historical exports. New SVG/PNG source
triples must match README and carry accessible titles/descriptions.

Use the existing Mermaid CLI and isolated anonymous Chrome: one renderer at a time,
at most 60 seconds per export, three passes and 50 MiB new presentation artifacts.
No dependency installation, product build, physical operation or site deployment.
Replay the exact checker, verify preserved files/links/whitespace and human commit
metadata. Check current remote main before a normal push, then compare published
commit/tree/content and inspect GitHub's native README/diagram rendering.

## Local outcomes

The exact checker replayed in 0.034 seconds with byte-identical results. The source
packet's separate two-run receipt records approximately 18.1 MB peak child RSS.
All ten source additions are preserved, with only the documented math presentation
changed in RESULT.md. Of 949 earlier main blobs, 943 remain unchanged; five navigation
documents and the earlier result's display delimiters are the only existing-file
changes. No previous file is deleted. All 367 local links in the reviewed Markdown
set resolve. Staged and working whitespace checks pass. Exact scopes and hashes
are in [verification.json](verification.json).

README has ten Mermaid diagrams: one new, two updated and seven source-identical
retained diagrams. All six sequential exports succeeded in one layout pass. All
three PNGs were visually inspected: readable labels, no observed clipping or edges
crossing nodes. Sources match README and SVGs contain accessible title/description
metadata. [Render receipt](render-verification.json) retains timings and hashes.

The initial GitHub Markdown API check demonstrated that the original display
delimiters rendered as plain brackets. Dollar delimiters produced eight math
elements in the new result and three in the previous result. That parser check
was insufficient: native Chrome inspection caught stacked equation labels, lost
matrix row separators and missing set braces. The failed visual observations and
screenshots remain in [the first browser receipt](github-browser.json) and
[the intermediate math check](math-native-recheck.json).

Fenced math and ordinary-text equation labels correct those defects. The
[final native check](math-native-final.json) verifies all eleven MathML expressions,
the two matrix shapes and the set braces. All ten final screenshots were inspected;
together they show all eleven expressions without the observed defects. The
[preservation audit](final-preservation.json) compares all prose and mathematical
tokens after the explicitly declared presentation normalization. No mathematical
finding changed. The earlier API receipt is retained as a limited intermediate
check, not final visual evidence.

## Verified publication

The source was merged into public main as
[`0395046`](https://github.com/manfromnowhere143/cartan/commit/03950462b2938ebb96e252ab3960768c0b0c8d78).
Two small presentation corrections culminate in
[`7fc9a4e`](https://github.com/manfromnowhere143/cartan/commit/7fc9a4e1e533f5d1a7bc652a7b2eac8bab833ef0).
[Remote readback](publication-readback.json) compares the complete published Git
tree and selected downloaded file bytes with the local content commit.

Anonymous GitHub inspection found all ten native Mermaid diagrams with accessible
titles/descriptions and no parser error. The README opening and all overlapping
sections of the three changed diagrams were visually inspected. Seven retained
diagrams received DOM and unchanged-source checks, not a new complete visual audit.
README is byte-identical across both math corrections, so the diagram captures at
the merge commit remain applicable. No deployed website was changed.

The isolated architecture checkout remains at `38829c3` with its setup-owned
configuration edit untouched. Human commit identity and normal forward publication
were preserved. These checks establish computational reproduction, presentation
and delivery; they do not establish physical validity, novelty or a minimum-cost
architecture.
