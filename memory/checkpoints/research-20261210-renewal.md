# Research checkpoint: constrained renewal and service continuity

10 December 2026. Owner: research. Branch `research/architecture`; starting and
ending HEAD `b4b2b71897eb3b2ae059ae9a62cabb0020807bef`. Root
`/Users/danielwahnich/workspace/cartan-worktrees/research`, common directory
`/Users/danielwahnich/workspace/cartan/.git`. Local, uncommitted work. The
[verification receipt](research-20261210-renewal-verification.json) records
executed checks, source retrievals and file preservation.

## Authority and architectural decision

Daniel requested first-principles physical/mathematical alternatives, derivation,
implementation and falsification under the accepted cumulative-evolution mission.
He delegated research and architecture decisions. Do not ask him to select the host
again. [ADR-010](../../research/decisions/ADR-010.md) retains ADR-009, compares four
formulations and selects hybrid physical semantics with bounded uncertainty,
conservation-based models and contracts as conditional summaries. No new framework,
product stack, universal solver, physical hardware or flight architecture is selected.

The sharper question is whether limiting infrastructure itself can be renewed while
required services survive the entire operation. Indefinite renewal requires explicit
external resource flows; it is not unbounded capability from finite closed stocks.
Ordinary engineering remains a substantive comparator, not a deliberately weak one.

## Findings and artifacts

- [Derivation](../../research/successor/renewal-analysis-2026-12-10.md): state and
  history across changing topology/dimension, robust predecessor specification,
  finite-consumable impossibility bound, restricted passive-network stability,
  thermal conservation, service-window and commissioning bounds, continuous
  scalar uncertainty enclosure. The specification preceded execution; the final
  interpretation section is explicitly post-calculation. No general reachability
  or spacecraft stability theorem is claimed.
- [Source assessment](../../research/successor/renewal-sources-2026-12-10.md): NASA
  design/decision process, active NASA-HDBK-1009A, selected 2026 thermal methods,
  a compositional-abstraction lead and an official orbital-compute announcement.
  Read scopes, dates, access gaps and vendor-claim limits are explicit. Earlier
  NASA ISAM and JPL/Caltech reviews remain separate, not newly read in full.
- [ECA-2](../../research/successor/eca2/README.md): scalar thermal exchange plus
  energy/buffer budgets and ordinary preparation/cooldown. Five alternatives,
  nominal/uncertain/energy-limited cases and an 80-row sensitivity study. A temporary
  0.2 W/K path survives the nominal thermal exchange/abort but misses commissioning
  within the buffer budget. A 0.4 W/K path establishes the nominal envelope but
  not the uncertain enclosure. Stronger paths do not repair a 20 J energy budget.

The change in design requirement is concrete: reserve preparation, commissioning
and the alternative abort branch before starting utility renewal. Supported rows
use the entire abort buffer allowance: zero margin, not physically acceptable
release evidence. No measured conductance, hardware mass/cost ranking, useful-output
gain, post-activation performance or algorithmic novelty follows.

The source audit found a limiting-case inconsistency in printed Eq. 15 of
arXiv:2610.07294v1. PDF equations were visually checked. The retained control
concerns printed equations only; author code and results were not reproduced.
Do not turn this narrow observation into an accusation or a claim to outperform
the paper. A newer abstraction paper was accessible only at indexed-abstract scope;
its theorems were not adopted.

## Verification and preservation

Executed in `research/successor/eca2/`: `python3 -B -m unittest -v`, followed by
two `python3 -B model.py` runs. Ten tests pass, including separate numerical
integration and conservation controls. The sampled uncertainty checks validate
implementation examples; the continuous argument is in the derivation. Outputs
are byte-identical, SHA-256
`e41419447564b88af31d944a536552d3dc15ef01de51e3d21cde5861a8857810`.
Measured model run: 0.02 s wall time, 15,286,272 bytes maximum RSS. No installs.
Earlier model tests were not rerun; their artifacts and receipts remain unchanged.

One worker, 30 s/run and 256 MiB observed-memory budget; source limits 32 MiB/file,
64 MiB direct content, 160 MiB scratch. Three successful direct retrievals totaled
30,367,229 bytes. Hosted-tool transfer is unmeasured. The thermal PDF web-tool
open failed; direct retrieval succeeded. PDF text extraction warned about a font;
the inspected rendered equations were legible. The exact receipts and read scopes
are retained. Scratch (PDFs, text, rendered pages, logs and starting hashes):
`/var/folders/fl/_txhnxc90xl00n3xtq0r4nq40000gn/T/cartan-renewal-20261210-07bgkcl2`.

Only four existing navigation files change in this block: handoff, memory index,
research README and roadmap. Prior research, AGENTS.md, UI, frozen v1 and the dirty
setup-owned configuration are preserved. No global shell/MCP/launcher settings,
new model sessions, hardware, spending, outside messages, commit or publication.
Daniel's full-access/YOLO launch instruction still controls.

## Next decision

Compare shared, independently renewable and distributed heat-rejection architecture
under the same mission-service requirements. Build a public-source parameter/error
budget for spatial heat paths, radiation, installation/contact degradation,
electrical continuity and recovery. Account for useful output and all added
infrastructure. Establish which observations could change the decision; do not
expand the scalar example as evidence of physical progress. The long-term mission
is selected, while physical feasibility and comparative advantage remain open.
