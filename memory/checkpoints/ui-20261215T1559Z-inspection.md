# Spacecraft inspection · 15 December 2026, 15:59 UTC

Daniel confirmed the [entry fix](ui-20261215T1528Z-entry.md) before this
work. The [decision](../../frontend/docs/ADR-UI-026-inspection.md) uses
the floating Nisayon studies as a reference. CARTAN keeps its entrance,
camera, white type and research boundaries.

Production source `d1b9da2` supersedes `f0aaa0b`. The [release record](../../frontend/qa/inspection-20261215/README.md)
covers the deployment, rollback, paired renders, source, comparison and
live testing. Indexed geometry and shadow reuse at `1c67f38` preserved 25
frames in both engines before detailing. The final model has smaller
initial uploads and fewer draws per orbit. More detailed moving parts
submit more triangles on a change of shape. No device speed claim follows.

The part arrows preserve isolation. Research carries selected components
into Assembly. The Research globe reuses the stationary grid. The updated
entry, controls and install paths passed Chromium and WebKit emulation.
WebKit also reopened both applications after a network cut. The local
comparison is `output/CARTAN-Inspection.html`. The two standalone review
copies were refreshed. Next confirm on physical devices if available.
The [search follow-up](ui-20261215T1514Z-research.md) is independent.
