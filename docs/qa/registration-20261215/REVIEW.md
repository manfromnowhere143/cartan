# Registration study review

15 December 2026 · Research architecture · [Reviewed revision](https://github.com/manfromnowhere143/cartan/commit/310dfa4503c8517d54f0ee85b97905691b511e42)

## Reproduction and checks

[ADR-015](../../../research/decisions/ADR-015.md) and the original
[specification](../../../research/successor/image-registration/SPEC.md)
were committed at `124e0f4` before calculation. The first result prompted the
[wall comparison](../../../research/successor/image-registration/SECTION-TRADE.md)
at `92ffde0`. All fixed-wall fields match the first calculation. The engine
and result are at `4cfe2f5`. The later [calibration decision](../../../research/successor/image-registration/REFERENCE.md)
at `350213c` precedes its implementation at `d334520`. These extensions are
exploratory. They use no measured inputs.

On Python 3.14.2 the [documented replay](../../../research/successor/image-registration/README.md#reproduce-from-the-repository-root)
matched the result and the SVG byte for byte. An optimized Python replay also
matched. In an empty temporary directory containing only the previous study's
[compare.py](../../../research/foundations/physical-support/compare.py),
running that program reproduced its `results.json`, `verification.json` and
`overhead.svg` exactly. No prior study file changed.

| Check | Observed result |
|---|---|
| New mechanics and section suite | 16 passed, including free-end stiffness inversion, signed loads, prior masses, handling limits, thermal fit, reversals and 101 mass points for each of two graphite cases |
| New reference suite | 6 passed, including independent quadratic reconstruction at 30 ordered pairs of positions × 16 input corners, a shared bias, loss of a reference, a single-point intersection, conflicting inputs and withholding the target |
| Earlier backend suites | 12 abstract, 12 certificate, 11 interface and 11 observation tests passed |
| Source hygiene | Ruff lint and format checks passed for all seven registration files and the plot generator. The six-commit publication range passed identity, message, diff and redacted Gitleaks checks |
| Isolated integration | Replayed both outputs and the 22 focused tests. Checked 339 relative links across the research packet, navigation and continuation instructions. No unresolved links in that set |

Run `python3 -B -m unittest discover -s backend` for the 34 discoverable cases,
including the 22 new tests. The other three suites use their own import roots.
Follow the [certificate](../../../backend/certificates/README.md),
[interface](../../../backend/interface_evidence/README.md) and
[observation](../../../backend/observation_model/README.md) instructions.
The total is **68 distinct tests**, excluding reruns. Calculations and suites
ran sequentially with a 30-second timeout per process. Observed times were
below one second per process and peak reported RSS below 28 MiB. These
measurements exclude Git, rendering and network verification.

## Presentation and publication

[The diagram source](progression.mmd) matches the root README. Mermaid CLI
11.4.2 rendered the [SVG](progression.svg) and [PNG](progression.png).
The first local draft was excessively tall. The published version groups the
three questions and retains a link to the [earlier sequence](../physical-support-20261210/progression.svg).
The [scientific chart](../../../research/successor/image-registration/crossover.svg)
is generated directly from the numerical result.

[GitHub readback](readback.json) verified the tree and all 1,291 files,
modes and object identifiers, plus eight anonymous raw downloads.
[Chrome](render-checks.json) found twelve rendered diagrams with titles
and descriptions and six rendered equations without reported math errors.
An initial screenshot landed above the diagram as earlier frames loaded.
After layout stabilized, the [mission diagram](github-progression.png)
and [comparison chart](github-crossover.png) were inspected in GitHub.
The [previous deployment review](../observatory-20261215/REVIEW.md) still
applies. No frontend, contract, setup or deployment change accompanied
this study. These checks establish reproducibility and presentation.
Physical performance, availability and mission advantage remain unmeasured.
