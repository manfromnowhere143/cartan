# CARTAN Research · 15 December 2026

[Film entrance](https://cartan.danielwahnich.dev/) ·
[Research](https://cartan.danielwahnich.dev/research/) ·
[Mission](https://cartan.danielwahnich.dev/research/#mission) ·
[Findings](https://cartan.danielwahnich.dev/research/#findings) ·
[Proposed ground test](https://cartan.danielwahnich.dev/research/#ground-test)

The opening film and its center links are unchanged. Research now opens an
article with a rotating Earth, component inspection, two interactive studies,
a proposed test and links to the original records. The upper-right controls
switch between Research and Laboratory. Notes retains the former Observatory
record and its original URL. The upgraded presentation leaves the analytical
results, limitations, conventional tie and unperformed test intact.
[Decision and sources](../../docs/ADR-UI-024-research-reading.md) ·
[Changed files](changes.json).

| Scene | Desktop Chromium | Mobile WebKit |
| --- | --- | --- |
| Orbit | [Desktop](desktop-top.jpg) | [Phone](mobile-top.jpg) |
| Mission | [Desktop](desktop-mission.jpg) | [Phone](mobile-mission.jpg) |
| Time budget | [Desktop](desktop-findings.jpg) | [Phone](mobile-findings.jpg) |
| Contact change | [Desktop](desktop-eca-1.jpg) | [Phone](mobile-eca-1.jpg) |
| Proposed ground test | [Desktop](desktop-ground-test.jpg) | [Phone](mobile-ground-test.jpg) |
| Sources | [Desktop](desktop-research-sources.jpg) | [Phone](mobile-research-sources.jpg) |

The captures show the local release at 1440 × 900 and 390 × 844 with motion
reduced. The [dial detail](dial-detail.jpg) shows Chromium rendering the
graduations after moving their stroke attributes into the SVG definition.

## Input and updates

WebKit focused the first native dialog control after a click or tap, painting
a 2 px white outline on both film close buttons. [Before](focus-before.txt) ·
[After](final-focus.txt) · [Production](live-focus.txt). The standalone pages
now use the same input policy as the main shell. The new regression checks
both film players, the source dialog and the independent upgrade walkthrough.
It covers focus after a tap, switching to keyboard, Escape, focus return and
zero-count activation. Forced colors were checked in Chromium. WebKit uses
Option-Tab to include buttons with the test machine's keyboard preferences.

The root worker verifies 56 entries totaling 4,214,664 bytes. Opening the
walkthrough also installs its independent 11-entry cache. On update, open
studies keep their original version. Close every CARTAN tab and installed app
window before reopening. The film and outgoing references require a network
connection in the installed app. Both separate HTML review files include the
film and passed disconnected Chromium tests.

[Local tests](loopback.txt) covered installation, the previous live worker
waiting and updating, a new offline tab with the server unavailable, 3D
fallbacks, keyboard, touch, reduced motion and no-script reading. [Public
checks](public-browser.txt) covered both engines at 11 viewport sizes plus
Chromium installability and offline reopening. WebKit's automated offline
switch failed a live navigation with an internal error. The independent
[connection test](webkit-offline.txt) loaded production over normal HTTPS,
closed all browser connections to CARTAN, proved an uncached request failed,
then opened a fresh tab and exercised both installed scopes successfully.
Physical phones, a native Home Screen launch and assistive technology remain
separate acceptance checks.

## Release

[Release receipt](RELEASE.json) · [Source manifest](release-manifest.json) ·
[Test totals](test-summary.txt). Commit `081a2e20604399ae6fd96dfb8bf034f595a58c2f`
passed 83 Node and 7 release-identity tests. All 16 negative fixtures were
rejected. The package contains 90 files, totaling 13,724,732 bytes. It passed
[826 static assertions](package-verification.json) and [418 protected
checks](candidate-http.json). After rechecking the old alias, the same prebuilt
deployment `dpl_5QmwhiSqY3eXcoWXt4Likqv1FUzU` was promoted. The domain
resolved to it and [594 anonymous checks](public-http.json) passed across
126 requests, including canonical redirects, two media ranges and nine
deliberately missing paths.

The [previous release](../controls-20261215/README.md) remains available at
`dpl_enzJgAHADrd2CUxpJoPH4MQHKKbY`. For rollback, first verify the project
and current alias, then restore that deployment. Verify the public bytes and
test adoption by installed clients again.

## Replay

Build from the clean source commit above with the [release guide](../../evolution/README.md).
Use the loopback server there, a separate Playwright installation and the
local Chrome executable. Run engines in sequence.

```sh
ENGINE=chromium node frontend/qa/research-browser.cjs http://127.0.0.1:4741/
ENGINE=webkit node frontend/qa/research-browser.cjs http://127.0.0.1:4741/
node frontend/qa/film-focus.cjs http://127.0.0.1:4741/
node frontend/qa/evolution-upgrade.cjs "$previous" "$package"
python3 -B frontend/qa/research-portable.py "$package" "$review/CARTAN-Research.html"
node frontend/qa/research-portable.cjs "$review/CARTAN-Research.html"
```

The [connection test](../research-webkit-offline.cjs) checks the public
deployment only. Its loopback tunnel is limited to that browser process and
the CARTAN host. It requires the cache counts for this release.

## Search

[Search Console readback](search.json) covers the verified domain and
CARTAN URL prefix. Both accepted the revised [sitemap](https://cartan.danielwahnich.dev/sitemap.xml)
with HTTP 204 and reported processing complete, ten URLs, zero warnings
and zero errors on follow-up. The ten canonical pages have unique titles
and descriptions with a common author and research project. Research and
the upgrade walkthrough use social previews captured from their own
illustrations. The walkthrough's material navigation and metadata change
is reflected in its modification date.

Inspection confirmed the home, Research, upgrade walkthrough and Evidence
URLs were indexed. Those crawls predate this release. The legacy Laboratory
was discovered. The inspection API had no indexed result for Evolution,
Interruption, Comparison, Sources or Vision. The earlier [browser check](../evolution-20261215/search.json)
showed Evolution discovered and an exhausted manual indexing quota.
No additional manual requests were made. Check crawl dates again before
claiming that Google serves these revisions.
