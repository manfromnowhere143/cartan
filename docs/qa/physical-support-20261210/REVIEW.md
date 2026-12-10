# Physical support integration review

10 December 2026. Daniel authorized the physical-machine investigation, README
and diagram maintenance and normal publication to main. Source packet `408d2d4` (substantive result `895792a`, final figure label corrected)
follows the pre-computation derivation `d42a9af`; isolated integration starts from
published `be43c88`. ADR-014 and all previous research conclusions remain intact.

## Review and computation

The analytical exclusion is limited to the selected dry solid path and declared
service/envelope. The final comparator uses compact 20 mm local tubes and graphite.
The initial over-stiff 40 mm baseline and its 0.147 kg allowance remain explicit;
the final model gives no positive extra-overhead allowance. Complete fittings,
qualification and alternative mechanisms can change the architectural ranking.
No novelty, physical validation or whole-spacecraft winner is claimed.

The standard-library comparison checks independent thermal quadratures, nodal
heat conservation, nonuniform-area rejection, contact saturation, assembled beam
stiffness/reactions and complete-account algebra. Replaying it gives identical
outputs. These are numerical/analytical checks, not tests of real interfaces.
Primary-source methods, inaccessible records and exact PDF hashes are retained.

## Bounded presentation and publication review

Preserve all source packet bytes, earlier research, ADRs, contracts, UI and setup.
Update only README, research navigation/roadmap, session handoff and memory index;
add this uniquely named QA directory. Retain all existing diagrams, updating two
overviews and adding one physical-comparison diagram. Use existing Mermaid/Chrome
tools, sequential exports with 60-second limits and at most three layout passes;
50 MiB maximum new presentation artifacts. No installation, product build or site
deployment. Inspect all new/updated diagrams and scientific figures visually.

Before publication, check source preservation, existing-file differences, local
links, math syntax, deterministic replay, whitespace and human Git metadata.
Recheck current remote main before a normal forward push. After publication,
compare remote commit/tree/file bytes and inspect native GitHub math/diagrams.
The completed receipts below will identify the exact checked content and outcomes.

## Local outcomes

All 13 source artifacts match `408d2d4` byte-for-byte. Of 1009 earlier main
blobs, 1004 are unchanged; only the five declared navigation documents differ.
No prior file was deleted. All 389 reviewed local links resolve. The comparison
replayed in approximately 0.09 seconds with identical outputs; whitespace checks
pass. Exact counts and hashes are in [verification.json](verification.json).

All eleven README Mermaid sources are present: one added, two overview updates,
eight unchanged. Sequential SVG/PNG exports passed; all three changed diagram
images were visually inspected. The second export pass changed accessible
descriptions only. Geometry, the annotated graphite trade curve and all six
mathematical expressions were rendered locally and inspected. No observed
clipping or ambiguous plot annotation remains. Receipts: [diagrams](render-verification.json)
and [scientific figures/math](local-figures.json). Native GitHub verification follows
publication and is a separate check.

The architecture, setup and UI worktrees were inspected read-only. Their pending
work was not imported. Published ADRs, prior findings, contracts, UI and setup
files are byte-preserved by the main-tree audit. No frontend/runtime test suite
was rerun because those implementations did not change.
