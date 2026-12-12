# UI 015 — One upgrade, one service envelope

## Preview boundary
The new presentation is an opt-in slice at `/laboratory/upgrade/`; it does not
replace or intercept the existing Laboratory or add a production navigation item.
Build a candidate in an empty directory:

```sh
out="$(mktemp -d)"
python3 frontend/release/build_site.py "$out" --upgrade-preview
python3 frontend/release/verify_package.py "$out"
node --test frontend/tests/*.test.mjs
```

The 43 existing assets and page bytes, including the homepage, were compared
with a build without the flag and are unchanged. The preview is separately
hosted with owner-only access. This is not authorization to promote the
Vercel production build or change routing to make the new Laboratory the default.

## Decision
One static, explanatory scene with a selected checkpoint and an optional source
disclosure. The event strip is based on four human-readable checkpoints, not a
recorded time sequence. Abort is an alternative branch. The exact shared state can
be expressed by the URL. No heavy renderer or analytics. The drawing uses
authored SVG; it does not model validated hardware or trajectory.

The source-grounded values are a narrow display projection of the temporary-path
0.4 W/K case in ECA-2. The evidence class is constructed analytical, not physical
or flight. No claim that the model proves the failure of every realization.

The standalone manifest and cache are scoped to the new route. The worker
precaches a sealed version, serves exact checkpoint URLs offline after a
successful first load, and does not intercept the rest of the site. New workers
wait for existing clients instead of mixing revisions. The site build substitutes
a digest over the complete shell into that worker.

## Acceptance record
- 67 unit tests and 645 package assertions passed. The result tuple is tested
  against the original ECA-2 JSON, not another copy of displayed values alone.
- Chromium: first action, next checkpoint, keyboard mode toggle and evidence
  disclosure all worked; links captured the exact stage, assessment and evidence.
- 390×844 and 320×720 CSS-pixel frame checks: no horizontal document overflow;
  first action on the initial 390 view was visible without scrolling; the
  smaller frame allowed selecting the nominal comparison.
- On the final cached Chromium test view, the entire served Laboratory directory
  was withheld after installation. A commission checkpoint reloaded and the
  nominal switch stayed functional. This is evidence for repeat access on that
  test origin, not first-visit offline use.
- CSS-width checks and Chromium are not a hardware iPhone Safari or installation
  test. No real phone home-screen, VoiceOver, or mobile field performance claims.
