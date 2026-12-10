# ECA-2: utility renewal across the complete service operation

10 December 2026. Exploratory analytical reduced model with constructed inputs.
[ADR-010](../../decisions/ADR-010.md) and the
[derivation/specification](../renewal-analysis-2026-12-10.md) precede the calculation.
This is neither a spacecraft simulation nor a physical qualification result.

## Result that changes the architecture

Renewability requires a budget for preparation, exchange, commissioning and an
alternative abort branch. An interface that survives the exchange can still leave
too little time to cool down for the new payload. Therefore specify the full
operation's service envelope before selecting a thermal connection or algorithm.

The model keeps an essential heat load active while payload processing is paused.
It compares ordinary precooling/reconnection, temporary thermal paths, and retaining
the old path through handover. The reference pause budget is 80 s from the buffer;
the energy budget permits 120 s. Exchange takes 60 s and abort reconnection has a
20 s allowance. All these values are illustrative. Full input values and every
outcome are in [results.json](results.json).

| Available path during exchange | Nominal completion / worst branch (s) | Uncertain completion / worst branch upper bound (s) | 80 s budget established, nominal / uncertain |
|---|---:|---:|---|
| Break/reconnect; ordinary precooling | 99.50 / 99.50 | 132.19 / 132.19 | No / No |
| Temporary 0.2 W/K path | 83.07 / 83.07 | 106.97 / 106.97 | No / No |
| Temporary 0.4 W/K path | 68.62 / 80.00 | 89.04 / 89.04 | Yes / No |
| Temporary 0.8 W/K path | 60.00 / 80.00 | 63.99 / 80.00 | Yes / Yes |
| Retained old 1 W/K path | 60.00 / 80.00 | 60.00 / 80.00 | Yes / Yes |

The uncertainty box includes heat capacity, heat input, initial temperature and
temporary-path conductance; old/new connected paths are held exact. “No” means
this bound/procedure does not establish the requirement. It is not evidence that
every physical realization fails. The scalar comparison argument, rather than
the sampled parameter checks, supplies the continuous-box enclosure.

All supported rows consume the entire 80 s buffer allowance on the stipulated
abort branch: **zero buffer margin**. They are boundary examples, not deployable
designs. The 0.2 W/K nominal connection meets the exchange/abort temperature limit
but requires 23.07 s of commissioning cooldown. The 0.4 W/K case demonstrates why
a nominal assessment alone is insufficient. With only 20 J available, none of
the alternatives establishes the operation; extra thermal conductance cannot
repair that energy deficit.

## What is and is not selected

Select a service-envelope requirement and retain the physical alternatives.
Conductance is not a mass or price. No hardware winner follows without geometry,
thermal contacts, radiation, access, reconnection feasibility, workload scheduling
and measured overhead. A larger buffer, changed procedure or continued partial
processing could change the trade. The post-calculation derivation explains why
extra precooling alone cannot improve the nominal minimum times in the declared
procedure family; no general optimality is claimed.

The model has a fixed sink, one temperature state, no spatial gradients, stipulated
abort availability and constant paused-phase rates. It does not establish useful
output or thermal acceptability after payload activation. Installation history,
contact degradation, radiative geometry and electrical transients remain physical
questions. A `1e-9` floating-point comparison tolerance is not engineering margin
or interval-certified arithmetic.

## Reproduce and inspect

From this directory, using the Python standard library:

```sh
python3 -B -m unittest -v
python3 -B model.py
```

Ten checks passed, including separate RK4 integration, heat-conservation controls,
enclosure samples, abort reserve, commissioning and the nonthermal bottleneck.
The 80-row sensitivity grid is a parameter study, not reliability evidence.
Two final executions produced identical bytes. Measured model run: 0.02 s wall
time, 15,286,272 bytes maximum resident set. Earlier studies were not rerun or
changed. Output SHA-256:
`e41419447564b88af31d944a536552d3dc15ef01de51e3d21cde5861a8857810`.

A separate exact limiting-case control retains the
[printed thermal-equation discrepancy](../renewal-sources-2026-12-10.md).
It checks the printed equation, not the authors' code or experimental results.
