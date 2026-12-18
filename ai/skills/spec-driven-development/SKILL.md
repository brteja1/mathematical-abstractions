---
name: spec-driven-development
description: Coordinate requirements, consistency, implementation, composition, proofs, tests and assurance maintenance using a task-local evidence ledger. Use its maintenance workflow to check revised requirements and refresh affected evidence.
---

# Spec Driven Development

Determine requested scope and inspect the target instructions and existing contracts. Do not turn a small edit into an unsolicited formalization project. For an authorized lifecycle task, create or extend one versioned task-local ledger, with artifacts beside the target software and outside authoritative catalog records.

Route intent to requirements-formalization, conflicts to specification-consistency, representation/API decisions to implementation-mapping, and required mathematical gaps to abstraction-acquisition after reporting them. Resolve blocking decisions without repeatedly requesting approval already granted. Implementation is authorized only within the user's requested scope and resolved contract.

Whenever the user changes a requirement, run the [requirement change check](references/requirement-change.md) before implementing the affected behavior. Report broken guarantees, conflicts and inconclusive checks as soon as they are identified. Continue independently resolved work.

When verification depends on an abstraction, follow the shared [abstraction review procedure](../implementation-mapping/references/abstraction-review.md) with the mapping. Carry the versioned review record through conformance and evidence maintenance.

For multi-step lifecycle changes, review the implementation plan after mapping and before coding. Reuse the target project's plan or task list when available. Map each task to its requirement or obligation IDs, or to the tasks that need it for shared setup. Record task dependencies, applicable project constraints and compatibility guarantees. Group work into independently verifiable increments where feasible and identify the check for each increment. Verify that every in-scope implementation and evidence obligation has planned work, and that every task is justified by the contract or an explicit prerequisite. Resolve blocking gaps in the plan or route contract questions through the existing validation workflow. Continue independently resolved work within scope.

Implement resolved obligations. Use compositional-verification for component connections, implementation-refinement for actual source correspondence, mathematical-tests for behavior tests and formal-model-checking for concurrent models. Run supported executable checks and retain their exact inputs and scope. Tests, bounded exploration, review and proof are different evidence kinds.

Before delivery, use implementation-conformance in assurance review mode to challenge the contract and result. Follow the [verification maintenance workflow](references/verification-maintenance.md) after each meaningful change. Admit only when every declared required check has fresh successful evidence, requirements have honest validation receipts and blocking decisions are resolved. Unsupported proof profiles and missing mathematics remain blockers, not assumed success.

Deliver the specification/mapping, implementation, ledger, runnable evidence, remaining decisions and precise trust boundary. Do not promise correctness relative to unstated human intent or uncontrolled deployment environments. This orchestrator coordinates existing tools; it does not supply a universal verification backend.

For a reusable task prompt, scenario inputs and the practical ledger command loop, read [invocation guidance](references/invocation.md). Use it when starting or resuming a task; preserve the scope and gates above.

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

## Optional skill observability

At task entry, explicitly ask whether the user wants [skill observability](../../../docs/SKILL_OBSERVABILITY.md), unless their existing explicit request already answers this for the current task. For example: “Would you like optional skill observability for this task, such as a navigator/mapping and skill/check-attempt logging?” Clarify the selected parts when needed; consent to a static navigator does not authorize event or attempt logging.

Keep optional observability disabled while the answer is pending or declined; continue authorized work. Only create or update observability maps, snapshots, navigators, event logs or attempt archives within the user's explicit opt-in scope. Do not infer consent from using this skill, existing observability files, silence or elapsed time, and do not backfill work performed without consent. Carry the user's choice and scope through skill handoffs using existing task notes; do not create an observability log to record a decline. Reuse that choice without asking repeatedly. If consent is withdrawn, stop future recording; retain existing files unless the user requests their removal.

Required specifications, assurance receipts, catalog lookup logs and reasoning/evidence artifacts keep their existing requirements; the optional observability choice governs the additional observability layer. No automatic capture hook is installed.

## Maintenance-only scope

For a request to refresh evidence or assess change impact, read [verification maintenance](references/verification-maintenance.md) and the existing ledger/change set. Perform the requested impact and rerun work without restarting requirements formalization or expanding into a full lifecycle task. Report absent traceability or unresolved inputs explicitly.

## Catalog and evidence discipline

Read and maintain the [catalog lookup log](../mathematical-tests/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `mathematical-abstractions-formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Read the [shared lifecycle and ledger guide](../spec-driven-development/references/assurance.md) for the executable contract, commands, pilot and limits. Reuse existing target mappings; do not create competing specifications.

Retrieve mathematical facts only through `python3 <catalog>/scripts/catalog.py list --search TERM`, focused `get` sections, `scripts/agent_query.py node ID` or the bounded mathematical-tests helper. Here `<catalog>` is three directories above this skill directory. Follow necessary premises explicitly and resolve all fetch truncation. Do not browse catalog storage or generated exports for facts. Prerequisites and hierarchy confer no axioms or proof evidence.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [abstraction-acquisition](../abstraction-acquisition/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

Report required mathematical gaps before acquisition or dependent steps, including searched queries, candidates, mismatch and blocked work. Follow [catalog-use](../mathematical-tests/references/catalog-use.md) and [abstraction-acquisition](../abstraction-acquisition/SKILL.md). A retrieval/backend failure is a tooling blocker: resolve setup first and use a fallback only when the active skill permits it; do not treat it as absent mathematics. Do not silently continue on unsupported assumptions. Preserve provenance and pinned dependencies. Read the [formulation guide](../mathematical-tests/references/formulations.md) only when typed correspondence or witness evidence is needed.
