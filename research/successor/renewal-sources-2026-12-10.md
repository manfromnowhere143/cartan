# Renewal: source checks and adversarial findings

Accessed 10 December 2026. Supplements [the evolution review](evolution-sources-2026-12-10.md)
and its NASA 2026 ISAM/JPL/Caltech comparisons. Those reports were not re-downloaded
or described as newly read in full. This block asks a narrower physical question:
how to renew a limiting utility while preserving required services and recovery.

| Source/version | Actually inspected and consequence |
|---|---|
| NASA/SP-2016-6105 Rev 2, [§4.4 Design Solution Definition](https://www.nasa.gov/reference/4-4-design-solution-definition/) and [§6.8 Decision Analysis](https://www.nasa.gov/reference/6-8-decision-analysis/) | Read alternative generation, trade criteria, design verification/validation and decision-process passages. Architecture, operations and requirements evolve together; criteria and alternatives precede tool selection. These are documented practices, not evidence of how every NASA/JPL team would judge CARTAN or a mandate to use expensive tooling. Full handbook not re-read. |
| [NASA-HDBK-1009A](https://standards.nasa.gov/standard/NASA/NASA-HDBK-1009), 12 March 2025, active listing on access | Downloaded 88-page PDF; read scope, selected process/model distinctions, model planning/organization: PDF pp. 3, 6, 10–12, 14–16; scanned contents. Page 6 rendered and checked. The handbook's method is tool-agnostic and does not represent all NASA modeling methods. Adopt traceable structure, behavior, requirements and quantitative relationships; no SysML installation or NASA compliance claim. SHA-256 `0433f3e9d7de8999182e2f64584ff3cbbcec507b2152aadd4bc48206f16f2cf9`. |
| Klupar, Larsson, Douglas, [2610.07294v1](https://arxiv.org/html/2610.07294v1), 5 October 2026 | Read thermal balances/discretization, simulator comparison, selected control case and limits. PDF pp. 6–7 visually checked. Printed-step consistency issue below; no author code inspected or results reproduced. |
| Liu et al., [Compositional abstraction synthesis for interconnected switched systems with incrementally non-passive modes](https://www.sciencedirect.com/science/article/pii/S0167691126000630), publisher lists May 2026 | Indexed abstract/description only; full-page tool access failed. Relevant lead for systems outside passive structure, not an adopted theorem. Exact assumptions/proofs are unreviewed. No inference that sophisticated switched-system methods are needed for CARTAN's current scalar problem. |
| NVIDIA, [Kyber Galaxy/SpaceX announcement](https://nvidianews.nvidia.com/news/nvidia-launches-vera-rubin-nvl72-space-computing-platform-in-partnership-with-spacex), 1 December 2026 | Read official announcement and availability qualifications, also its two-page press-release PDF through hosted retrieval. Reports co-design of orbital compute infrastructure with liquid loops and deployable radiators. This extends the earlier competitive map: simply putting advanced processors in orbit is not a distinct CARTAN mission. Vendor qualification/performance language is not independently verified flight capability, accessible hardware or economic proof. No launch date is adopted from secondary reporting. |

## Printed thermal update: a limiting-case check

In 2610.07294v1, Eq. (12) implies `M_cond=I` when conduction is absent.
With radiation zero and constant heater input, energy balance requires
`T_next=T+dt Q/C`. Substituting `M_cond=I` into printed Eq. (15) instead gives
`T_next=T+2 dt Q/C`. The discrepancy survives time-step refinement at fixed
elapsed time. This was checked against PDF pp. 6–7, not HTML alone.

Treat it as an unresolved printed-equation inconsistency. It does not establish
what numerical update the authors actually used or invalidate all reported
results. CARTAN uses its independently derived scalar propagator and retains a
regression check of this limiting case. PDF SHA-256:
`9961572e46518a294a7319027d75db5121ad551508e2c390ab425fce90228450`.

## Scope and retrieval limits

The thermal PDF is 21,854,963 bytes; its arXiv catalogue package-size figure is
different and was not used as the downloaded PDF size. Text extraction emitted a
font-type warning; rendered equations were legible. The web tool could not open
that PDF, while direct retrieval succeeded. The modeling PDF and thermal PDF/HTML
total 30,367,229 directly retrieved bytes. Exact receipts are in the checkpoint
verification record; raw files remain outside Git.

An additional flight-learning paper, 2610.19122, was discovered at abstract scope;
it is not a reviewed foundation or an implementation dependency here. Previously
reviewed flight autonomy examples remain in the frontier ledger. Discovery of
new work is a prompt for a method audit, not permission to claim mastery of all
research or superiority over institutions.
