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

At the prepublication check, all 13 source artifacts matched `408d2d4` byte-for-byte. Of 1009 earlier main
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

## Native rendering correction and verified publication

The reviewed packet/navigation was published as
[`fad19fa`](https://github.com/manfromnowhere143/cartan/commit/fad19fafe5e322f95181ae88e4c0a489bbfb6acf).
The initial native review found all eleven Mermaid diagrams with accessible
titles/descriptions and no parser errors. The README opening and overlapping
captures covering all three new/updated diagrams were visually inspected and
passed. Eight unchanged diagrams received source/DOM checks, not a new complete
visual audit. GitHub wraps labels differently from the local renderer; both
readable versions are retained.

Native inspection caught a math failure missed by both local KaTeX and a simple
math-element count: the last expression was truncated at a literal `<M_D`.
The initial [browser receipt](github-browser.json) and images retain that failure.
[`7c275b4`](https://github.com/manfromnowhere143/cartan/commit/7c275b4f46f36b3fcdc461acc78e59f8f8ee9c10)
replaces only the two less-than spellings in that expression with `\lt`.
[Normalization verification](math-presentation-correction.json) confirms unchanged
prose and mathematical meaning. Twelve source artifacts remain byte-identical;
RESULT.md has only this documented presentation correction.

The [final native math check](math-native-final.json) confirms all six complete
expressions, including both inequalities and the equivalence operator. The final
screenshot was visually inspected. Earlier captures show the unchanged other
expressions; no clipped or missing expression remains in the reviewed viewport.
README and diagrams are byte-identical across the correction, so their captures
remain applicable.

[Remote readback](publication-readback.json) confirms main at the corrected content
commit, all 1038 blob paths/modes/hashes equal to the local Git tree, and five
anonymous raw-file downloads equal byte-for-byte. The initial receipt is also
retained. A following receipt commit adds this completed review, screenshots and
continuity records. No scientific result, frontend, setup file or other lane's
working files changes in that receipt. These checks establish computation,
presentation and delivery, not physical validity or originality.
