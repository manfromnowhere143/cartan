# UI 020: bind the existing release to its source

12 December 2026. Local candidate; no deployment or publication.

The public repository omits the current standalone Research page and upgrade
Laboratory. Retained December 10 authoring snapshots and release receipts remain
available locally. The latest snapshot's release manifest matches the currently
served app, Research document and Laboratory document exactly. Source discovery
does not establish original authorship or physical validity.

Recover the changed frontend source, its existing tests and decisions from the
retained `cartan-handoff.iZRT8j/src/frontend` snapshot. Record each input hash before
copying and verify it afterward. Rebuild with the snapshot's `--research-release`
option and compare every public file and routing configuration with its retained
release, then check the public bytes. Preserve the current homepage, scientific
packets, all research lanes and original source snapshots.

Extend the existing builder's receipt with exact source-input hashes, Git base
and clean/dirty state, build options, Python/Node versions, route identity and a
deterministic build identity. A dirty input set must never be labeled a clean
source commit. Verify these bindings as well as the existing package checks.
Resolve package paths once so macOS `/tmp` and `/private/tmp` aliases agree.

Alternatives considered: copying served output would lose authoring provenance;
silently rebuilding old main would omit the current interface; introducing a
second release framework would duplicate the existing verifier. The retained
authoring snapshot plus the current builder/verifier is the smallest inspectable
repair. If exact reproduction fails, report the mismatch and leave live-source
identity unresolved. Do not tune scientific data or redraw the site to hide it.

Validation is bounded to serial local builds, existing frontend/unit checks,
package negative controls, browser inspection and read-only HTTP requests. Two
10 MB packages and a small evidence receipt fit within a 150 MB temporary budget.
No hardware, model, paid job, hosted CI, mobile-device certification or deployment
is authorized by this repair. Package correctness and scientific validity remain
separate: the 1.43 W versus 100 W thermal rejection and the stronger conventional
comparator remain explicit in the research record.
