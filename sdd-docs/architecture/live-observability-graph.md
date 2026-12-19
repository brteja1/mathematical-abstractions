# Free-form graph and stable viewport

Gate: LIVE-VIEW-010, after LIVE-GRAPH-009. Specification revision 10, R29–R31.
Supplied: free-form project dependency graph, visible edge direction, and no
automatic viewport changes while browsing. Agent choices: bounded deterministic
layout, cached topology, live statuses, explicit Update graph and unavailable
removed nodes. Ordinary Refresh retains the view.

R29 → projectLayout and drawOverview; R30 → SVG target markers, distinct
containment styling and edge inspection; R31 → projectView, scroll restoration,
updateGraph and the pending-change message. Backend and task work canvas
semantics remain in force.

Mapping, plan and review: ../formal-reasoning/live-observability/graph-design.md.
Whole-set arguments: graph-consistency.md and view-consistency.md in that folder.
Test rationale: graph-checks.md. Complete logs, browser fixture, DOM, screenshots
and fingerprints: evidence/graph-revision10/. Browser at desktop/narrow widths
checks directions, cyclic/parallel links, scroll and coordinates across HTTP
refresh and task switches, held topology and explicit updates. Mandatory AI
check results are retained in result.json there.

Evidence kinds: direct specification argument, finite browser/unit tests and
same-agent source review. No compiled proof, independent review, optimal layout
or timing guarantee. No catalog, Lean, dependency or skill-policy edits.
Status: implemented; final check results are in the linked receipt.
