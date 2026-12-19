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
