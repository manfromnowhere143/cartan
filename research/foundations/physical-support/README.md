# Physical architecture: the cost of transferring support

10 December 2026 · independent foundations continuation from published `be43c88`.

**A long structural support is not automatically a usable thermal support.** For
the declared 100 W, 10 K, four-bay comparison, the selected aluminum fixture
conducts only 1.43 W. Separating its short thermal shunt avoids that obstruction,
but graphite and compact conventional supports remove its apparent bulk-mass
advantage. The shared design is **26–61 g heavier before net other hardware**
at the stated contact target. Those are conditional comparisons, not measurements
or an uncertainty interval; complete fittings can reverse this small difference.

The co-routed dry design is rejected within the specified geometry. The separated
shared fixture is **not selected as a winner**. The next discriminator is complete
thermal-assembly performance, joint compliance and the incremental deployment/
renewal burden. No new theorem, original mechanism, physical validation or complete
recursive spacecraft renewal is established.

| Record | Purpose |
|---|---|
| [Decision](DECISION.md) | Authorized scope, lane boundary, pre-computation derivation and resource limits |
| [Physical result](RESULT.md) | Geometry, conduction bound, mechanical comparison, complete-overhead boundary and negative result |
| [Physical operation and experiment](PHYSICAL-PROTOCOL.md) | Service sequence, helper renewal, common dependencies, recovery, reliability, competing mechanisms and decisive measurements |
| [Frontier and sources](SOURCES.md) | Primary hardware/method assessment, exact distinction, unavailable methods and parameter provenance |
| [Retrieval record](source-retrievals.json) | Versions, byte counts, hashes and unsuccessful retrievals |
| [Comparison](compare.py) · [results](results.json) · [verification](verification.json) | Reproducible numerical design screen and independent formulations |
| [Geometry](geometry.svg) · [overhead curve](overhead.svg) | Dimensioned concept and conditional sensitivity; not fabrication/qualification drawings |
| [Architecture handoff](ARCHITECTURE-HANDOFF.md) | Versioned contribution to ADR-014 without changing its owner or conclusions |

Run `python3 -B research/foundations/physical-support/compare.py` from the repository
root. It uses the standard library and writes deterministic results alongside the
script. Quadrature, nodal heat balance and beam-stiffness checks verify calculations;
they do not measure hardware. No dependency installation or paid computation is
needed. The [retained inverse-renewal result](../inverse-renewal/README.md) and
[deadline obstruction](../renewal-boundaries/README.md) remain applicable and unchanged.

![Separate mechanical reach from thermal transport](geometry.svg)
