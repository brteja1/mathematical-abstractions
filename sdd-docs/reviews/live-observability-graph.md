# Graph and viewport review

R29–R31 map to projectLayout, SVG target markers and projectView. The complete
revision 10 requirement set passed gate LIVE-VIEW-010 before dependent work.
The review follows graph-design.md and graph-checks.md in
../formal-reasoning/live-observability/. Every new clause has a mapped code
path and finite browser check. Current backend and task behavior passed the
mandatory regression suite. No blocking defect remains in this scope.

The graph browser checks include empty, singleton, parallel and cyclic edges,
keyboard inspection, live status, removed tasks, explicit topology updates,
and retained coordinates and scroll after HTTP polling and task switches.
Eight browser cases passed. The full AI suite passed 112 tests in eight suites;
one check needs the pinned Lean runtime and was skipped. Full logs and input
hashes are retained in evidence/graph-revision10/ with result.json.

Evidence is finite testing and same-agent source review. It does not establish
optimal placement, arbitrary graph readability, a timing bound or a compiled
refinement proof. The browser is read-only. Prior template evidence is
historical; no old success receipt is used to verify the new template.
