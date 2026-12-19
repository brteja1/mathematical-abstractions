# Optional skill observability

The standard-library tools collect local task evidence and help navigate it. They require no renderer, network service, new dependencies, host hook or lifecycle ledger. Existing assurance results remain authoritative. Collection never executes task checks. The spec-driven workflow explicitly asks whether the user wants observability. Pending or declined means disabled; an existing explicit request counts for its stated scope. Create observability outputs only within that scope, and ask separately before adding event/attempt logging if only static views were requested. Required verification evidence and lookup logs retain their existing rules. Once authorized, start with a snapshot; enable capture only if selected by the user.

```sh
python3 scripts/skill_observability.py snapshot examples/assurance-counter --out /tmp/counter-observability.json
python3 scripts/skill_observability.py query /tmp/counter-observability.json checks --status stale
python3 scripts/skill_observability.py query /tmp/counter-observability.json checks --id O1/lean --max-chars 20000
python3 scripts/skill_observability.py html /tmp/counter-observability.json --out /tmp/counter-observability.html
python3 scripts/assurance.py check examples/assurance-counter/ledger.json --summary
```

Choose new output filenames outside the inspected task; existing files are refused. A task with no `ledger.json` still exposes policy, inventory and optional capture. `--ledger PATH` selects a ledger directly inside that task; an explicitly missing ledger is distinct from a ledger-free task. Missing checks, stale checks, failed checks, malformed ledgers and tooling errors stay distinct. Recorded spans link to the matching expected skill and incident handoffs as policy context; these annotations assert no observed handoff or violation. The navigator runs offline: select sections, filter records, follow related IDs and inspect full receipt bodies. Its overview exposes admission, decisions and capture coverage. Local file links depend on browser file-access policy.

New commands print compact JSON with counts, states and evidence paths. Full evidence stays in the snapshot/receipt files. `query` defaults to six records and 4,000 characters; `--limit`, `--max-chars`, `--id`, `--status` and `--cursor` control focused retrieval. Responses include totals, omitted counts and the next cursor. Repeat the same snapshot/section/filters with that cursor. An oversized record returns `needsLargerBudget`, `blockedRecord` and `requiredChars`; increase the budget to retrieve it whole. Cursors bind to snapshot contents and filters. Character bounds are not model-token measurements. Large receipt bodies require explicit retrieval from `bodies`; they are never silently clipped.

Existing assurance commands retain their default JSON, receipt content and exit codes. `--summary` is additive for `run`, `check` and `impact`; it preserves gate status and reports omitted blockers. Repeat `check`/`impact` without the flag for the full assessment. Read the indicated receipt for full run output; do not rerun a check just to retrieve output. Changing the assurance script conservatively invalidates receipts through the existing runner fingerprint.

## Explicit capture

```sh
python3 scripts/skill_observability_capture.py declare TASK enter --skill ai/skills/sdd-test/SKILL.md
# Use the returned runId and spanId. Retain --parent for nested spans.
python3 scripts/skill_observability_capture.py declare TASK exit --skill ai/skills/sdd-test/SKILL.md --run RUN --span SPAN --outcome completed
python3 scripts/skill_observability_capture.py declare TASK note --skill ai/skills/sdd-test/SKILL.md --outcome skipped --reason 'No software tests needed for this prose edit'
# This command actually executes precisely the selected assurance check:
python3 scripts/skill_observability_capture.py run TASK/ledger.json O1 examples
```

Capture writes only under `TASK/.assurance/observability/`, which the existing assurance inventory excludes. Entry/exit declarations describe agent statements. The `run` wrapper records tool-observed boundaries around the actual assurance runner call and measures elapsed time with the monotonic process clock. A missing end remains incomplete with unknown duration. Failed, blocked, skipped, cancelled, interrupted and tooling-error outcomes remain visible; blocked/skipped/cancelled/interrupted/error declarations require reasons. A declaration does not verify that a workflow was followed. No unrecorded work or reviewer independence is inferred.

