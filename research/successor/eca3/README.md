# ECA-3: sharing, renewal and the limit of cumulative upgrades

10 December 2026. Constructed thermal architecture calculation under
[ADR-011](../../decisions/ADR-011.md). The
[first-principles analysis](../architecture-analysis-2026-12-10.md) and
[source review](../architecture-sources-2026-12-10.md) precede implementation.
This calculation informs a conditional research architecture; it selects no
flight design, component or original mathematical method.

## Architectural result

Retain renewable service domains as the working physical decomposition. Add
cross-domain sharing only when its demonstrated value exceeds its full burden.
Sharing helps uneven loads; independent support helps renewal. Neither is free,
and a shared system with a temporary radiator succeeds in the same constructed
renewal. The result does not eliminate integrated headroom, shared utilities or
fractionated mission architectures.

The strongest limiting result concerns successive upgrades: the area saving from
being able to upgrade **either** payload disappears when **both** payloads must
operate at the higher load. A larger menu of first changes is not the same as
cumulative growth. Growth must include a physically achievable increase in the
limiting infrastructure or a reduction in resource demand.

## Partial design frontier

Both domains have a 320 K ceiling, emissivity 0.85, absorbed flux 100 W/m² and a
3 K stipulated sink. First-upgrade heat is either (160,80) or (80,160) W.
Area is effective emitting area, not spacecraft footprint. These minimum areas
sit **on the temperature constraint**, with no engineering margin.

| Thermal organization | Required on-conductance | First-upgrade minimum area | Saving against independent domains |
|---|---:|---:|---:|
| Optimized independent domains | 0 W/K | 0.789354 m² | 0 |
| Equal-area coupled candidate | 1 W/K | 0.690279 m² | 0.099076 m² |
| Equal-area coupled candidate | 2 W/K | 0.656621 m² | 0.132733 m² |
| Equal-area coupled candidate | 5 W/K | 0.623646 m² | 0.165709 m² |
| Equal-area coupled candidate | 10 W/K | 0.609064 m² | 0.180291 m² |
| Ideal pooling lower bound | Ideal isothermal limit | 0.592016 m² | 0.197339 m² |

The finite candidates form a partial Pareto frontier in area and required
conductance. Conductance is a requirement, not a measured mass/cost proxy. The
ideal pool is an optimistic physical bound for A/B, not an available zero-cost
component. Independent areas are optimized analytically for the two possible
future load locations; the baseline is not weakened by an arbitrary allocation.

After the second upgrade, heat is (160,160) W. **Every candidate requires at least
0.789354 m²** at these boundaries. The 0.6 m² ideal pool supports either first
upgrade but not both together. A 0.8 m² independent design can support both nominal
endpoint loads without an operating cross-tie. Thus planned headroom is a competent
alternative, not an obsolete design philosophy.

For a 5 W/K candidate, the first-upgrade area saving can pay for at most
`0.165709 × mu_A` kg of extra hardware if radiator areal mass is `mu_A` kg/m² and
all other costs are equal. That necessary mass break-even condition does not
establish lifecycle value. After both upgrades, that particular area saving is zero.
Unknown switch, transport, structural, shielding, sensing, power, access, launch,
service and lost-output costs remain unknown, not zero.

## Sensitivity and fractionation

At emissivity 0.75 and absorbed flux 140 W/m², the first-upgrade area requirements
rise to 0.784477 m² for ideal pooling and 0.832510 m² for the 5 W/K candidate.
Independent first-upgrade and universal second-upgrade bounds rise to **1.045969 m²**.
A nominally adequate 0.8 m² headroom design no longer meets the second-upgrade bound.
The exact pooled/independent bounds cover the declared continuous parameter box
by monotonicity; the finite-coupling sweep is numerical sensitivity.

At identical thermal boundaries, the fractionated independent floor is 0.789354 m²
with zero extra link heat, 0.814022 m² with 5 W per unit and 0.888024 m² with
20 W per unit. These exploratory link loads do not estimate an actual radio.
This restricted comparison gives D no free thermal benefit. It does not price
or reject D's potentially valuable independent pointing, geometry, coverage or
replacement opportunities. Its flight dynamics, communications and bus costs are
unmodeled; there is no full spacecraft ranking.

