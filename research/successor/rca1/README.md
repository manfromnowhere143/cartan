# RCA-1: what a change assessment actually needs to know

6 December 2026. **Completed conditional analytical study and public-reference
packet.** Constructed examples only; no physical test, calibration, spacecraft
qualification, customer validation or measured CARTAN advantage.

The result improves the next engineering decision: **identify the requirement's
necessary information before selecting sensors or an estimator.** Absolute inertia
is not always needed for motion-performance decisions. It can be essential when
the requirement involves physical loads, a disturbance in absolute units, or
composition with separately characterized hardware. A known inertia change can
supply scale only with a justified relation between actuator responses across it.

Read [ADR-007](../../decisions/ADR-007.md), the [reference/requirements packet](PACKET.md)
and [mathematical derivation](MATH.md). The public reference is Astrobee's payload
architecture; the calculation is not an Astrobee dynamics or flight-software model.
The exact executable output is [result.json](result.json), with [run evidence](verification.json).

## Findings

1. Two physical parameter sets can yield identical command-to-motion behavior but
   different absolute-load decisions. Requiring absolute parameter recovery for
   every possible decision would add unnecessary work; omitting it from all
   decisions would also be unsound.
2. A characterized before/after inertia change can identify absolute scale in the
   simple model. Unknown actuation changes can confound exactly the same records.
3. The conventional feasible-set calculation already gives sharp bounds under the
   declared rectangular uncertainty model. No additional observer or formal solver
   improves its information. More applicable evidence can improve the decision.
4. Calibration drift may accumulate over repeated changes. Identical part identity
   does not preserve an earlier evidence claim indefinitely.

These are elementary deductions and checked examples, not claims of new physics
or mathematical novelty. The tests verify implementation consistency; physical
applicability and independent mathematical review remain separate.

## Illustrative decision outcomes

All numbers below use constructed normalized units. The common example has
`a0 in [1.98,2.02]`, `a1 in [0.99,1.01]`, `delta in [0.99,1.01]` and an
illustrative requirement `J <= 1.1`. These values were chosen to exercise boundary
behavior, not selected from hardware or a sampled population.

| Assumed gain relationship | Feasible inertia interval, rounded for display | Conditional outcome |
|---|---|---|
| Unchanged gain, `r = 1` | `[0.95155, 1.05165]` | Supported |
| Gain ratio in `[0.98,1.02]` | `[0.91564, 1.09641]` | Supported |
| Gain ratio in `[0.95,1.05]` | `[0.86658, 1.17118]` | Unresolved |
| Relationship unknown | Absolute scale undetermined | Unresolved |

The exact symmetric drift target in the common example is at most `469/21780`,
approximately **2.153%**, under the stipulated model. This is not a measured
repeatability or a selected hardware specification. It identifies a quantity whose
measurement and cost would matter if this were the accepted decision problem.

The separate unknown-relation fixture uses exact response values; its conclusion
also holds for the wider common example. Other fixtures cover an exact reference,
a definitely exceeded illustrative limit, gain confounding, an unbounded inverse,
inconsistent evidence and invalid input. **Twelve cases are twelve constructed
examples, not twelve reliability trials.** No four-arm benefit or synergy is measured.

For context on repeated changes, ±2% independently bounded gain changes allow a
cumulative ratio `[0.941192,1.061208]` after three changes. “Independently bounded”
here means each constraint applies separately; it does not assert statistical
independence. A systematic sequence need not average out.

## Verification and reproduction

From the repository root, using Python 3 with its standard library:

```sh
python3 -B -m unittest discover -s research/successor/rca1 -p 'test_*.py' -v
rca1_out="$(mktemp -d)"
python3 -B research/successor/rca1/reference.py \
  research/successor/rca1/cases.json > "$rca1_out/result.json"
cmp research/successor/rca1/result.json "$rca1_out/result.json"
```

The 12 tests include more than 900 exact membership comparisons against a separate
forward-equation check, feasible endpoints and points immediately outside them,
scale symmetry, gain-drift counterexamples, unbounded/empty sets, sharp drift
allocation and invalid/mislabeled input. This provides no probability guarantee
and is not an independent physical or institutional review. Two executions must
produce identical JSON. Exact fractions control decisions; display decimals do not.

The input contract accepts only explicitly constructed analytical examples. A null
gain relationship stays unknown; a zero reference increment is outside this
positive-increment model and is rejected. No network, ROS, physical-control or
paid-service code exists in this calculation. Run limits and measured resources
are retained in the verification record.

## Consequence for CARTAN

Keep the four-arm physical study proposed in RCA-0, but make its first question
decision-specific. An architecture that stabilizes a measurement relationship may
be useful if it does so more economically than ordinary calibration, extra sensing
or a conservative operating envelope. That benefit requires measurement.

Do not build an elaborate observer to recover a parameter the chosen decision does
not need. Do not claim cheaper qualification from a calculation that assumes its
own calibration bounds. The next physical input remains one accepted change
dossier and its actual conventional workflow; [the packet](PACKET.md) enumerates
the missing fields. G0/G1 physical admission and G2 hardware readiness remain open.
