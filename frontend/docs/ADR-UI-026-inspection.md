# UI 026 · Read the assembly in motion

15 December 2026. Decision before implementation. Daniel confirmed the
[entry correction](ADR-UI-025-observatory-entry.md) on the live site. Keep
that camera, handoff and first film. Compare source f0aaa0b with the
15 December Nisayon reference 454aece6 at 1440 × 875 and 390 × 844.
The useful references are Thing's light across joins, Ricci's anchored
labels, the simple product targets, and the room's separation of fixed
light from moving objects. No sibling assets, runtime or data.

## Observations

On the full configuration a single camera step submitted 109 WebGL draws
in both Chromium and WebKit. 54 went to the shadow buffer. Geometry uploads
during entry totaled 7,794,192 bytes. Separating parts changes shadow
casters. Moving the eye around a fixed assembly does not. The current mesh
builder expands all indexed geometry to individual triangle corners.
The phone assembly has crowded leader lines, especially near the processor
and frame. Selecting another part requires opening a list. An exposed black
disc and flat cooling plate leave little sense of how parts meet.

## Choice

Keep the pinned local Three.js renderer and event-driven drawing. Retain
indices, normals and seams during per-material batching. Invalidate light
space depth for changes in geometry, visibility, separation and tilt. A
comparison must keep its original and proposed shadows distinct. Verify
the cached view against an always-redrawn control at the same pose. Keep
the ordinary case to one 1024-square depth map. Permit one additional map
only during comparison, released on exit. Keep the 2.9 million pixel cap.
No continuous frame loop while still, extra full-screen pass, new dependency
or change to the analytical projection. A second rendering backend would
expand the device matrix without addressing these costs.
See [LightShadow](https://threejs.org/docs/pages/LightShadow.html),
[rendering on demand](https://threejs.org/manual/en/rendering-on-demand.html)
and [WebGL guidance](https://developer.mozilla.org/en-US/docs/Web/API/WebGL_API/WebGL_best_practices).

Detail the optical seat, hinges and imager where separation exposes them.
Tune the reflected light across satin, black coating and polished rims.
Keep the geometry illustrative. Use the existing part registry, anchors
and URL state. Give the part selector simple adjacent controls, keep
isolation through a step, and keep the evidence links bound to selection.
Reduce work on the rotating Research globe without changing the coast
or its orientation. Preserve the open field, white type, still resting
views, film, semantics, paper links, older walkthrough and fallback.

## Acceptance

One local browser or build at once. Keep new scratch under 100 MiB, root
worker below 5 MiB and release below 31 MiB. Reject a slower path on camera
motion by submitted work, any stale shadow, incorrect leader, lost input
or broken switch between Research and Laboratory. Check initial and final
art, split range, rotated presets, comparison, context loss, narrow and
landscape sizes, keyboard, reduced motion, standalone files and offline
update. Measure calls and bytes separately from physical speed, temperature
or battery. Keep the approved release available until a visibly stronger
candidate passes these checks. Do not infer scientific results from images.
