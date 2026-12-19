# Left-to-right project layout
Gate LIVE-LTR-014; specification revision 14, R39–R40. Supplied: dependency
columns, separate row bands and compact cycle groups, with viewport and polling
behavior retained. Agent choices: iterative directed group traversal, maximum
incoming-path level and marked cycle frames. No new dependency.

R39 maps to projectLayout and cycle frames in drawOverview. R40 maps to the
existing cached drawing and navigation state. Sorted paths and linear graph
passes replace circular placement. Exact nodes, edge IDs, types and origins
stay unchanged. Cycle-internal arrows need not point right.

Mapping, direct consistency argument, test rationale and impact:
../formal-reasoning/live-observability/ltr-design.md and ltr-consistency.md.
Fresh tests cover all 512 directed three-node graphs using an independent
reachability oracle, branching levels, parallel edges, reversed input order,
non-overlap, empty/singleton and a 5000-node chain. Chrome checks at 1280/600
cover navigation and retained state; the branching/cycle preview was reviewed.
Full regression result, inputs and logs: evidence/ltr-revision14/result.json.
Prior placement evidence is historical. Same-agent review and finite tests do
not prove optimal crossing count, frame time or all browser behavior.
No backend, catalog, Lean, capture policy or pin change applies.
