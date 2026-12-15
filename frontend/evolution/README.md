# CARTAN Observatory

The original video entrance remains at /. Laboratory opens /evolution/. Select
a stage, drag the comparison, pick a component or follow its analytical question.
The drawing is an illustration in arbitrary units. The three calculations read
a separate, immutable research projection. See [UI 021](../docs/ADR-UI-021-evolution.md)
and [UI 022](../docs/ADR-UI-022-release.md). Earlier cases and deep links remain.

## Component inspection

Select a leader or step through the available components with the arrows
beside the selector. Isolation stays active between parts. Research opens
the selected component in the associated configuration. See the
[entry decision](../docs/ADR-UI-025-observatory-entry.md) and
[rendering decision](../docs/ADR-UI-026-inspection.md) for the matched
preview, reusable shadow maps and projection limits. The
[comparison](../qa/inspection-20261215/README.md) includes replay commands.

## Reproduce from the project root

```sh
npm ci --prefix frontend/evolution --ignore-scripts --no-audit --no-fund
package="$(mktemp -d)"
python3 -B frontend/release/build_site.py "$package" --evolution-release
python3 -B frontend/release/verify_package.py "$package"
node --test --test-concurrency=1 frontend/tests/*.test.mjs
python3 -B -m unittest discover -s frontend/tests -p test_release_identity.py
python3 -B frontend/qa/evolution-serve.py "$package" --port 4741 --withdraw "$package/withdraw"
```

Use a second local shell for QA with Playwright and a compatible engine on
the module path. Set CHROME to the local Chromium executable. The test runner
uses fresh browser storage. Run engines in sequence.

```sh
node frontend/qa/evolution-browser.cjs http://127.0.0.1:4741/
ENGINE=chromium node frontend/qa/evolution-mobile.cjs http://127.0.0.1:4741/
WITHDRAW="$package/withdraw" ENGINE=webkit node frontend/qa/evolution-mobile.cjs http://127.0.0.1:4741/
```

The last command closes the local server's responses during offline checks.
Only the HTTP rehearsal omits the production HTTPS upgrade directive. See the
sealed release for actual headers. Never upload this source directory, receipts,
or development dependencies. Only the generated prebuilt static output belongs
in the project. Its license file accompanies the local Three.js modules.

The installed root application saves its front door, the research article and
the observatory with its calculations for offline reopening. The film, external
references and older pages require connectivity. The original upgrade
walkthrough retains its own installation. The app respects data saving, has
a no-WebGL comparison and diagram, and never requests push permissions.
Desktop and mobile emulation do not establish native Home Screen behavior.

## Portable review copy

The [production record](../qa/inspection-20261215/README.md) identifies the
exact package source. From a verified package, the review tool writes a new
file outside that package. A copy includes the film and works without a server.
Navigation to other documents uses canonical online addresses.

```sh
python3 -B frontend/qa/evolution-portable.py "$package" output/CARTAN-Observatory.html
node frontend/qa/evolution-portable.cjs output/CARTAN-Observatory.html
```

## Floating controls

[UI 023](../docs/ADR-UI-023-floating-controls.md) keeps the film and adds
unboxed controls. Use the four corners in the camera tools to expand the
view. Select the same control again or press Escape to return. Framing stays
local to this view. The selected study, camera and comparison stay in place.

For a cold navigation test, run `frontend/qa/evolution-paint.cjs` with Node
and each of `ENGINE=chromium` and `ENGINE=webkit` against the loopback site.
The test delays the stylesheet and samples actual paint transitions. The
companion `evolution-film-contrast.cjs` uses pngjs to check white controls over
a white test frame with the shipped shading. Run `evolution-upgrade.cjs` with
two package directories, first the 9c63761 release and then the new candidate,
to check waiting, activation, cache replacement and offline return. All three
tools use the same separate Playwright installation as the mobile suite.
