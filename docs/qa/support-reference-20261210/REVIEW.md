# Support/reference research verification — 10 December 2026

Evidence classes remain separate. The exact checker verifies restricted mathematics;
diagram and publication checks verify presentation/delivery, not physical validity.

The standalone `verify_overlap.py` ran twice with byte-identical JSON. It compares
rational row ranks with geometry-derived cases and constructs exact finite rotations
with identical observations but different service quantities. Negative cases are
retained. No failure distribution, spacecraft parameter or general simulator is used.
First observed runtime: 0.03 s; peak RSS: 14,286,848 bytes.

README has eight Mermaid diagrams. Only diagrams 1 and 8 change from entry aede1a7;
the other six remain byte-identical. Rendering and publication receipts are recorded
below after execution. Historical bfd213b publication receipts remain under
`../minimum-support-20261210/`; they are not evidence for this new content.

Local verification completed: 361 local Markdown links resolve; 26 retrieval hashes
match retained scratch bytes. Of 875 files present at the original f45f4f7 entry,
only the five intended navigation documents changed; none disappeared. The protected
setup hash matches. Four sequential Mermaid renders succeeded; both PNGs were
visually inspected and SVG titles/descriptions are present. No clipping or parser
errors were observed. `git diff --check` passes. See the JSON receipts for scope.

Remote readback completed for content commit
`3d89a8d37d7b23866622d2e3c39f44a8beb8ce85`: all 913 Git blobs matched;
seven raw documents/results matched byte-for-byte. An anonymous Chrome session
received HTTP 200 and verified all eight native GitHub Mermaid frames, including
accessible titles/descriptions and absence of parser errors. The README screenshot
was visually inspected. These receipts verify this content commit, not physical
performance. The subsequent receipt-only commit does not change research or README.