The wrapper preserves runner exit codes (0 passed, 1 failed, 2 tooling error; caught interruption 130). Its compact result reports telemetry errors separately. An archive or event-write failure cannot upgrade or fail the check itself. Hard kills can leave incomplete spans. Wrapper duration covers the runner invocation, including its input and receipt work; it is not isolated child-process CPU time. Telemetry setup and archive time are excluded from that measurement. File locking serializes telemetry writers on this POSIX implementation, but ordinary assurance writers do not share that lock. A concurrent replacement detected before archiving is reported rather than attributed to the attempt. There is no transactional or tamper-proof audit guarantee.

Receipt bodies are archived once per content hash under `receipts/`. `attempts.jsonl` links each execution to its prior attempt for that obligation/check and to the receipt hash. The current `.assurance/<check-hash>.json` remains the only runner authority. An earlier passing archive cannot supersede a current failure. Malformed/unknown event records and corrupt archive references produce explicit gaps; valid partial records remain inspectable. Preserve damaged logs rather than repairing them in place. Symlink capture directories are refused.

## Interchange version 1

`scripts/skill_observability.py` and its `validate_snapshot` function define the snapshot consumer boundary. A minimal independent consumer needs only JSON:

```python
import json
with open('/tmp/counter-observability.json') as stream:
    snapshot = json.load(stream)
assert snapshot['schemaVersion'] == 1
assert snapshot['type'] == 'skill-observability-snapshot'
for check in snapshot['checks']:
    print(check['id'], check['kind'], check['status'])
```

Required snapshot fields include `schemaVersion`, `type`, task/repository/tool provenance, `assurance`, `capture`, `decisions` and the base record arrays listed in `SECTIONS` (the authoring extension arrays are optional for older snapshots). Each section has unique record IDs. `skills` and `handoffs` represent expected contract policy, preserving parallel handoff identities, artifact labels, clause quotes and source drift. `requirements`, `artifacts`, `obligations`, `checks` and `traceability` preserve declared IDs and evidence kinds. `bodies` contains deduplicated full receipts; referring records use its content-digest ID. `sources` records consumed paths/hashes and, where available, a separate HEAD hash. Working-tree bytes are never asserted to equal committed bytes. `gaps` are review questions, not proof of inconsistency or inadequacy. Freshness differences explain field changes and never replace the raw assurance decision.

Event JSONL required fields are `schemaVersion`, `id`, `taskId`, `runId`, `spanId`, nullable `parentId`, `skill` (relative path/hash), `kind` (`start`, `end`, `note`), `boundary` (`skill`, `check`), `timestamp`, `origin`, `outcome`, `reason`, `obligations` and `artifacts` (relative path/hash references). Origins are `agent-declared`, `tool-observed` and `reconstructed`. Only an observed end may carry measured `durationSeconds`. Event file order is retained; timestamps do not establish causality. Attempt manifests include IDs, run/span, obligation/check/kind, exit code, input digest, checked time, receipt path/hash and nullable `supersedes`.

Consumers must reject unsupported major schema versions and preserve unknown additive fields. Structural validation does not authenticate record authors or prove mathematical correspondence. Breaking meaning or required-field changes require a new schema version. Renderer fields do not belong in these core formats.

## Optional local Archify consumer

```sh
python3 scripts/skill_observability_archify.py /tmp/counter-observability.json --checkout /path/to/archify --out-dir /tmp/counter-render --browser-check
```

This separate adapter consumes a frozen snapshot, uses the explicitly selected checkout's `archify/bin/archify.mjs`, and sets `ARCHIFY_UPDATE_CHECK_DISABLED=1`. It installs nothing and publishes nothing. A new output directory retains the explainer input, snapshot hash, renderer revision/dirty state/CLI hash, full diagnostics and validation/finalization/provenance receipts. Browser checks are opt-in and may need host permission. The explainer retains all skill/handoff conditions; the generic navigator retains detailed task evidence. Renderer receipts establish rendering checks only. They do not verify the snapshot's working-tree sources at HEAD or change admission. Without the renderer the entire core remains usable.


## Functions, tests and concept use

Add an optional `observability-map.json` directly within the task (or select another local filename with `snapshot --mapping PATH`). It declares specific symbols and their source locations, concepts used in implementation or test design, direct requirement links, and which functions each test targets. Existing obligation-level mappings remain available. No symbol-level authoring history is inferred from them, function names, imports or a passing check.

