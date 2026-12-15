# CARTAN · Floating controls and first paint

15 December 2026. [Opening](https://cartan.danielwahnich.dev/) ·
[Observatory](https://cartan.danielwahnich.dev/evolution/) ·
[Comparison](https://cartan.danielwahnich.dev/evolution/?step=2&reveal=50)

[UI 023](../../docs/ADR-UI-023-floating-controls.md) and the
[release receipt](RELEASE.json) supersede the presentation and deployment
identity in the [earlier release](../evolution-20261215/README.md). Its
research, search and device limitations still apply. No change to canonical
routes, research records, film bytes or the original logo.

## Changes and checks

- WebKit showed author transitions from native blue on the four navigation
  links and gray on the film control. Chromium also showed the deliberately
  blue-gray rollover on the old Laboratory entrance. The new links and controls
  have no interpolated foreground or backing. A delayed stylesheet test found
  no such tints or transitions on [production](live-paint.txt).
- A resize previously cleared the visible WebGL buffer until the next frame.
  A comparison capture exposed the empty scene. The regression test caught
  both dimension writes. Resizing and drawing now share one callback.
- The opening, camera, navigation and study controls use original inline
  drawings with short labels or accessible names. Four corners expand the
  subject. The same control or Escape restores the previous view.
- A synthetic white film frame exposed low contrast after removing the old
  buttons. Adjusting the shading behind the lockup gave a minimum text
  contrast of 5.47 to 1 across [11 viewport sizes](contrast.json).
  This check excludes shadows. It is a test of these controls only.
- [Browser rehearsal](cold-and-mobile.txt) covered the 320 × 568 timeline,
  landscape and desktop, touch, keyboard, context restoration, no WebGL,
  delayed CSS, cached reopening and the nested app. The Chromium worker
  waited while a prior study remained open. Once activation completed after
  close, a fresh offline tab rendered the new files and same value. A reload
  before activation can still show the earlier version. Physical devices and
  assistive technology remain separate checks.

[Film](chromium-film.jpg) · [Mobile](webkit-orbit.jpg) ·
[Compact layout](chromium-320.jpg) · [Comparison](chromium-compare.jpg) ·
[Expanded view](chromium-expanded.jpg) · [Heat study](webkit-analysis.jpg)

## Publication

Build the [exact inputs](release-manifest.json) at clean commit
`6badbd6a3afb5a3acfe9fe7da3779d72f14219d8` with the
[replay guide](../../evolution/README.md). Its 85 files and routing match
the rehearsal. [748 package](package-verification.json) and
[395 protected checks](candidate-http.json) passed before promotion.
[566 public checks](public-http.json) confirmed the deployment, including
84 normal responses and the error document on nine missing paths.
The custom domain resolved to `dpl_enzJgAHADrd2CUxpJoPH4MQHKKbY`.
The prior verified deployment `dpl_9gV9SEUzm7muE767J1y7zFdx2J8R` remains
available for rollback. Check the current project and alias before restoring
it. A rollback also needs verification of installed clients.

The updated local review copy is `output/CARTAN-Observatory.html`.
The earlier file is retained as `output/CARTAN-Observatory-9c63761.html`.
Both are outside the published package. The updated copy passed a fresh
offline Chromium test with film, model, comparison and alignment.
