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
