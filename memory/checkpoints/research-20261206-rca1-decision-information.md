# Research checkpoint: RCA-1 decision-specific information

6 December 2026. Research lane, `research/architecture`; HEAD remains
`4dacd8be69ce7ad1a9abba0ee1af8926f4fbaaa9`. Daniel explicitly authorized autonomous
continuation of the reviewed direction. The bounded desk-research block is complete;
the physical G0/G1 gates, hardware program and long-term mission are not complete.

## Artifacts and findings

- [ADR-007](../../research/decisions/ADR-007.md), written before implementation:
  scope, alternatives, physical/software boundary, resource limits and falsification.
- [RCA-1 overview/results](../../research/successor/rca1/README.md),
  [requirements/error-budget packet](../../research/successor/rca1/PACKET.md), and
  [mathematical specification](../../research/successor/rca1/MATH.md).
- Standard-library rational calculator, exact illustrative cases and separate
  forward-equation test formulation in `research/successor/rca1/`.
- [Result](../../research/successor/rca1/result.json),
  [verification record](../../research/successor/rca1/verification.json), and
  [source receipts](../../research/successor/rca1/sources.json).

Use Astrobee's publicly documented payload architecture as an engineering reference.
Mechanical drawing A9SP-1500-M501 revision A is historical; inspected public software
is pinned to `bf43a42d5f89bf0679e51ab25e7a9b7800313e9c`. No particular installed
unit, accepted modification, partnership or flight access is established. Review
scopes and dates are in the packet. Public code was read but not run.

The key qualification to RCA-0: absolute inertia can be unidentifiable while
command-to-motion behavior remains sufficient for a particular decision. A physical
load ceiling or disturbance in absolute units can distinguish the same parameter
families. Calibration should follow the requirement. The original scale-symmetry
argument remains correct; its use as a universal need for absolute estimation was
too broad. A dated addendum now points from RCA-0 to this analysis.

For a known positive inertia increment, derive the exact feasible initial-inertia
interval under bounded pre/post response and gain drift. The conventional formula
already uses the information in this model. A hypothetical tighter drift bound
can change an illustrative decision; it is not measured hardware improvement.
Near a singular denominator the interval is unbounded. Unknown gain history,
inconsistent data and zero/out-of-scope increments remain distinct.

## Checks actually run

Twelve unit tests pass, including more than 900 exact membership comparisons with
an independent algebraic formulation of the original forward relation. The same
session wrote both formulations; this is not independent peer review. Two final
runs are byte-identical, SHA-256
`753c519c3568d5c6a876178a678073dcd582341dd427cc1469ff09690c6aff83`.
Each takes about 0.05 seconds, with maximum RSS below 22 MB, within the declared
30-second/256-MiB calculation limits. No probability, physical reliability or
new algorithm advantage follows from test counts.

Source retrievals are sequential. Nine retained response objects total 9,560,145
bytes. One guide response was stopped after 16 MiB plus one sentinel byte and
discarded; no full-guide reading claimed. Combined sampled/retained response
bodies remain below 40 MiB. Hosted web volume is unmeasured. NASA redirect query
parameters were excluded from retained receipts. Three source PDF pages were
rendered and inspected. No dependencies were installed.

Scratch: `/var/folders/fl/_txhnxc90xl00n3xtq0r4nq40000gn/T/cartan-rca1-20261206-3pz9416t`.
Starting byte manifest covers 556 pre-existing tracked and untracked files.
Final preservation/link/JSON checks are in the verification record. Existing
backend/browser/environment suites were not rerun because their implementation
did not change. The new calculation's checks are listed above.

## Preservation and next action

The pre-existing `config/environment.json` edit, earlier admission artifacts,
source review, evidence and v1 contract remain intact. Only named research
navigation/continuity documents and the RCA-0 dated addendum qualify the earlier
record. Previous receipts remain historical rather than being rewritten to match
later navigation changes. No commit, push, deployment, message, purchase, hardware
actuation, new model session or global configuration change occurred.

Next physical admission needs one actual accepted host/payload change dossier:
installed/current controlled revisions, requirement owner and thresholds, complete
ordinary logs, independent reference, calibration relation across changes and the
real conventional workflow/cost. The packet makes these gaps concrete; it does not
invent them. First ask whether the required decision needs absolute scale. Then
compare existing procedures, behavioral assessment, known-reference calibration,
direct sensing and passive constraints under equal information and real burden.

Do not escalate to a new observer, flight adapter or proprietary connector merely
because this calculation runs. Keep the four-arm physical study proposed, the
retention observer parked and the previous negative/null results unchanged.
