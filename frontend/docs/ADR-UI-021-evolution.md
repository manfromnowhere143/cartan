# UI 021 · One observatory through time

15 December 2026 · Local design decision, before implementation. Base `031bf3b`
includes the recovered Research and Laboratory, the public science at `4fc3d17`
and UI 020. This candidate owns a separate worktree. No changes to the live
site, original assets, engineering contracts or scientific packets.

## What merits a design

[ADR-009](../../research/decisions/ADR-009.md) requires two kinds of change.
An improved instrument uses more of something. The services it relies on may
themselves need replacing before the next improvement is possible.
[ADR-014](../../research/decisions/ADR-014.md) adds the need to know where the
instrument points after a handover. A powered instrument can produce unusable
observations. The next useful comparison would measure usable, calibrated
observations delivered on deadline through two upgrades, a support renewal
and a failed commissioning attempt. Charge both designs for interruption,
external help, delivery, spares, power, mass and total cost over the same
horizon. A cheaper fixed or replacement system meeting all obligations wins.

There is no evidence for ranking entire teams. [Hubble SM3B](https://science.nasa.gov/mission/hubble/observatory/missions-to-hubble/servicing-mission-3b/)
already combined improved imaging, array replacement, complete shutdown for a
new power controller and a cooling retrofit. [NASA's iSAT study](https://science.nasa.gov/science-research/science-enabling-technology/technology-highlights/in-space-telescope-assembly/)
considered retaining assembly equipment for later servicing. [SpaceX's account](https://starlink.com/updates)
describes adding newer satellites to a working network. Compare replacing and
migrating useful service, including allowed outages, before assuming an individual
body must persist. [Kampert's thesis record](https://dspace.mit.edu/entities/publication/1b3b2466-94a7-418c-9879-d4477972a6a9)
already considers uncertainty and the value of servicing options (abstract only).
[Vinod et al., Theorem 1 and §IV](https://merl.com/publications/docs/TR2021-148.pdf)
construct conservative abort conditions under uncertainty for rendezvous.
This is a precedent for explicitly testing recovery, with different dynamics and
assumptions. None of these sources validates a CARTAN apparatus. Reviewed 15 Dec.
The original handoff's missing transcript, vendor recovery details and clearances
remain unresolved. No private competitor data are assumed.

## Experience and evidence

Reviewed all 12 audited input sizes and digests. The November deck established
the palette and physical subject. Its first retention problem is available
through the existing instrument. The appendix's catastrophic-failure criterion
has been superseded. Screens from the 15 December Nisayon Thing assembly and
support study, Ricci motion comparison and Brain 01 show why one stable camera,
projected labels, an explicit baseline and native controls work together.
No Nisayon geometry, code, records or runtime are used.

1. Open on the imaging spacecraft. Move between the initial configuration,
   a processing change, renewed heat rejection and a subsequent payload change.
   Use a single time control and preserve the camera. These are proposed
   configurations. The interpolation is an exploded illustration, with no
   implied trajectory, elapsed time, manufacturing dimensions or test result.
2. Inspect the assembly. The rendering and callouts share coordinates. Let a
   reader select by name, isolate a part, change camera and reassemble. Keep
   the proposed additions distinct from the existing prepared-module fixture.
3. Test an assumption. Compare completion with the alternative abort in
   [ECA-2](../../research/successor/eca2/README.md). Separately, change the
   material comparator from aluminum to graphite in the
   [thermal comparison](../../research/foundations/physical-support/RESULT.md).
   The ideal mass advantage changes sign. Never infer a hardware winner.
   Geometry supplies no inputs. Keep sources, missing measurements and earlier
   records available. The two calculations describe different constructed cases.

## Alternatives and constraints

The existing SVG has a useful no-GPU path. It cannot show the proposed assembly
in section with consistent occlusion, materials and picking at arbitrary angles.
A film alone cannot keep the same viewpoint across configurations. Keep the
original film accessible. Use one lazily loaded WebGL2 study with pinned Three.js
0.186.0, native HTML, local assets and static fallback. Use a conventional
raster renderer with local lighting, bounded pixels and no idle animation.
WebGPU would add a second compatibility path without a measured need.
No new backend, root dependency, shared route, service worker or UI v2 contract.
An isolated preview layers the new entry on the existing verified research build.
A release still needs separate review. Source data remain read-only.

One local worker. Keep new build inputs, staging and QA under 200 MiB beyond
the checkout, including temporary dependencies. Use one browser engine at a time.
Target under 1.5 MB for the critical opening and 8 MB compressed for the study.
Check keyboard, narrow and landscape views, motion opt-out, fallback, URL
restoration and idle work. Reject a design that depends on animation to read
a result, clips an essential action, uses the drawn model as a sensor, changes
a pinned result, hides a cheaper comparator, or loses the existing case links.
No mobile hardware, qualification, live deployment or comparative speed claim.
