# Research checkpoint: frontier review and reference selection

10 December 2026. Owner: research. Branch `research/architecture`; starting HEAD
`b4b2b71897eb3b2ae059ae9a62cabb0020807bef`. Local work, uncommitted and unpublished.

## Operator instruction and decision

Daniel asked for a deep frontier assessment, autonomous leadership, architecture
before implementation and selection of the host/change reference by the research
lead. He explicitly said no actual host/payload change had been selected. Do not
return that selection to him or interpret older intake instructions as a reason
to stop all design work.

[ADR-008](../../research/decisions/ADR-008.md) selects a civilian instrument host
with replaceable processing cassettes. [CPR-0](../../research/successor/reference-mission-2026-12-10.md)
names the two-payload ground design and Orin Nano-to-NX reference change. CARTAN
owns the provisional research requirements; there is no external requirement
owner's acceptance, acquired hardware or admitted physical measurement.

The [assessment](../../research/successor/frontier-assessment-2026-12-10.md)
finds a worthwhile direction but no demonstrated frontier advantage or validated
complete spacecraft architecture. Repeated upgrades must earn lower total
assessment burden while preserving useful performance and global limits.

The [design screen](../../research/successor/design-screen-2026-12-10.md)
rejects a compression-only replacement product on present evidence. Onboard FPGA
updates, software changes, initial headroom and whole-host replacement are strong
alternatives. CCSDS-123 lossless semantics are selected only as the initial
functional calibration workload; code/corpus and actual mission benefit are open.

## Artifacts and sources

- [Source/counterevidence ledger](../../research/successor/frontier-sources-2026-12-10.md):
  27 scoped entries, including nine arXiv works and conventional qualification,
  commercial, ground and reported flight evidence. Papers were inspected at their
  declared sections, not universally read cover-to-cover or independently rerun.
- [Retrieval receipt](../../research/successor/frontier-retrievals-2026-12-10.json):
  16 direct-response records, pinned versions, SHA-256, exact failures and bounds.
- [Verification receipt](research-20261210-frontier-verification.json): preservation,
  local links, JSON, whitespace checks and artifact hashes.
- Updated research README/ROADMAP, memory index and session handoff. No root
  presentation, UI, backend, v1, setup, launcher or global configuration change.

Source access limits: HWO's detailed 2026 paper exceeded the 16 MiB source bound;
the current GEVS administrative-extension PDF failed in the hosted reader;
NVIDIA's thermal-design-guide URL returned non-PDF content. These were not
treated as reviewed full documents. No source limit was enlarged to finish them.
The prior fixed-links GEVS B document was read only at the ledger's stated scope.

## Verification and preservation

The review began with hashes of 731 existing tracked/untracked files. Comparison
finds changes only to the four intended navigation files; the remaining 727 are
byte-identical. The pre-existing `config/environment.json` edit, earlier same-day
resume artifacts, all retained results and frozen v1 are preserved.

Local document links and JSON are checked; `git diff --check` passes. These are
document/integrity checks, not scientific validation. No new implementation,
simulation, physical test or benchmark was run in this block. The earlier same-day
[resume checkpoint](research-20261210-resume.md) separately records twelve RCA-1
tests and seven retention controls, with retained-output hashes matching. They
were not unnecessarily repeated after these documentation-only changes.

One local worker; no installs, training or parallel builds. Direct response bodies
total 31,649,798 bytes including the discarded oversized sample and invalid PDF
response, below the 40 MiB limit. Scratch occupied approximately 17 MiB at the
recorded check, below 100 MiB. Hosted search transfer and peak process RSS were
not measured. PDFs were text-extracted; selected Catapult/GEVS pages were rendered
and visually inspected. No additional model session or sub-agent was started.

Two composite documentation patches failed on stale context before the intended
changes were applied; corrected patches and readback resolved them. No research
result was produced by those failed edits.

## Supersession and continuation

This block supersedes the prior next-work recommendation to wait for Daniel's
host selection, and the presumption that a single-axis rig must be first.
It does not supersede RCA-1's algebra, SYN-RC-1's baseline sufficiency, REA-1's
physical evidence requirements or any earlier null result. Astrobee is still a
public reference, not CARTAN's host or partner. Setup's canonical records and
Daniel's full-access/YOLO launch instruction remain controlling.

Next highest-value work: close CPR-0's workload portfolio, controlled electrical
and thermal documentation, coupled-resource/error budget and complete baseline
cost before a hardware commitment. A dedicated thermal return does not remove
the shared radiator constraint. Preserve that possible null outcome. A physical
pilot requires the assigned prompt's qualified fixture review, applicable limits
and frozen protocol. No purchase, physical action, external message, deployment
or remote publication occurred.
