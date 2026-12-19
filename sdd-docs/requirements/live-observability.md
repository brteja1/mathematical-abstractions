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

## Revision 5 — canvas space and secondary panels (2026-12-19)

Source: user removes task and work-status selection, requests a larger canvas,
and requests minimizable Recorded Execution Flow and Audit History, closed initially.
- R16: Remove task and work-status selectors. Show all configured task contexts
  as separate sections, with all current-plan items in each canvas and work list.
  This replaces R10's reference to a list filter. CLI task scope is retained.
- R17: Give each canvas the available page width and at least 60vh height, with
  a 460px minimum on desktop and a 360px minimum on narrow screens. Keep
  scrolling for large plans and readable node labels. These sizes are agent
  layout choices for the user's larger-canvas request.
- R18: Recorded Execution Flow and Audit History have keyboard-accessible
  expand/collapse controls. Start both closed for each task on page load.
  Keep the user's open/closed state across polling. Expanded panels retain
  existing record details, history search and ordering.
R1–R15 remain in force except for the selector/filter wording above. R11 and
R15 context titles apply per task; a multi-task page uses the browser name
as its document title and shows each task's context heading. No capture changes.
Required scenarios: one and multiple configured tasks, empty plans, all statuses,
initial closed panels, expand/collapse by keyboard and pointer, refresh while
open, separate histories, node details, desktop and narrow canvas sizes.

## Revision 6 — top task selector and less repeated text (2026-12-19)

Source: user restores the task selector at the top, removes the explanatory
work-status paragraph, and removes the repeated task name below that paragraph.
- R19: Put a labeled task selector at the top. Show the selected task's canvas,
  work items and secondary panels. Switching changes the context and document
  title. Keep all configured tasks available in this selector. This replaces
  R16's removed task selector and simultaneous task-section display. Keep the
  work-status filter removed and show all current-plan statuses.
- R20: Remove the paragraph starting “Work status comes from explicit records”
  and the repeated task heading below it. Keep the selected context once as
  the page heading, plus its selector option. Recording and evidence semantics
  (R1, R4, R6) remain unchanged and details stay available.
R1–R18 remain except the explicit R16 and multi-task-title replacements above.
R17 canvas size and R18 initially closed panels remain. Agent choices: choose
the first configured task initially; keep selection, per-task panel state and
search text during refresh and switches; use an empty selector when no task
is available. Required scenarios: zero/one/multiple contexts, switch and
refresh, duplicate work IDs across tasks, empty plan, removed repeated text,
all statuses, closed initial panels and retained canvas sizes.

## Revision 7 — live project overview (2026-12-19)

Source: user requests all executed tasks, their connections, task selection to
zoom into work, and new progress without restarting; confirms all SDD tasks in
this project. R1–R20 remain except the initial selected-task rule in revision 6.
- R21: Add optional `serve --project ROOT`. On each poll discover SDD task
  folders below sdd-docs/formal-reasoning with a README.md or work stream.
  Include nested tasks, deduplicate exact resolved paths, and exclude symlink
  directories. Retain explicit CLI task serving. Discovery reads existing data;
  it never creates work history. Folder-only tasks have unknown work state.
- R22: Start project mode at a project overview canvas with every discovered
  task, including tasks with no work records. Show work status counts and
  recorded-event counts. Select a node or top selector to open that task's
  current work canvas. Provide an Overview control and selector option.
  Keep selection and per-task panel state across polls. Removed selected tasks
  return to the overview. Single-task explicit mode retains its existing start.
- R23: Show connections supported by stored task relationships. Nested task
  folders have labeled containment edges. Project database dependsOn records
  have labeled dependency edges when both outcomes map to discovered tasks.
  Map stage artifact basenames to the longest matching task folder name
  (exact name or name followed by a hyphen), or use a containing task folder.
  These grouping rules are agent assumptions, not claims of causal execution.
  Keep edge record IDs and origin available for inspection. Report unresolved
  dependency endpoints and invalid database data as gaps. Isolated nodes are
  valid; do not invent connections from timestamps or execution order.
- R24: Re-read task discovery, relationships and task streams during polling.
  New folders, status changes and links appear without a service restart.
  Keep loopback/Host/read-only, port fallback, prefix validation, last-good
  display and the two-second polling policy. No atomic project-wide snapshot
  or fixed response-time guarantee. Finite local project trees are assumed.
Required scenarios: empty project; nested folders; completed/running/pending and
unknown tasks; project added after service start; duplicate CLI/discovered paths;
new event; selected task removed; symlink exclusion; explicit-mode compatibility;
connected and isolated tasks; missing/malformed relationship data; keyboard zoom
and overview return. All prior event/evidence/capture limits remain in force.

## Revision 8 — upfront project plan (2026-12-19)

Source: user approves a project plan with task IDs, goals, dependencies and
acceptance conditions, linked to later work and outcomes. R1–R24 remain.
- R25: Add project-plan and project-plan-status commands with --project ROOT.
  Register a finite JSON task list with unique IDs, labels, nonempty goals and
  nonempty lists of acceptance strings. Each task has requires IDs and a unique
  project-relative path below sdd-docs/formal-reasoning. Default path is that
  root plus the task ID; default IDs must be single safe path components.
  Reject missing prerequisites, cycles, duplicate paths and paths that escape
  the reasoning root or traverse symlinks. Empty project plans are valid.
- R26: Store named plan revisions with reason, time and declared origin in a
  separate project plan stream. Validate before append; serialize writers.
  Reject reused revision names and moving an existing ID to a different path
  or assigning its path to another ID, including across removed revisions.
  Keep all previous revisions. Invalid commands leave the stream unchanged.
  A damaged suffix gives a visible gap; refuse writes to a damaged stream.
- R27: Project mode merges current planned tasks with discovered tasks by exact
  path. Show planned tasks and prerequisite edges before task folders exist.
  Show plan revision, IDs, goals, acceptance conditions and prerequisite IDs in
  selected task details. Use planned labels for planned task titles. Re-read
  plan data each poll. Selection opens its work records and existing evidence.
  A plan alone displays planned work with unknown evidence and creates no task
  folder, work event, success result or acceptance receipt. Work without a plan
  remains supported. Removing a task from a revision does not delete its data.
- R28: Keep planned prerequisite edges distinct from containment and outcome
  dependencies, with plan revision and origin. These are scheduling declarations;
  do not infer causal execution or verified acceptance. Cross-task start gates,
  automatic execution and automatic capture are outside this extension.

Agent choices: store project plans in the project's existing observability capture
folder as project-plan.jsonl; use the existing POSIX lock and prefix policy.
Paths and IDs have exact equality. Single-machine local-file limits still apply.
Required scenarios: upfront plan without folders, empty plan, dependencies,
invalid/cyclic plans, path escape/symlink/alias rejection, revisions, stable ID/path,
corrupt suffix, concurrent writers, folder/work arriving later, browser plan
inspection, polling without restart, retained explicit serving and evidence limits.
