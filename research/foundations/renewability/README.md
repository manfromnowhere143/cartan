# Renewal foundations: exact mathematical controls

10 December 2026. [ADR-013](../../decisions/ADR-013.md) precedes this small check.
[The derivation](principles.md) states the assumptions, proofs, counterexamples
and architectural implications; [the ledger](sources.md) records prior art.

This is not a spacecraft simulator or an implementation of a general viability
solver. No measured input, physical run, validated interface or original theorem
is claimed. The question is whether elementary mathematical controls contradict
the proposed foundations before they influence hardware design.

`check.py` compares the two-provider lifetime/duration condition with explicit
finite-state cycle analysis. The latter enumerates reachable age states and
repeatedly removes states without a remaining successor. A retained cycle must
renew both providers: any sequence renewing just one strictly ages the other.
This is a separate computational formulation in the same author/session, not
independent external verification. The mathematical necessity/sufficiency argument
holds for the stated positive real durations; the integer grid is a finite check.

Further controls retain the zero-margin equality case, remove shared support during
renewal, check a standard missing-tool dependency obstruction, and compare the
capacitor interconnection energy formula with direct stored-energy subtraction.
All numbers are disclosed normalized examples for algebra/logic. None becomes a
hardware parameter, failure probability, lifetime specification or economic input.

Reproduce using Python 3.11+ and the standard library, without installation:

```sh
python3 -B research/foundations/renewability/check.py
```

`results.json` retains the deterministic output. Execution hashes/resource use are
recorded in `verification.json` after running. Earlier ECA studies remain unchanged.
The architectural conclusion is conditional: functionality can persist through
replacement of its providers, but the physical mutual-support primitive must still
be established, and a common unavailable prerequisite can invalidate the construction.
