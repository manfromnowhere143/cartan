# Observatory source integration

15 December 2026 · CARTAN research integration

The production site and the public repository had diverged. GitHub main
was at `4fc3d17`. The closed UI branch at `926660b` extended it by 14 commits,
including the [December 12 source recovery](../../../memory/checkpoints/reviewer-path-20261212.md).
A fast-forward in an isolated worktree preserves each commit and the distinction
between recovered files and original history. The last change to site inputs
was [d1b9da2](../../../frontend/qa/inspection-20261215/README.md). Its successor
adds the verification record and documentation.

## Reproduction

Use a clean checkout at `d1b9da297104e078bfd08fa3c9d52cd35f91da00`, Python
3.14.2 and Node 24.18.0. Run the [production build](../../../frontend/evolution/README.md#reproduce-from-the-project-root)
with `--evolution-release` and compare the entire manifest to the
[retained copy](../../../frontend/qa/inspection-20261215/release-manifest.json)
in the integrated tree. The build includes its Git revision. On a later
documentation commit compare the input digests, public files and route digest
separately, since the build ID includes the changed commit.

The first offline dependency lookup found no cached Three.js archive.
The locked installation with lifecycle scripts disabled succeeded. The
clean rebuild reproduced the full manifest byte for byte, including all
93 files, 14,008,500 bytes and ten routes. All 832 package checks passed.
The unauthenticated HTTPS verifier passed all 610 assertions at 18:16 UTC,
including file identities, query routing, error documents and media ranges.
The production alias resolved to the deployment in the [UI receipt](../../../frontend/qa/inspection-20261215/RELEASE.json).
The Vercel project had no Git link and automatic Git deployments were disabled.

At `926660b`, 84 serial Node tests and seven release identity tests passed.
The pinned fixture validator rejected all 16 negative controls. No backend,
scientific record, contract, vendored fixture or setup file changed. These
are checks of software and delivery. The [device observations](../../../frontend/qa/inspection-20261215/README.md)
remain limited to the environments recorded by the UI owner.

## Reading the site

The README links directly to the selected part and the three analytical
views. [Inspection](inspection.mmd) follows the controls in
[the Observatory](../../../frontend/evolution/study.mjs).
[Research paths](paths.mmd) corrects the former statement that only a synthetic
fixture could reach a viewer. [The builder](../../../frontend/release/evolution.py)
checks three source records at `4fc3d17` and keeps them independent of the mesh.
The earlier exchange viewer retains its synthetic v1 input.

Ten earlier Mermaid sources are unchanged. One was revised and one added.
Both SVG and PNG versions were rendered serially with Mermaid CLI 11.4.2
and Chrome, then inspected for readable labels, routing and clipping.
The original exports and publication records remain in their dated directories.

## GitHub verification

A second clean build at [adcac77](https://github.com/manfromnowhere143/cartan/commit/adcac77ff5068b0df3f4d943e7d54d70c74e099f)
passed all 832 assertions and matched the 97 frontend inputs, tool versions,
options, route and configuration digests and 93 public files from the deployed
commit. All 15 commit messages and human identities were reviewed. The
redacted Gitleaks scan returned no findings in the publication range.

[Readback](readback.json) matched all 1,268 Git paths, modes and object IDs
and six anonymous raw downloads. Chrome found twelve Mermaid frames with
titles and descriptions on the pinned GitHub README. Frame-only screenshots
omitted the diagrams, so the visual check used full viewport captures of
[the research paths](github-paths.png) and [component navigation](github-inspection.png).
Both diagrams are visible and legible. The remaining ten had unchanged sources
and received a frame check only. No site deployment accompanied this push.
