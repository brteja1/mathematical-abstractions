# Live observability — revision 1

Source: user approved the planned live browser and R1–R8 mapping on 2026-12-19.
Revision 0: static snapshots, optional span capture and check archives only. These
interfaces and assurance authority remain in force. This extension adds a separate
explicit work-item stream and a local browser. It does not change skill policy.

## Supplied requirements

- R1: Show planned, running, blocked, completed, failed and cancelled work items.
  Keep evidence status and recording origin separate from work status.
- R2: Show prerequisites for each plan revision. Reject missing prerequisites and
  cycles. Starting work requires completed prerequisites in that revision.
- R3: Record identified transitions and handoffs with a reason. Preserve retries
  and earlier plan revisions. A retry returns failed or blocked work to planned.
- R4: Keep an ordered audit stream. Show full records and capture gaps. Do not
  infer missing work, verification, authenticity or successful completion.
- R5: Refresh the browser from retained data while work proceeds. Show connection
  failure; retain the last good display. Recovery reloads state without duplicate
  application. A browser request cannot run task checks or change work state.
- R6: Support opening before capture, during work and after completion. Missing
  history remains unknown. An unclosed start is recorded running with current
  activity unknown; a process crash does not imply completion or failure.
- R7: Show explicit causal predecessors only. Stream order means recording order;
  wall-clock timestamps do not prove causal order across writers.
- R8: Each displayed work state comes from one validated stream prefix. Never
  include an event without its referenced causal predecessor. Concurrent writers
  serialize appends; corrupt suffixes remain gaps and are not silently repaired.

## Agent-selected implementation assumptions

- One local repository, multiple explicitly selected task folders. Loopback-only
  read-only HTTP service. No automatic discovery, remote publishing or host hook.
- Finite JSON-serializable plans and event files on a local POSIX filesystem.
  IDs are nonempty strings; equality is exact string equality. Dependencies and
  event references use IDs, not labels. Each revision has unique work-item IDs.
- Full polling replaces the browser model; default interval is two seconds. This
  is a scheduling interval, not a latency or availability guarantee. The filesystem
  and browser can delay responses. No multi-host snapshot algorithm is promised.
- Plan revisions introduce planned items. Transitions: planned→running/cancelled;
  running→blocked/completed/failed/cancelled; blocked→planned/cancelled;
  failed→planned/cancelled. Completed/cancelled are final within that revision.
  A replan retains earlier revision history and starts a new set of planned items.
- Explicit command use authorizes recording for that selected task. Building the
  observer does not enable automatic recording of this development session.
- Existing capture and current assurance receipts remain separately available in
  the browser. Work completion never sets a check to passed. Stream declarations
  use agent-declared or reconstructed origin; tool-observed evidence remains in
  the existing capture interface. No tamper-proof or transactional cross-file audit.
- Empty plans/tasks are valid. Invalid commands leave the stream unchanged.
  Readers show the longest valid prefix and a diagnostic for a malformed suffix.
  Writers refuse a damaged stream. They use the existing task capture lock.

## Required scenarios and validation

Empty task; initial plan; dependency block; start/complete; failed attempt/retry;
blocked/replan; parallel handoffs; late browser open; repeated refresh; disconnect
and reconnect; incomplete start; concurrent appends; malformed/partial suffix;
browser injection text; missing existing evidence; unsupported schema.

Whole-set consistency is checked by a constructive model in the task consistency
argument after the specification checkpoint. This is a specification decision,
not an implementation proof. Implementation and browser evidence remain separate.

## Revision 2 — canvas display (2026-12-19)

Source: user requests a white background, simple colors, a graph of all work,
context titles, and task details on click. Revision 1 above is retained.
R1–R8 remain in force. No recording policy changes.

- R9: Use a white page and a light canvas. Use distinct simple colors and visible
  status text for completed, running, planned, blocked, failed and cancelled work.
- R10: Place the graph before secondary work lists. Always include every work item
  in the selected current plan, regardless of the list status filter. Allow scrolling
  for large plans. Earlier plan revisions remain in audit history (R3). Empty tasks
  show an explicit empty state; do not invent work.
- R11: Use the first level-one heading in the selected task README as its context
  title, with the task folder name as fallback. Work-node titles use plan labels.
  Treat all titles as plain text. This fallback rule is an agent design assumption.
- R12: Clicking or keyboard-selecting a node opens readable details: status,
  dependencies, origin, evidence status, and that item's transitions and handoffs
  in the current revision, including reasons and times. Keep full JSON available.

Required added scenarios: mixed statuses; filter cannot hide graph nodes; long
labels; click and keyboard details; title fallback; empty task; narrow viewport.
These clauses replace the prior visual layout only. They do not change state
transitions, polling, causal ordering, prefix validation, or assurance authority.

## Revision 3 — busy ports (2026-12-19)

Source: user requests the next available port when multiple project browsers run.
R1–R12 remain in force. Each service still reads only its selected task folders.

- R13: If binding the requested nonzero port fails with address-in-use, try
  successive port numbers through 65535. Use the first successful bind. Report
  the actual URL. Do not stop or reuse another service. Bind directly at each
  attempt, with no separate availability probe. Keep loopback and Host checks.
- R14 (agent boundary policy): Port 0 retains OS-selected allocation. Reject
  ports outside 0–65535. If no candidate binds, report an error. Errors other
  than address-in-use stop the search and remain visible. No wrap to lower ports.

Required scenarios: free port; one or multiple occupied ports; two isolated
services; OS-selected port; invalid ports; exhaustion; permission failure.

## Revision 4 — browser name (2026-12-19)

Source: user requests the name “Task observability browser”.
- R15: Use “Task observability browser” as the default document title and
  initial heading. After task selection, keep the context heading (R11) and
  use “CONTEXT · Task observability browser” as the document title.
R1–R14 remain in force. This wording change does not affect recording or serving.
