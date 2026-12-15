# UI 025 · Keep one camera on entry to the Observatory

15 December 2026. Daniel reported a flash from Research to Laboratory and
provided a 60 fps phone recording. The route goes to /evolution/. Four
changes of pose occur near 2.88, 4.97, 6.98 and 9.08 seconds. At 4.950 s the
telescope region correlates at 0.961 with the still from the deployed build
and 0.566 with the compact render. At 4.967 s those figures are 0.605 and
0.954. This is a comparison of screen pixels only. Keep the operator's
recording private and outside the repository and release.

## Cause and controlled checks

The only loading image was made on a 1520 × 1020 canvas using the wide
43°, 32° camera. A compact stage adds 10° of azimuth and 5° of elevation.
The site also independently faded the image out and the model in over 350 ms.
Disabling document transitions alone kept both angles. Removing just the
opacity transitions changed the double silhouette to a cut between poses.
Removing the initial still eliminated the first angle, leaving a blank during
slow loads. The document transition additionally blended the outgoing small
spacecraft and incoming full-size one. The full-screen fade is independent
of the wrong camera. Prior color and steady layout checks missed this.

## Decision before implementation

Retain the approved interactive camera and size. Generate matched entry
images from the existing renderer for both projection envelopes. Choose by
the same measured stage dimensions as the live camera. Replace the image
atomically in the callback after the first successful draw. Use one visible
spacecraft layer before and after the swap. Keep old stills for unsupported
devices, no-script use and context loss. Skip the generic loading pose on
unrelated deep links. Keep the shared destination animation while preventing
the old and new page illustrations and text from blending. Respect reduced
motion. No fixed loading timeout, forced wait, new framework or video.

## Limits and rejection

One local browser or build at a time. At most 120 MiB of scratch space for
the investigation and release, less than 5 MiB of verified root worker files
and 31 MiB for the site. Render locally from the same scene. Preserve
scientific data, film, routes, metadata, settings and separate app scope.
Check the actual handoff under withheld graphics scripts, both engines,
phone and desktop, camera boundaries, fallback, keyboard, gesture, history,
offline adoption and production. Reject a mismatched pose, doubled craft,
blank handoff frame or changed final camera. Compare the reviewed build
to the current alias before promoting it. Retain rollback and the limits of
emulation. A physical phone replay is separate evidence.
