# SDD skill migration

Use the workflow stages for new development, repairs, and changed requirements.
Use only the stages needed for the task.

| Earlier entrypoint | Current entrypoint |
| --- | --- |
| requirements-formalization | sdd-specify |
| specification-consistency | sdd-validate-spec |
| implementation-mapping | sdd-design |
| mathematical-tests | sdd-test |
| implementation-conformance | sdd-review |
| abstraction-discovery | sdd-discover-abstractions |
| abstraction-acquisition | sdd-acquire-abstractions |

The earlier names remain as compatibility entrypoints.
The earlier mathematical-tests query command remains available.
Use the current names for new tasks.
Do not change historical skill identities or receipts.

Use `sdd-plan` for the reviewed implementation plan.
Use `sdd-implement` to execute resolved work.
Use `sdd-verify` to select composition, source refinement, or model checking.
The three existing method skills remain available for focused requests.
Use `sdd-maintain` for drift, requirement changes, and evidence updates.

Each stage writes an outcome in `sdd-docs/`.
The [store contract](../ai/skills/spec-driven-development/references/project-store.md) defines records and commands.
The user must declare changed requirements.
Code fingerprints detect independent changes within the declared inventory.
The database retains record revisions and dependencies.
It does not replace the assurance runner or establish mathematical correctness.

Formal reasoning artifacts now use `sdd-docs/formal-reasoning/`.
Historical files retain their contents. The old local root is a compatibility link.
Path-sensitive receipts require a fresh check before reuse.
New prose must follow the [writing guide](../ai/skills/spec-driven-development/references/ste-writing.md).
