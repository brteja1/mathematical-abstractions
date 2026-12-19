# Compact project graph

Gate LIVE-COMPACT-011, specification revision 11 R32–R33. Supplied: smaller
nodes and a lightweight rendering algorithm. Agent choices: component traversal
and circular placement, 152 by 38 pixel nodes and retained SVG during polling.
R1–R31 remain; the prior force-layout choice is replaced.

R32 → projectLayout and compact node drawing. R33 → projectView.svg/nodes and
updateProjectNode. Source/target, task selection, keyboard access, full details,
status updates, retained topology and viewport remain.

Mapping, complexity rationale, review and test oracle:
../formal-reasoning/live-observability/compact-design.md. Whole-set argument:
compact-consistency.md in that folder. Complete browser and AI logs, input
hashes and result receipt: evidence/compact-revision11/. Browser tests cover
SVG identity, geometry, direction, held updates, cycles and a 1000-node layout.
Finite tests and same-agent review do not establish optimal crossing or a fixed
frame time. No graph-record, Lean, pin, skill-policy or backend change.

Measured layout-only median: 1.512 ms for a 1000-node chain over five runs
on the local Node runtime. This excludes DOM work, network and paint; it is
not a frame-time guarantee. The browser identity/viewport checks passed at
1280 and 600 pixels. Full AI regression status is in the final result receipt.

Final check: make -s test-ai exit 0; 112 tests in eight suites, one pinned
Lean runtime check skipped. Two compact browser cases pass. Same-agent review
found no blocking defect in the mapped scope. The interrupted run remains
historical. Final inputs and log hashes are in the linked evidence folder.
