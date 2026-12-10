# CPR-0 design screen: useful output before hardware

10 December 2026. Continuation of [ADR-008](../decisions/ADR-008.md) and
[CPR-0](reference-mission-2026-12-10.md). Analytical design work; no simulation,
benchmark or physical result. This screen adds counterevidence rather than
treating the initial component selection as a purchase decision.

## Workload choice and the strongest counterexample

Select the **lossless mode of CCSDS 123.0-B-2**, February 2019 with Technical
Corrigendum 3 dated February 2021, as the first compression workload specification.
The retrieved file is `123x0b2e2c3.pdf`, SHA-256
`a169a5e237a6180b826421704a405f59ac2f1dd318586a19f9330458c4041187`.
Read scope: front matter, applicability and §§2.1–2.3; full predictor/encoder
implementation requirements have not been audited. This selects semantics for
the design, not an implementation or a compliance claim.
[CCSDS record](https://ccsds.org/view/bluebooks/entry/3217/).

Compression output size varies with image content. Therefore the downlink/storage
budget cannot assume a favorable constant compression ratio, and a near-lossless
result cannot serve as the lossless comparator. Actual corpus, complete settings,
code revision, independent decoder and test vectors remain to be pinned before
benchmarking. No library was installed and no test data were represented as flight
telemetry.

The more consequential counterexample is **updating a reprogrammable accelerator
already onboard**. Vorhaug et al. report ground testing and a HYPSO-1 flight test
of an uploaded CCSDS-123 issue-2 FPGA compressor. Their compared configurations
include near-lossless versus lossless coding, different clocks and substantial
memory/latency tradeoffs; their numbers are not a matched CARTAN benchmark.
The operational point is sufficient: a capability improvement need not require a
physical processor replacement. [Author paper, implementation and test sections](https://simenlei.folk.ntnu.no/publications/2024_ESA_Onboard_Compression.pdf).

**Decision:** do not pursue a compression-only replacement product on the present
evidence. Retain compression as a functional calibration workload for the broader
change-assessment experiment. Before claiming mission value, require a workload
portfolio or future capability that cannot be supplied more economically by
software/FPGA updates, initial overprovisioning or another host. A new AI payload
is not automatically that workload; it must pass the same comparison.

This distinguishes a controlled, low-cost research analogue from a validated
first commercial customer. The selected mission remains the instrument host;
the standalone compression business is rejected at this screen.

## Necessary end-to-end capacity check

For a stationary, simplified pipeline, let `I` be incoming raw-data rate, `C` the
processing capacity in raw bytes/s, `rho` compressed bytes/raw byte, and `D` the
available downlink rate. With no selection or changing backlog, delivered raw-data
equivalent cannot exceed

\[
R\leq\min(I,C,D/\rho).
\]

This is an accounting bound, not a spacecraft performance model. Increasing C
cannot improve delivery if another term binds. Real contact windows need cumulative
queue/storage constraints, arrival times and deadlines. Changing `rho` by reducing
fidelity changes the claim. Keeping more images also changes storage, energy and
mission operations. Test the complete useful-output chain.

For CPR-0's internal twofold target, all other limiting capacities must permit the
target. If they do not, the hardware performance target remains a laboratory metric
and cannot be called twofold mission benefit. Preserve both results separately.

## Physical and measurement findings

The inspected NVIDIA r36.5 power/performance documentation describes firmware and
OS thermal throttling, shutdown and overcurrent event information. It explicitly
states that Orin Nano/NX lack the TMP451 sensor used by some other Jetson variants.
Do not copy a generic Jetson telemetry layout into the observation model. Preserve
protective controls and record actual throttling; a nominal requested clock or power
mode is not evidence of delivered operation.
[Platform guide](https://docs.nvidia.com/jetson/archives/r36.5/DeveloperGuide/SD/PlatformPowerAndPerformance/JetsonOrinNanoSeriesJetsonOrinNxSeriesAndJetsonAgxOrinSeries.html).

The public direct URL for thermal design guide TDG-11127-001 v1.5 returned non-PDF
content, so its full requirements were **not read**. Search excerpts were not
promoted into accepted thermal limits. The missing controlled guide and an actual
assembly's characterization prevent closure of a numerical physical budget today.
This does not prevent the reference selection or analytical design work.

## Budget closure table

| Budget | What can be specified now | What remains required before a physical claim |
|---|---|---|
| Functional | Exact lossless reconstruction; deadline-compliant useful output; separate mission and lab capacity | Corpus/code/configuration hashes, actual arrival/contact schedule, baseline bottleneck |
| Power | Port versus whole-cassette accounting, peaks and energy, applied versus commanded mode | Documented board/port limits, measured transients, calibrated logger and shared-source model |
| Thermal | Changed and unchanged-node margins; contact/reinstall uncertainty; shared rejection capacity | Controlled component limits, complete heat paths, boundary characterization, transient and discrepancy bounds |
| Data/timing | Interface integrity, queue/storage envelope, acquisition versus delivery time | Actual link scheduling, timestamp uncertainty and deadline workload |
| Evidence | Explicit dependency scope, invalidation and repeated global checks | Measured applicability over withheld changes and history |
| Economics | Baselines include firmware update, dedicated accelerator, initial headroom, ordinary swap and whole-host replacement | Observed labor/cost/cadence and buyer value; no cost saving is measured |

The remaining unknowns are not filled by a neural surrogate or by assuming the
selected commercial parts behave like a spacecraft in vacuum. A trustworthy
design makes those dependencies visible before manufacturing.

## Next action after this screen

Keep CPR-0 as the selected research reference, and complete its workload portfolio
and controlled thermal/electrical-document review before a hardware commitment.
If conventional firmware/accelerator updates meet the useful requirements, narrow
the first product toward change-assessment software or seek a different physical
upgrade with a documented need. Retain the failed compression-only product premise.
No new request for Daniel to choose a host is necessary.