```sh
python3 scripts/skill_observability.py snapshot sdd-docs/formal-reasoning/skill-observability --out /tmp/authorship.json
python3 scripts/skill_observability.py query /tmp/authorship.json functions --id core.routing
python3 scripts/skill_observability.py query /tmp/authorship.json authoringLinks --related functions:core.routing
python3 scripts/skill_observability.py query /tmp/authorship.json authoringLinks --related requirements:OBS-02
python3 scripts/skill_observability.py html /tmp/authorship.json --out /tmp/authorship.html
```

The navigator's **Requirements, functions, tests and concepts** table connects each requirement to directly mapped functions and tests, then the concepts those symbols declare. Select a function to follow its requirements, concept-use rationale and tests. Select a test to inspect its own requirement and concept mappings. Test→requirement links are explicit; testing a function does not automatically map a test to that function's requirements. Neither mapping means the requirement is satisfied. Current assurance status remains separate.

A minimal map has `schemaVersion: 1`, optional `sourceRoot` (`task`, the default, or `repository` for the repository recorded in the snapshot), optional `requirements`, and an `entities` list. Requirement declarations contain `id`, `statement`, `source` and `locator`. Reusing an existing ledger requirement ID requires the identical statement; conflicting declarations are errors. Additional requirements do not change the ledger or its admission decision.

Each entity contains:

- `id`, `kind` (`function` or `test`), `symbol`, `rationale`, and `origin` (`agent-declared` or `reconstructed`). Record use while authoring; use reconstructed for later source review. Optional provenance fields such as `authoredAt`, `evidence` and `skill` are preserved as declarations.
- `source`: relative `path` and optional pinned file `sha256`. Python symbols use qualified names such as `Class.test_case` and are located through AST parsing without execution. Other languages require explicit `startLine`/`endLine`. Python duplicate definitions are ambiguous; missing files/symbols and out-of-range locators remain unavailable. Whole-file pins conservatively stale all mapped symbols after any file change. Unpinned mappings are labeled unpinned.
- Independent `requirements`, optional `testsFunctions` (test entities only), and optional `checks` (existing `OBLIGATION/CHECK` IDs). A check association does not establish that an individual test ran or passed.
- Optional `catalog` bindings: stable Concept `id`, pinned record `sha256` (canonical digest used by assurance), `rationale` and a `mapping` object with `carrier`, `equality`, `operations`, `assumptions`, `scope` and `limitations`. Consult and pin relevant records through the catalog CLI; distinguish historical authoring records from later reconstructions. Empty catalog lists mean no use recorded; they do not assert that mathematics is absent.

The repository example is [observability-map.json](../sdd-docs/formal-reasoning/skill-observability/observability-map.json). Its builder records a reviewed inventory, labels earlier work reconstructed, and leaves ordinary engineering helpers without invented concept provenance. The builder is an example-specific reconstruction tool; it does not discover concept use automatically. Do not refresh pins until the changed mapping is reviewed.

Snapshot version 1 has optional additive sections `functions`, `tests`, `concepts`, `authoringLinks` and metadata `authoring`. Earlier version-1 snapshots remain readable and expose empty symbol sections. `concepts` stores retrieved catalog records/fingerprints or explicit retrieval errors. `authoringLinks` is a typed multigraph: each edge has unique `id`, `fromSection`, `from`, `toSection`, `to`, `relation`, `origin`, source `status`, and rationale; concept links also retain the semantic use and independent `catalogStatus`. Broken endpoints become gaps. `--related SECTION:ID` filters either endpoint of this edge section with the existing bounded pagination/cursor guarantees. An ID can occur in different sections; section tags distinguish it.

Source status `current` means only that the file hash and locator agree. Catalog status `current` means the selected record matches its pin. Neither attests actual consultation, correctness or test execution. Errors in optional maps do not alter authoritative gate results. No map means authoring coverage unavailable. Inventory is the explicitly listed symbols; the tools make no completeness claim about unlisted code. Capture events, proof witnesses and authoring provenance retain distinct evidence roles.

The navigator shows **Implementation file**, **Test file** and **Concept definition** links beside records in the list and requirement matrix, and in selected-record details. Function/test links use the resolved source location; concept links use the canonical `concepts/<shortForm>.md` definition. Concept `source` metadata records a separate file hash and availability without changing the semantic catalog fingerprint. Missing definitions have no active file link. These are local file links; line ranges appear in the title/details, and opening the file uses the browser/desktop association.

