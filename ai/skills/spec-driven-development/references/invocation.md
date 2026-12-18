# Invoke and run the workflow

Read the entrypoint explicitly when the host has not registered this repository-local skill. A directory named `ai/skills` alone does not establish host registration. Adapt this prompt to the requested scope:

> Read `ai/skills/spec-driven-development/SKILL.md` and apply it to `<target path>`. The goal is `<observable outcome>`. Reuse `<existing specification, mapping, task index or ledger>` where available. The starting state is `<state>`; when `<trigger/input>` occurs, expect `<observable result>`, including `<relevant failure and recovery behavior>`. Constraints are `<language/API, compatibility, numeric/concurrency/performance requirements>`; out of scope is `<exclusions>`. Required evidence is `<tests, bounded checks, review or compiled proof>`. Preserve unresolved decisions and report blockers.

Fill only known inputs. Inspect the target and existing contracts before asking for missing information; distinguish user requirements from proposed assumptions. Do not invent acceptance criteria to complete the template. For multiple scenarios, record each starting state, trigger, observable outcome and relevant error/recovery behavior with its requirement ID and source. Translate vague performance promises into measurable obligations only after resolving their intended meaning.

Reuse stable clause IDs and origins, mappings and existing task plans. For a lifecycle task, review the plan in both directions: each obligation needs work and evidence, and each task needs a contract justification or prerequisite. Implement independently verifiable increments, then perform the entrypoint's final conformance review. A small maintenance request uses the maintenance route and does not require a new lifecycle ledger.

## Ledger command loop

For authorized lifecycle work, keep one ledger beside target artifacts in a dedicated project directory. Inventory covers that project; placing a ledger at the catalog root would include unrelated catalog files. Ledger paths are relative to its directory, subject to the shared guide's path restrictions. Use the [ledger guide](assurance.md) for the schema, supported profiles and runnable pilot; the following placeholders are not a ready-made ledger.

From the catalog root, substitute the existing ledger path, obligation and declared check IDs:

```sh
python3 scripts/assurance.py impact <target>/ledger.json
python3 scripts/assurance.py run <target>/ledger.json <obligation-id> <check-id>
python3 scripts/assurance.py check <target>/ledger.json
```

After changes, update traceability and inspect impact, reverse dependencies and assumptions; run each affected declared check, then assess admission. `impact` and `check` inspect evidence without executing task-supplied checks. Only `run` executes the selected check. Keep full receipts and failed attempts; rerun for changed inputs or unresolved freshness, not merely to retrieve output. Exit 0 indicates success/admission, 1 blocked evidence or check failure, and 2 invalid data/tooling failure.

A passed ledger supports the declared checks for their recorded inputs. It does not establish specification completeness, correspondence to unstated intent, universal correctness or deployment behavior. Preserve the distinct scopes of tests, bounded checks, reviews and compiled proofs. Optional observability follows the entrypoint's explicit consent policy.
