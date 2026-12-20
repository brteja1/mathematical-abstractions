---
name: implementation-refinement
description: Establish explicitly scoped refinement evidence for the actual implementation, with reviewed semantics, executable proof checks and trust boundaries.
---

This is a verification method for [sdd-verify](../sdd-verify/SKILL.md).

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


# Implementation Refinement

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Start from a versioned implementation mapping and normative clause IDs. Retrieve only the catalog interfaces and claims needed for the refinement. Define the representation relation, invariant, equality/observations, input domain and allowed outcomes, including errors and divergence. Constructor establishment, preservation, operation simulation and required progress are separate obligations.

For relied-on external calls, review the [trusted-call contracts](../sdd-design/references/trusted-calls.md), call-site handling and dependent guarantees before extending a proof claim across that boundary.

Identify which artifact the verifier actually checks. A theorem about a separate mathematical model does not establish a relation to executable code. For this repository's narrow lean-source-v1 profile, the function and theorem are in the same Lean source and the theorem's expected type names that function. Review the expected proposition and its mapping independently of the proof. The runner compiles it in the pinned Lean project, checks theorem identity and audits transitive axioms. It does not prove generated native code, a Python port, foreign calls or runtime behavior.

For other languages, retain actual source hashes, verifier/version/configuration, semantics and source correspondence. When no supported proof profile exists, retain the external verifier result with its actual evidence kind and scope, but mark it unsupported for automated proof admission. Record a bounded check as bounded and an inspection as review; do not downgrade an external proof merely because this runner cannot validate it. Report the unsupported proof gate; do not relabel a zero-exit command as a proof. Universal refinement needs a justified semantics and correspondence for all required inputs/outcomes, not only examples or assumed law fields.

Run the proof, audit, independent examples and a behavior-changing mutation. A failed or stale check blocks admission. Report excluded language/runtime features and environment assumptions. Use sdd-test for API tests and sdd-review to challenge the mapping; do not weaken the specification to make proofs pass.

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