## Live local browser

Use `scripts/skill_observability_live.py` for explicit work plans and a live,
read-only browser. Recording is optional. These commands do not install a hook.
Create a task directory and a JSON list such as:

```json
[{"id":"design","label":"Design","skill":"ai/skills/sdd-design/SKILL.md"},
 {"id":"review","label":"Review","requires":["design"]}]
```

Save it as `/tmp/work-plan.json`. Then run:

```sh
mkdir -p /tmp/skill-task
python3 scripts/skill_observability_live.py plan /tmp/skill-task --revision v1 --file /tmp/work-plan.json --reason 'Approved plan'
python3 scripts/skill_observability_live.py transition /tmp/skill-task --revision v1 --item design --status running --reason 'Start design'
python3 scripts/skill_observability_live.py serve /tmp/skill-task --port 8765
```

Open the URL printed by the service. Select a task, inspect graph nodes,
and read full audit records. All work statuses remain visible. Supply more task paths to `serve` for multiple
tasks. The browser polls every two seconds. Pause stops automatic polling;
Refresh requests a new snapshot. A failed connection retains the last good view.

In another terminal, record completion with `transition ... --status completed`.
Start `review` only after `design` completes. Use `handoff TASK --revision v1
--source design --target review --reason TEXT` for a handoff. Each command prints
an event ID; `--cause ID` records a backward causal reference. Use `--origin
reconstructed` for recovered declarations. A new `plan` revision retains the old
history and introduces planned items. Failed or blocked work must return to
planned before it starts again. Completed and cancelled items are final within
a revision.

The log is `TASK/.assurance/observability/work.jsonl`. Writers use the existing
capture lock. Readers display the longest valid prefix and report a damaged
suffix. Writers refuse damaged logs; preserve the log and use a new task folder.
Do not edit a log while writers run. The log does not provide tamper protection.
Work completion does not set assurance checks to passed. An old running record
does not prove that a process is still active. Late opening cannot recover work
that was never recorded. Full snapshots can grow with task history; there is no
latency guarantee. The server exposes only its page and state endpoint on local
loopback; the page cannot change work state or run checks.

The live service treats `--port` as the starting port (default 8765). If it is
busy, the service tries successive ports through 65535 and prints the actual URL.
Each service keeps its own selected task folders. Port 0 lets the OS choose.
Other binding errors stop startup. Existing services remain running.

### Live project overview

```sh
python3 scripts/skill_observability_live.py serve --project . --port 8765
```

Project mode starts with an overview of all task folders with a README or work
stream below `sdd-docs/formal-reasoning/`, including nested folders. Select a
node with click, Enter or Space to open its work canvas. Use Overview or the
top selector to return. Data updates without restarting. Status updates keep
the canvas position and task coordinates. New or removed tasks and changed
connections wait for **Update graph**; a message shows pending changes.
**Refresh** reloads data and keeps the current graph view. Returning from a task
also keeps the overview position. Explicit task paths still work and can be combined
with project discovery. Symlink directories are excluded.

Connections show folder containment and project database `dependsOn` links.
The compact layout places connected task groups without force simulation.
Status polling reuses the SVG and its nodes. Select a node for full details. Solid dependency arrows run from
prerequisite to dependent. Dashed containment arrows run from parent to child. Their details retain
record IDs and origin. Stage artifacts map to the longest
matching task folder name, or the containing task folder. Unresolved links are
gaps. Folder nesting is not a causal dependency. Timestamps do not create links.
Tasks with no work stream show unknown progress; discovery does not backfill
history. Detailed check evidence loads when a task is selected. Overview polls
read work streams without collecting every task's detailed evidence.

### Plan project tasks before execution

Write `project-tasks.json` as a task list. Task IDs stay linked to their paths
across revisions. Paths default to `sdd-docs/formal-reasoning/ID`.

```json
[
  {"id":"design","label":"Design","goal":"Define the interface",
   "acceptance":["The interface has a review receipt"],"requires":[]},
  {"id":"build","label":"Build","goal":"Implement the interface",
   "acceptance":["The required checks pass"],"requires":["design"]}
]
```

