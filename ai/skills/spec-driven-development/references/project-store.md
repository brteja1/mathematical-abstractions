# Project store

Use one `sdd-docs/` folder in the target project.
Read its README, database, project memory, and affected task index before edits.
The skill user must identify requirement changes.
Record supplied requirements and assumed requirements separately.
Do not infer unchanged intent from unchanged code.

## Files and roles

| Folder | Contents |
| --- | --- |
| `requirements/` | Requirement revisions, sources, assumptions, and consistency results |
| `abstractions/` | Catalog IDs, concrete mappings, applicability, and gaps |
| `architecture/` | Components, interfaces, state, and design decisions |
| `plans/` | Ordered tasks, dependencies, obligations, and checks |
| `implementation/` | Requirement-to-symbol links and change results |
| `tests/` | Test designs, assertion mappings, and execution summaries |
| `verification/` | Proof obligations, model mappings, results, and trust limits |
| `reviews/` | Findings, decisions, admission results, and unresolved work |
| `changes/` | User-declared changes, code drift, impact, and compatibility decisions |
| `database/project.json` | Versioned records, dependencies, and fingerprints |
| `formal-reasoning/<task-id>/` | Lookup logs, arguments, proof sources, and complete check logs |
| `formal-reasoning/PROJECT_MEMORY.md` | Task navigation and maintenance triggers |

Use the [artifact policy](../../sdd-test/references/catalog-lookup-log.md) for detailed evidence.
Keep proof sources and raw diagnostics exact. Do not rewrite historical receipts.
Use [ASD-STE100 English](ste-writing.md) for new human-readable documents.

## Start or resume

Use `python3 <catalog>/scripts/sdd_store.py --project <target> COMMAND`.
The tool uses Python's standard library.

1. Read the current requirements and the user's declared changes.
2. Select new development, repair, or requirement change.
3. Run `status` before reuse. Read affected records with `query ID`.
4. Reuse a mapping only after its semantics and fingerprints still apply.
5. Refresh stale evidence with its actual checker. Record failures and blockers.
6. Write the stage outcome. Append its database record with `record FILE.json`.
7. Record a change ID. Use `baseline --change ID` after reconciliation.

For a new store, use `init --include src --include tests --include requirements.md`.
Select existing roots that cover the task. The inventory includes added and deleted files.
The tool excludes `.git`, `__pycache__`, and `sdd-docs/` from the code inventory.
It checks document and evidence fingerprints through record inputs.
Symlink inputs are rejected. Declare the real paths inside the project.
External catalog records and toolchain identities need local, CLI-produced snapshot files.
Do not copy catalog storage to bypass the retrieval policy.
Record untracked environment dependencies as gaps.

`status` returns 0 for unchanged declared inputs, 1 for drift or stale records, and 2 for a tool error.
A zero status is a freshness result. It is not proof admission or task completion.
The database does not run checks. Use the existing assurance runner when required.
Keep ledger paths relative to the ledger. Link ledgers from database records.
A small task needs stage records but does not need a full lifecycle ledger.

## Outcome record

Each invoked skill must write a stage document, including blocked outcomes.
Use the stage's folder and a stable task ID.
Include these fields in the document and database record:

```json
{
  "id": "OUT-001",
  "kind": "outcome",
  "stage": "sdd-design",
  "artifact": "sdd-docs/architecture/task.md",
  "summary": "The design maps the update operation to the selected abstraction.",
  "suppliedRequirements": ["REQ-001"],
  "assumedRequirements": [],
  "inputs": ["src/update.py", "sdd-docs/requirements/task.md"],
  "dependsOn": ["REQ-001"],
  "dependencyComplete": false,
  "status": "draft",
  "gaps": [],
  "next": "sdd-plan"
}
```

Register prerequisite records first. Every dependency must name an existing record.
The tool rejects dependency cycles, missing inputs, and paths outside the project.
Use `kind: requirement` for requirement records and `kind: change` for change records.
The tool also supports assumptions, mappings, architecture, plans, implementation,
tests, proofs, reviews, gaps, and decisions.
Test and proof records must include `evidenceKind`.
Keep test, bounded, review, conditional, and compiled-proof evidence distinct.
A declared `complete` status is the author's result. It does not override admission gates.

Records are append-only revisions. `query ID` shows the latest record, history, and direct dependents.
Follow `dependsOn` and dependent links for traceability in both directions.
A revised dependency makes its consumers stale even when file contents do not change.
The store writes each update atomically. Use one writer at a time.
Concurrent writers and arbitrary dependency discovery are not supported.

## Change and reuse rules

Fingerprint code, requirements, mappings, relied-on catalog snapshots, checkers,
expected propositions, dependencies, and toolchain inputs before reuse.
Unchanged code does not establish unchanged requirements or environment.
Use complete dependency coverage only after a review of the declared inputs.
With incomplete coverage, code drift invalidates the record conservatively.
Follow reverse dependency edges to invalidate consumers.
A new baseline preserves stale-record flags. It does not refresh evidence.
Append replacement records only after the required review or check.
Retain original failures and link their replacements.

For repairs, link the reproduced defect to the violated obligation and retained guarantees.
For requirement changes, record old and new revisions, compatibility decisions, and affected guarantees.
Report unresolved regressions before dependent implementation.
Do not formalize unrelated parts of an existing codebase.

## Migration

Move existing reasoning artifacts into `sdd-docs/formal-reasoning/` without changing their contents.
Retain IDs, histories, logs, and original fingerprint receipts.
Repair live links and keep a compatibility link or a relocation map for historical paths.
Treat path-sensitive receipts as historical until their checker is rerun at the new path.
Do not relabel old checks as new executions.
Import older ledgers by reference. Do not invent evidence for missing records.

## Mandatory specification-first order

Use the [requirement change gate](requirement-change.md#specification-first-gate) for every requirement revision.
It runs without a project database and retains gate metadata separately.
Specification files must change first. Whole-set consistency must pass before design or implementation.
Run the gate check before dependent edits, on resume, and before delivery.
Ordinary record, status, and baseline commands do not replace this gate.
