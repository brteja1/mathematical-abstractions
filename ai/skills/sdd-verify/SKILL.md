---
name: sdd-verify
description: Select and run formal verification methods for mapped software obligations.
---

# sdd-verify

Select only the methods needed for the obligations. Use [composition](../compositional-verification/SKILL.md) for component contracts, [source refinement](../implementation-refinement/SKILL.md) for source correspondence, and [model checking](../formal-model-checking/SKILL.md) for state and concurrent behavior. Record assumptions, model-to-code mappings, invariants, bounds, tool versions, proof sources, audits, counterexamples, and unresolved obligations. Keep termination and safety separate.

For safety analysis with abstract states, read the language-neutral [abstract interpretation method](references/abstract-interpretation.md). Select a semantic profile and backend for the target; keep model safety and source correspondence separate.

For checks that generate test inputs or transformed outputs, follow the shared
[file retention guidance](../spec-driven-development/references/verification-maintenance.md#generated-inputs-and-transformed-outputs).

When a required proof fails, use the shared [proof-failure diagnosis](references/proof-diagnosis.md)
to retain the original obligation and return a resolution or explicit blocker.

## Project record

Before work, read the [project store contract](../spec-driven-development/references/project-store.md).
Check the database baseline and affected records. Use the new-development, repair, or requirement-change route.
Update the same project records. Do not create a competing contract.

Write the stage outcome under `sdd-docs/verification/<task-id>.md`.
Record inputs and fingerprints, supplied and assumed requirements, decisions, output links, gaps, status, and the next handoff.
Use stable IDs. Append a database record for the outcome and its dependencies.
Write human-readable outputs in ASD-STE100 English. Use the [writing guide](../spec-driven-development/references/ste-writing.md).
Keep derivations, lookup logs, proof sources, counterexamples, and check logs in `sdd-docs/formal-reasoning/<task-id>/`.
Required evidence is separate from optional observability. Carry task-scoped consent across handoffs.

Read the orchestrator's [catalog and evidence discipline](../spec-driven-development/SKILL.md#catalog-and-evidence-discipline) before catalog-backed work. Read the relevant method skill before executing it. Report missing mathematics and invoke acquisition before dependent work. For LHL, ask for explicit task-scoped consent before setup, modeling, execution, or proofs. Pending or declined means no LHL use.

## Requirement change gate

For every requirement change, update the authoritative specification before code or any other document.
Read-only inspection is allowed. Gate metadata is the only earlier write exception.
Then check the complete revised requirement set for consistency, including retained clauses, required inputs, and nonvacuity.
Do not start design or implementation with failed, missing, stale, blocked, or inconclusive consistency evidence.
Use the [specification-first gate](../spec-driven-development/references/requirement-change.md#specification-first-gate).
Run its check before dependent edits, after handoff or resume, and before delivery.
If a new change appears during work, stop dependent edits and start a new gate.
This rule applies to standalone stages, repairs, extensions, and documentation changes.


When using the local task observability browser, follow the orchestrator [task browser document guidance](../spec-driven-development/references/task-browser-documents.md). Attach or refresh the current requirements, design, and abstraction mapping snapshots as they become available.
