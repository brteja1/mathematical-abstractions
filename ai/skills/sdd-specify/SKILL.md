---
name: sdd-specify
description: Turn stakeholder intent into traceable, explicit mathematical software requirements before implementation.
---

## Workflow outcome

Record supplied requirements, assumed requirements, accepted inputs, outcomes, errors, constraints, and requirement sources. For a repair, record the reproduced issue and intended behavior. For a change, retain the old revision and record the user-declared difference. The skill user must declare requirement changes. Do not infer changed intent from unchanged code.

## Project record

Before work, read the [project store contract](../spec-driven-development/references/project-store.md).
Check the database baseline and affected records. Use the new-development, repair, or requirement-change route.
Update the same project records. Do not create a competing contract.

Write the stage outcome under `sdd-docs/requirements/<task-id>.md`.
Record inputs and fingerprints, supplied and assumed requirements, decisions, output links, gaps, status, and the next handoff.
Use stable IDs. Append a database record for the outcome and its dependencies.
Write human-readable outputs in ASD-STE100 English. Use the [writing guide](../spec-driven-development/references/ste-writing.md).
Keep derivations, lookup logs, proof sources, counterexamples, and check logs in `sdd-docs/formal-reasoning/<task-id>/`.
Required evidence is separate from optional observability. Carry task-scoped consent across handoffs.


# Requirements Formalization

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Preserve the supplied intent and source locators. Assign stable requirement IDs and label origins as human, external, derived or proposal. Extract required scenarios, admissible inputs, observable outputs/errors, state changes, progress, resource and environment promises. A suggested policy is not an accepted stakeholder requirement.

For substantial changes, review the draft requirements before mapping them to mathematical abstractions. Check that each required scenario specifies its starting conditions, trigger and observable outcome, including relevant failures and recovery. Check that stated performance and resource promises have measurable targets and operating conditions. Record gaps by requirement ID and source locator in the existing specification or review notes. Route material ambiguities through the clarification and validation process below. Record suggested thresholds or defaults as proposals.

Map each requirement through focused catalog queries to carriers, equality, operations, domains and assumptions. Write numbered normative clauses and examples, including empty/boundary cases, failures, divergence and concurrent observations when relevant. Separate definitions from assumptions and claims requiring evidence. A domain restriction must not quietly remove a required scenario.

Use sdd-validate-spec for joint satisfiability, input/output coverage and nonvacuity. Retain contradictions and meaningful alternatives; ask only for decisions that block dependent work. Keep independently resolved work moving. Record a validation receipt for each requirement, with reviewer, rationale and pending/accepted/rejected status; never invent stakeholder acceptance. When authorized to formulate a proposal, label agent acceptance as a proposal review with its limited scope.

Deliver the source-to-clause mapping, specification, required scenarios, unresolved decisions and traceable obligations. For an authorized lifecycle task, record these in the shared obligation ledger; a standalone requirements task may retain them in its specification without creating a lifecycle ledger. Check reverse traceability: every source requirement and every normative clause must have an owner. The gate checks declared mappings and receipts, not whether natural language fully expresses the user's intent.

When a requirement is translated into a model for verification, map the clause, exact modeled property, assumptions and a boundary scenario. Use the specification side of the [abstraction review procedure](../sdd-design/references/abstraction-review.md) even when implementation is still pending. Follow its opt-in and autonomous routes for review.

## Catalog and evidence discipline

Read and maintain the [catalog lookup log](../sdd-test/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `sdd-docs/formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Read the [shared lifecycle and ledger guide](../spec-driven-development/references/assurance.md) for the executable contract, commands, pilot and limits. Reuse existing target mappings; do not create competing specifications.

Retrieve mathematical facts only through `python3 <catalog>/scripts/catalog.py list --search TERM`, focused `get` sections, `scripts/agent_query.py node ID` or the bounded sdd-test helper. Here `<catalog>` is three directories above this skill directory. Follow necessary premises explicitly and resolve all fetch truncation. Do not browse catalog storage or generated exports for facts. Prerequisites and hierarchy confer no axioms or proof evidence.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

Report required mathematical gaps before acquisition or dependent steps, including searched queries, candidates, mismatch and blocked work. Follow [catalog-use](../sdd-test/references/catalog-use.md) and [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md). A retrieval/backend failure is a tooling blocker: resolve setup first and use a fallback only when the active skill permits it; do not treat it as absent mathematics. Do not silently continue on unsupported assumptions. Preserve provenance and pinned dependencies. Read the [formulation guide](../sdd-test/references/formulations.md) only when typed correspondence or witness evidence is needed.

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
