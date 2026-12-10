# Candidate operation: alternate complete power-path cassettes

**Continuation:** [ADR-014](../../decisions/ADR-014.md) and the
[updated packet](README.md) supersede this note as the current work selection.
The original requirements and unresolved research below remain historical context;
the full stochastic extension is not claimed complete.

10 December 2026. Proposed research instrument; not a selected BOM, released
electrical design, acquired apparatus or accepted ADR-014 architecture.

The candidate is an active civilian imaging/computational service supplied by
individually replaceable power-path cassettes. Each cassette includes its own
power-path control and protection. One verified path sustains service while
another is disconnected, replaced and commissioned. Subsequently exchange the
path that enabled that first operation, then perform another useful change.
Compare this directly with ordinary redundant power distribution; the description
does not itself distinguish CARTAN from conventional engineering.

The [cut bound](bounds.md) rejects treating a single common combiner, load socket
or return as renewable merely because its upstream supplies alternate. The first
instrument may leave these anchors fixed and report that scope honestly. To renew
them, compare a second load-side attachment or whole-service migration before
adding complicated mechanisms. The spacecraft architecture remains open.

## Physical reference and limits

TI's LM74800EVM-CD guide **SLVUBU3A, October 2020**, provides a concrete reference
for local ideal-diode control followed by a switched output. Its schematic was
visually inspected. The common-drain intermediate node and switched output are
different electrical points. The guide's nominal application is automotive;
it establishes neither spacecraft suitability nor CARTAN performance.

The LM7480 datasheet **SNOSDD8, December 2022**, states that the intermediate
always-on node can remain supplied through a body diode during shutdown. This
rules out using that node as proof of isolation. Its output slew control and
MOSFET safe operating area require analysis; they are not a complete short-circuit
current-limiting design. No gate command proves removable connectors de-energized.
See [source scope](sources.md) for what has and has not been read.

## Requirements that must close before hardware selection

| Requirement | Evidence needed; present status |
|---|---|
| Useful service | Freeze the input stream, expected outputs, acquisition requirement, maximum output gap and allowed degradation. CPR-0 is a reference; no workload trace has been measured for this circuit. |
| Electrical envelope | Load input range, peaks, inrush, transient tolerance, both conductor paths, cable drops, upstream limits, bus capacitance and backfeed through data/measurement leads. Unknown as an integrated system. |
| Independence and fault envelope | Separate path sources/controls where required; identify common return, combiner, load input, cooling and control dependencies. Specify planned-only and one-additional-fault variants separately. |
| Removal isolation | Two-sided boundaries, discharge and voltage/current observations; qualified connectors and strain relief. Electronics can remain back-powered from a live common output even when source input is off. |
| Geometry | Cassette envelope, tool approach and extraction swept volume, connector mating order, cable bend/strain, retention, stable support during removal. No dimensions or torque values selected. |
| Thermal behavior | Worst surviving-path dissipation, transient MOSFET stress, connector heating and heat rejection during removal. Ambient bench cooling is not a spacecraft thermal test. |
| Commissioning | Full service plus replenishment/inrush demand, failed-start branch, abort duration and reserves, complete replacement path acceptance before releasing the old one. |
| Control authority | Local protection must remain effective during supervisory replacement; define who may isolate each path and how stale commands are fenced. Do not add a consensus system without a demonstrated need. |
| Measurement | Synchronized load-voltage/current and service-output traces, isolation observations, calibration/uncertainty, event timing and retained raw data. Sample rate must resolve the governing transient; no arbitrary rate is supplied. |
| External support | Laboratory supplies, operator/tools, replacements, fixture, data sink and instruments are explicitly external. Their support is neither free nor recursively renewed by this experiment. |

## Minimum sequence to finish designing

G0 establishes useful service and independently checks each support path under the
full admitted obligation. G1 changes a functional component while the declared
essential service continues. G2 replaces active utility A while B supports it.
G3 replaces B while commissioned A′ supports it. G4 executes another useful
physical change using B′; it must exercise the renewed support rather than merely
report that a part was installed. The f=1 variant needs the additional independent
path or a separately justified reserve/migration construction.

Specify what service survives G1: one nonmigratable acquisition device cannot
be replaced without a service gap unless another device supplies that function.
Do not quietly substitute continued processor power for continued useful output.

Include failed commissioning, ambiguous isolation, harmful change, restoration
and an unsuccessful next operation. No withdrawal proceeds on unresolved evidence.
A failed run remains a failed run; restoration does not erase it. Stop conditions
and quantitative acceptance limits must follow the chosen workload and component
limits, including uncertainty. They have not yet been fixed.

Compare optimized conventional redundant providers, a shared temporary utility,
external temporary support, dual-service migration and whole-platform replacement
with equal obligations, fault family, information and accounting. Report installed
mass, standby/operating energy, usable reserve, access volume, useful output,
commissioning/repair time, external support and lifecycle costs. No price or mass
ranking is possible with the present missing data. Include interruption-tolerant
service as a separate requirement case, not an unfairly weakened competitor.

The next decision must either close a bounded physical construction or explain
which obstruction forces a different architecture. It must not promote this
candidate merely because the alternating-renewal abstraction permits it.
