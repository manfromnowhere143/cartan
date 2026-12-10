# Minimum support for renewing the means of renewal

10 December 2026. Research in progress toward ADR-014. **ADR-014 is not yet
accepted or complete.** Daniel requested a continuation handoff before the session
context became a reason to rush the physical design or its verification.

The question is now specific: what additional physical support permits an active
utility to be replaced, its temporary support to be replaced, and another useful
change to be executed under the same declared service obligations?

- [ISS reconstruction and method review](sources.md): operational evidence,
  exact paper versions, applicability and limits.
- [Analytical design constraints](bounds.md): a shared-cut obstruction and a
  restricted support-count bound, with assumptions and proof sketches.
- [Candidate physical operation and unresolved requirements](candidate.md).
- [Latest concentrated problem](next-problem.md): alternating renewal, induced
  failure, capability acquisition and finite logistics; stop at the next scientific decision.
- [Strict continuation instruction](../../../docs/ADR-014-HANDOFF.md).
- [Reliability/supportability discovery queue](reliability-next.md), added under
  Daniel's latest instruction; full-method review remains pending.
- [Retrieval receipts](source-retrievals.json): hashes of accessed primary files;
  source PDFs remain local scratch inputs and are not republished.

The consequential constraint is already clear within its stated model: adding
providers upstream of a common removable connection cannot keep an unbuffered
load downstream powered while that connection is absent. The architecture must
provide a path or reserve across that boundary, permit an interruption, or move
the useful service. More upstream redundancy alone does not solve it.

The bound is elementary conservation/cut reasoning, not a new CARTAN theorem.
The support-count construction remains an idealized model. No new numerical
study, physical test, hardware selection or comparative advantage is reported.
The next session must verify the derivation and constrain an actual construction
before closing ADR-014. Existing ADR-013 results retain their original scope.

Latest scope: the [concentrated problem](next-problem.md) supersedes the broad
reliability/mission survey as the immediate task. The latter remains background.
Extend ADR-013's actual semantics; preserve useful capability as well as reliability.
No arbitrary numerical example or premature demonstrator selection. External
assessments remain adversarial input, not architectural authority.
