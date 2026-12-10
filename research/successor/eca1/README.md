# ECA-1: changes, transitions and evidence validity

10 December 2026. **Constructed exact finite-model calculation. No physical data.**
Authorized by [ADR-009](../../decisions/ADR-009.md) and specified before code in
[the foundations](../evolution-foundations.md). This is an architecture falsification
exercise, not a benchmark establishing a CARTAN advantage.

## Results

The closed-form thermal calculation agrees exactly with a separately implemented
three-node heat-balance solve in 72 constructed states. Across 45 nonempty
belief-set/target combinations, there are 13 supported, 7 contradicted and 25
unresolved results. These are dependent model cases, not experimental samples.
All selected probes and conclusive leaves pass the separate balance check.

| Challenge | Retained result |
|---|---|
| Does an acceptable endpoint cover every intermediate operating point? | No. The 6 W endpoint passes in the selected world; a specified intermediate steady 14 W service load fails. This is a quasistatic sequence, not a transient or pulse-duration calculation. |
| Does restoring the original part restore its certificate? | No. A constructed contact change raises unchanged-channel temperature from 3 K to 7 K above reference, exceeding the 5.5 K limit. Identity-only reuse accepts incorrectly; an epoch mismatch invalidates the old evidence. |
| Can shared-resource effects be ignored? | No. At 4 W, changing shared resistance from 1/4 to 3/4 K/W moves the unchanged channel from 3.5 K to 6.5 K above reference. |
| Does an elaborate selector beat competent ordinary reasoning? | **No advantage here.** The exact finite decision tree and the conventional separating probe both cost 2 assumed units. Cheap-first costs 3 in its worst case. |
| Must a measurement always produce a decision? | No. With a one-unit budget, two of the four constructed worlds leave the target unresolved. |
| Does passing all finite checks establish physical coverage? | No. A deliberately omitted contact change produces a false acceptance even with matching epoch labels. The software cannot establish that its model catalogue covers the actual hardware. |

The mathematical reasoning behind these examples is elementary and already
known. Their role is to reject inadequate CARTAN design rules early. The tie
supports using the simple conventional measurement in this case; it supplies no
reason to build a general adaptive planner.

## Reproduction and verification

From this directory:

```sh
python3 -B -m unittest -v
python3 -B model.py
```

Twelve checks pass. Two final executions produced byte-identical
[results.json](results.json), SHA-256
`9650623a8e15b2aee5480188a8472f4836e5226e65a54e8f11453fde4f4d79c2`.
One measured final run took 0.03 s wall time and 15,908,864 bytes maximum resident
memory on this machine, below the declared 30 s/256 MiB budget. This is a resource
receipt, not a performance benchmark. Only Python's standard library is required.

[model.py](model.py) performs finite set assessment and experiment selection.
[test_model.py](test_model.py) solves the conductance balance independently and
checks decisions, observations, probe admissibility and deliberate bad rules.
The separate equation solve reduces a shared implementation error; it is still
the same investigator and mathematical model, not independent scientific review.

## Scope and next work

The sensor is noiseless, the world catalogue finite, costs assigned, and all
limits invented for the fixture. The operating model has no thermal capacitance,
nonlinear radiation, electrical inrush, degradation dynamics, actual Jetson
limits, orbital motion or useful-output model. Probe admissibility means steady
thermal admissibility within this constructed model. A real pulse may be tolerable
or intolerable depending on dynamics; this calculation does not decide that.

The epoch guard invalidates old evidence wholesale; general dependency-specific
transport from the foundations is **not implemented**. Lower shared resistance
does not demonstrate an achievable or cheaper physical domain. A sequence of load
values is not evidence of successive useful capability upgrades.

Next: a coupled transient budget and uncertainty model for the reference mission's
functional and utility changes. Do not expand the miniature catalogue and present
larger case counts as physical progress. Use it as a regression guard only if a
later research model depends on these semantics.
