# Generations research and diagram review

10 December 2026. Documentation and analytical-design change under ADR-012.
No new simulator, empirical result, numerical reproduction or physical test.

## Scientific scope review

- Demand/delivery inequality: necessary only for the stated jointly attainable
  demand step/rate and immediate-service requirement; not sufficient for coupled
  spacecraft physics. Finite headroom cannot cover unbounded positive growth delay.
- Interruption bound: integrates conservation. Aggregate energy is necessary;
  local gradients can fail first. Universal failure, a counterexample to a guarantee,
  and failure of a conservative sufficient check remain different conclusions.
- Overlap construction: sufficient only with the listed physical, observation,
  recovery and terminal conditions. One causal rule must apply across compatible
  histories. Finite induction requires renewed hypotheses at every generation.
- Fixed-bridge limit: derived from its capacity and established-load growth.
  Ideal graph-flow sufficiency is explicitly restricted; it is not exported to
  coupled electrical/thermal dynamics. Remaining permanent dependencies are named.
- Lifecycle boundary: signs follow from evolution cost minus comparator cost.
  The integer strict-payback threshold excludes equality; the discounted limit
  follows from the geometric series. No cost or scenario probability is invented.
- Conductance interval: monotonic ratio bounds require positive, resolved heat
  flow and temperature difference. Actual path heat excludes unaccounted storage
  and parasitic loss. Worst-load failure does not imply failure at every lower load.

This is author/session review, not independent aerospace review, a formal proof
assistant result or empirical model validation. Source read scopes and access limits
remain in [the source ledger](../../../research/successor/generations/sources.md).
No unit-specific feasible parameter box, cost winner or build release is claimed.

## Presentation and preservation

The README retains its mission, earlier research, numerical/null results, UI and
operation sections. It adds the generational design and four deliverable links.
Six previous Mermaid sources remain exact. One new proposed-renewal diagram and
one revised progression diagram bring the README total to eight.

Both changed diagrams were rendered sequentially with existing Mermaid CLI 11.4.2
and Chrome to SVG and PNG, with a 40-second limit per call. All four renders exited
successfully. Both PNGs were visually inspected: text, branches, return loop,
direction, outcome distinctions and diagram boundaries remain legible without
clipping. SVGs contain accessible titles/descriptions. Sources, render timings
and preservation/link checks are retained beside this review.

The entry-file hash comparison covers 834 files. Only the five intended README/
navigation files differ. Earlier research and outputs, UI, contract v1 and setup's
pending configuration remain exact. The preexisting environment change is excluded
from publication. `git diff --check` passes. Unchanged executable studies are not
rerun merely to create a test count for a documentation phase.

Publication readback will be appended after the authorized remote write. No new
website deployment is part of this change.

## Remote readback

GitHub main published `2574a633551eb48db589c3b0536ebcbebd3c0905`. The complete
851-blob tree matches, and seven selected raw documents match byte-for-byte.
[The receipt](publication-readback.json) records hashes and scope. Anonymous Chrome
loaded all eight native Mermaid frames with accessible title/description and no
parser errors; [the browser record](github-browser.json) identifies the immutable
content URL. The retained README screenshot was visually inspected after correcting
its viewport from the repository listing to the actual README. These checks cover
GitHub presentation and delivery, not spacecraft performance or the production site.