```sh
python3 scripts/skill_observability_live.py project-plan --project . --revision p1 --reason 'Initial project plan' --file project-tasks.json
python3 scripts/skill_observability_live.py project-plan-status --project .
python3 scripts/skill_observability_live.py serve --project .
```

The overview shows planned tasks and labeled prerequisite edges before task
folders exist. Select a task to read its goal, acceptance conditions and required
tasks. Register work in that task's path with the existing `plan` and `transition`
commands. The browser links work and check evidence through the same path.
Polling reads new plans and progress without a restart.

Use a fresh revision name to change a plan. Earlier revisions remain in
`.assurance/observability/project-plan.jsonl` at the project root. Removing a
planned task does not delete its work or folder. IDs and paths cannot be reused
for different tasks. Cycles, missing prerequisites, path escapes and symlink
paths are rejected. A damaged suffix is reported; writers refuse further writes.

Project prerequisites express planned order. They do not block cross-task starts
or run work automatically. Acceptance conditions remain requirements until
separate evidence establishes them. Plan registration creates no task work events.

### Canvas navigation

The project and task canvases use page width and a fixed height range. Use
Zoom in, Zoom out and the top-right Fit graph button to view the drawing.
Fit scales the graph inside the canvas. Scroll to browse parts outside it.
Running nodes and their immediate prerequisites and dependents are highlighted.
Select a node to show its context: purple prerequisites, blue dependents and
green nodes that are both. The text above the canvas lists these relations.
Select Running context to return to the current running nodes. Project node
selection shows details; Open task opens its work canvas. Polling retains scale,
selection, drawing and scroll. Project topology changes still need Update graph.

Project placement uses left-to-right dependency columns. Separate connected
groups use separate row bands. Cycles have marked groups; arrows within a cycle
can point back. Both connection types affect placement, but parent-child links
remain distinct from prerequisites. Status updates keep positions fixed.

### Read-only task context

A task view has Specification, Needs your review, Implemented and Pending /
future sections. Context is explicit. Missing context shows unknown. Completed
work and active/outstanding work also appear as separate work-record summaries.
Completion does not establish verification or user approval.

Write context from the agent terminal. Supply a JSON object with exactly four
lists. Each entry needs a unique `id`, `title` and `explanation`; `source` is an
optional text locator. Review entries need `status: pending` or `resolved`.
Resolved reviews also need `decision`. For example:

```json
{
  "specification": [{"id":"S1","title":"Read-only browser","explanation":"All updates occur in the agent terminal.","source":"requirements/task.md:R1"}],
  "review": [{"id":"Q1","title":"Review scope","explanation":"Confirm the proposed scope.","status":"pending"}],
  "implemented": [],
  "pending": [{"id":"P1","title":"Next increment","explanation":"Implement after the scope decision."}]
}
```

```sh
python3 scripts/skill_observability_live.py context TASK --revision context-v1 --reason 'Record current task context' --file /tmp/context.json
```

Each command records a complete replacement revision in
`TASK/.assurance/observability/context.jsonl`, with earlier revisions retained.
Use a new revision name for every update. Preserve damaged streams; writers
refuse them. Project discovery includes context-only task folders. Polling loads
new context without a server restart and preserves section and graph state.
Source locators are plain text in the explanation drawer. The server does not
open arbitrary files or offer write/approval routes. Review decisions remain
agent declarations, including when the agent reports a user's terminal decision.
This command does not automatically capture old work or parse specification files.

### Task document links

Attach recorded document text from the terminal with the context command:

```sh
python3 scripts/skill_observability_live.py context TASK --revision docs-1 \
  --reason "Attach requirements and design" --file context.json \
  --requirements sdd-docs/requirements/live-observability.md \
  --design sdd-docs/architecture/live-observability-context.md \
  --mapping sdd-docs/formal-reasoning/live-observability/context-design.md
```

The three links in the task view open recorded text, source path, SHA-256 and
context revision. Missing attachments show unavailable. Each file must be UTF-8
and at most 512 KiB. Source edits need a new context revision. Supply the complete
four context lists and all wanted document arguments on each revision; omitted
document arguments clear the latest attachments. History retains prior text.
The browser has no file access or edit route. Text renders without active Markdown.
