# Change-assessment workflow review

10 December 2026. Research lane, starting commit
`b4b2b71897eb3b2ae059ae9a62cabb0020807bef`. Documentation-only continuation of
[ADR-006](../decisions/ADR-006.md) and [ADR-007](../decisions/ADR-007.md).
No physical change dossier is admitted. This note supplements
[RCA-1's packet](rca1/PACKET.md); it does not replace its requirements or results.

## Decision

Keep physical G0/G1 admission open and retention parked. The next comparison
must identify **which decision and which recurring work a permitted change
actually creates**. Do not equate a complete new-payload development campaign
with the incremental assessment of an already permitted modification.

Keep the existing calculations and frozen v1 unchanged. No new observer, schema,
simulator, connector or flight-software adapter is justified by this review.
Astrobee remains a public engineering reference, not a selected installed unit,
partner or available test facility.

## Primary-source follow-up

Accessed 10 December 2026. These are author-reported methods and experience,
not independently reproduced experiments. Related Astrobee/ReSWARM accounts
are not independent replications of CARTAN's hypothesis.

| Source and exact reading scope | Finding and limitation |
|---|---|
| Alexandrov et al., [Astrobee: Free-Flying Robots for the ISS](https://ntrs.nasa.gov/citations/20260001396), accepted manuscript; catalog publication 2 March 2026. Read §§VI-B/C, pp. 35–38, and selected lessons on pp. 39–40; visually checked pp. 38 and 40. | The described workflow includes simulation, ground testing, engineering/operations support, reviewed flight products and formal change control. The paper gives general development stages, not measured incremental effort for the proposed CARTAN change. |
| Same manuscript, p. 40, modularity and repair lessons. | Overlooked power-bus EMI and acoustic coupling required integration fixes. The authors retrospectively favor fewer, larger replaceable assemblies over making many small components replaceable because of access, size and weight costs. This is experience from one design, not a universal optimum. |
| Doerr et al., [ReSWARM, arXiv:2301.01319v2](https://arxiv.org/html/2301.01319v2), 16 July 2023. Read selected passages in §§5.1–5.2, 5.5 and 6.2, including its offline-replay qualification. | Integration, procedures and supervised operation are substantive parts of the reported workflow. Requested actuation can differ from applied actuation. Improved parameter estimates were calculated from replayed flight data after measurement corrections; they are not a demonstrated complete physical-upgrade assessment loop. No data or author code was rerun here. |

The Astrobee PDF is 1,854,947 bytes, SHA-256
`e11b7d37b3bdae10d1ad2121b53798273989b9f34ee77d7ed5f34a8082fdf9f6`, matching the
6 December receipt. The full manuscript was not read. Its publication date does
not establish the current controlled procedure for any installed unit. The hosted
PDF parser failed; bounded direct public retrieval succeeded. The earlier scratch
copy was no longer present. The oversized historical Guest Science Guide was
not retried. See the [session receipt](../../memory/checkpoints/research-20261210-resume-receipt.json).

## What a selected change must supply

The following is an intake checklist for the existing gate, not a new interface
contract or a completed experimental record. Every entry remains UNKNOWN for an
actual CARTAN host/payload pair.

| Item | Evidence needed to make the comparison useful |
|---|---|
| Decision and identity | Current host/payload/controller revisions, intended versus confirmed installation, requirement owner, exact change and decision threshold. First establish whether the decision needs absolute physical scale. |
| Ordinary route | The applicable accepted envelope, procedure and change record; which evidence is normally reused, which work must recur, and why. An inference routine cannot waive an owner's required review. |
| Burden | Separate initial characterization, engineering labor, measurement time, elapsed waiting, operations support, hardware and recurring calibration. Record per-change tasks and dependencies; do not sum overlapping schedule stages as labor or claim all elapsed time is avoidable. |
| Calibration and adjudication | Complete ordinary logs; acquisition times and applied-input evidence; independent reference and uncertainty; across-change calibration applicability. Retain reference-unresolved and invalid records. |
| Competing physical choices | Include the existing design, a larger replaceable assembly, sensing/passive constraints and ordinary recalibration where applicable. Charge each option its actual burden. Selection depends on the requirement; no geometry or hardware is chosen here. |
| Propagation and exclusions | Identify affected mechanical, electrical, thermal, timing and control obligations. Mark unresolved shared dependencies explicitly. A single-axis result cannot settle excluded obligations. |

Use the same information and resources for algorithm comparisons. Establish the
useful-effect criterion before evaluating outcomes. If a conventional route meets
the requirement at equal or lower total burden, retain it. If a physical change
provides the benefit, credit that change rather than the evidence software.

## Current evidence and next action

RCA-1's twelve tests pass again and its replay matches the retained result exactly.
SYN-RC-1's output matches its retained hash and its distinct checker passes all
seven controls. These checks confirm reproducible software behavior; they add no
physical measurements or comparative advantage.

**Verdict: narrow the next work to one actual change dossier.** Review an existing,
authorized record against the table before implementing anything further. If no
record is available, retain the missing fields and the present physical block;
another constructed run or general literature survey does not close it. The
question is which consequential decision remains costly or unresolved after the
competent ordinary workflow has done its job.