## Renewal with commissioning and an abort branch

The serviced node idles at 10 W while the surviving service dissipates 80 W.
Entry is 300 K; withdrawal lasts 1000 s, with an alternative 200 s return interval.
Reattachment preserves actual temperatures. Cooldown to 300 K is included after
reattachment. Durations below start at withdrawal; entry preparation, nonthermal
reserves and useful-output calibration are not computed here.

| 0.6 m² operational design | Peak over completion/recovery branches | Completion | Recovery | Thermal calculation |
|---|---:|---:|---:|---|
| Shared utility, no bypass | 327.00 K | 1763.73 s | 2068.68 s | Violates 320 K before later cooldown |
| Shared utility, 0.15 m² temporary radiator | 312.36 K | 1419.35 s | 1679.96 s | Within constructed limits |
| Shared utility, 0.30 m² temporary radiator | 300.69 K | 1027.97 s | 1232.31 s | Within constructed limits |
| Local withdrawal, 0.02 W/K residual coupling | 305.95 K | 1122.36 s | 1345.22 s | Within constructed limits |

The conventional bypass comparison succeeds. It consumes real additional area,
transport, access and installation resources; local domains consume duplicate
support and isolation resources. Which costs less is unresolved. The table does
not establish a physical service guarantee from a numerical peak.

The exact unbridged shared hold is 888.89 s. A conservative local hold bound is
3922.07 s at nominal capacity/entry/idle heat and 1975.41 s at 1600 J/K, 305 K and
12 W, both with 0.02 W/K leakage. At 2 W/K leakage, the latter bound falls to
1002.21 s and cannot establish the 1200 s withdrawal-plus-return interval.

The [derived isolation boundary](isolation-bound.json) solves the same inequality
for the required leakage rather than assuming the strongest possible isolation.
It is a conservative ceiling with zero time margin, not a selected heat switch.
The survivor must also retain sufficient radiation under the adverse boundary.
Meeting this one thermal inequality does not establish electrical isolation,
mechanical support, sensor validity or the availability of the return path.

## Verification and credibility

The [retained result](results.json) replays byte for byte twice:
`30b0ecfb4ef3ff9116fb9a9a25ba77aa6a1c79013cff7e4ba3b4414f21ca166a`.
Eight checks pass, including conservation, exact insulated storage, lost cumulative
gain, ordinary bypass success and the distinction between per-world plans and a
single causal policy.

A separate two-equation Newton solver agrees with the exchanged-heat formulation
over 120 declared equilibrium cases: maximum temperature discrepancy 1.45e-11 K
and independent balance residual 2.04e-11 W. Separately written Heun integration
agrees with RK4 within 1.24e-7 K on the selected transient checks. RK4 2/1 s
halving differences are below 1.6e-12 K there. These are numerical comparisons,
not rigorous global error enclosures. The algorithms were written by the same
research session; no independent person reviewed them.

[Independent verification](independent-verification.json), [executed commands and
resource observations](execution.json), [test log](tests.txt) and the
[preimplementation receipt](preimplementation.json) retain the scope. All runs
finished below 0.2 s; observed child maximum RSS was 20,692,992 bytes. No new
dependency, physical operation, product integration or external model was used.

NASA-STD-7009B informed the intended-use, acceptance, uncertainty and credibility
record. Empirical validation is **absent**. Spatial gradients, realistic view
factors, contact degradation, fluid dynamics, structural modes, electrical
transients and market/service assumptions are not validated by these results.
The two capacities belong to retained thermal nodes; withdrawn radiators have no
separately modeled stored energy. Real exchanged mass and enthalpy would require
additional states. This clarification does not change the specified calculation.
Permissible use is conditional architecture reasoning within the stated model.

## Reproduce and next consequential work

From this directory:

```sh
python3 -B -m unittest -v test_model.py
python3 -B model.py
python3 -B verify.py
```

Next close a joint physical design envelope: effective radiator geometry and growth
access, allowable contact/transport conductance and leakage over repeated changes,
required service reserves and measured or supported overhead. Compare a locally
renewable path, a shared temporary bridge and sufficient initial headroom at the
same useful output and service horizon. No general planner or additional simulation
framework is justified before those inputs determine the architecture.
