# UI 023 · Controls over the film and observatory

15 December 2026. Daniel reported blue flashes while entering the laboratory
and requested more visual controls without gray backplates or excess headings.
This continues the production interface in [UI 022](ADR-UI-022-release.md).
The previous production deployment is `dpl_9gV9SEUzm7muE767J1y7zFdx2J8R`.

## Observation and decision

The existing blue-tinted hover treatment was visible on the opening link.
On a cold navigation from the film, WebKit also reported color transitions
starting at rgb(5, 5, 238) on all four links, including Laboratory, and a
nearly opaque gray background transition on the film button. Chromium did
not reproduce that second problem. A selected paragraph was a separate state.
Do not mask the document or delay showing it until the model downloads.
Set first-paint colors directly, avoid interpolating native colors into the
page, keep selection neutral, and scope movement to the glyphs.

The 15 December Nisayon Thing and home studies use small drawings, short
captions and unboxed controls around a dominant subject. Keep CARTAN's own
film, lockup, timeline, viewing angle and research identity. Use original
inline line drawings with visible names for unfamiliar destinations. Keep
familiar tools compact with accessible names. An optional clear view gives
the model more room and preserves the selected study, camera and time.
Restore controls in one action or with Escape. Keep the illustration label.
Do not duplicate pages or create a second renderer. The alternative of hiding
all controls on a timer loses discoverability and keyboard predictability.

## Bounds and tests

No new dependency, font, media, scientific input, route or tracking. Preserve
the existing URL and offline installation contracts. Use one browser at a time,
a single local build at a time and under 120 MiB additional scratch storage.
Reject visible blue or gray load transitions, rectangular button backing,
controls inaccessible by touch or keyboard, a changed film or result, missed
targets, lost context on return, broken no-WebGL operation or a mixed cache.
Check the cold and installed paths in Chromium and WebKit, narrow, landscape
and desktop layouts, keyboard focus, reduced motion and contrast over the
film. Rehearse an upgrade from the previous worker. Use the protected staging,
alias check, promotion and public verification sequence in UI 022. Keep
deployment and local review artifacts separate and retain a dated receipt.

## Additional rejection during rehearsal

An immediate capture after toggling comparison sometimes showed the divider
without the spacecraft. The former resize observer assigned both WebGL canvas
dimensions before requesting the next frame. Instrumentation caught two
dimension writes without a draw in the same task. Move the buffer change
into the draw itself. The observer requests one frame. Retain the pixel
budget and check that the renderer remains idle when nothing moves.
