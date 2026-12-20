---
name: sdd-review
description: Review software against a catalog-based specification and implementation mapping, using traceable obligations, code inspection and executable evidence. Includes assurance review of proof claims, traceability, freshness and trust limits. Use to assess generated or existing code; passing catalog validation is not implementation conformance.
---

## Workflow outcome

Review requirements against mappings, and mappings against code. Check changed behavior and preserved guarantees. Check evidence freshness and unresolved gaps. Record findings, locators, consequences, and disposition. Use the existing assurance runner for executable admission. A database status is not proof admission.

For abstract interpretation evidence, review the [backend interface](../sdd-verify/references/abstract-interpretation-backends.md). Check source correspondence, semantic exclusions, trusted transfers and certificate evidence separately.

## Project record

Before work, read the [project store contract](../spec-driven-development/references/project-store.md).
Check the database baseline and affected records. Use the new-development, repair, or requirement-change route.
Update the same project records. Do not create a competing contract.

Write the stage outcome under `sdd-docs/reviews/<task-id>.md`.
Record inputs and fingerprints, supplied and assumed requirements, decisions, output links, gaps, status, and the next handoff.
Use stable IDs. Append a database record for the outcome and its dependencies.
Write human-readable outputs in ASD-STE100 English. Use the [writing guide](../spec-driven-development/references/ste-writing.md).
Keep derivations, lookup logs, proof sources, counterexamples, and check logs in `sdd-docs/formal-reasoning/<task-id>/`.
Required evidence is separate from optional observability. Carry task-scoped consent across handoffs.


# Review implementation conformance

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Compare actual software behavior with its normative specification and explicit implementation mapping. Deliver scoped findings with reproducible evidence and unchecked obligations. A request for review alone does not authorize repairs or changing requirements.

## Mandatory catalog use

Read and maintain the [catalog lookup log](../sdd-test/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `sdd-docs/formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Use catalog abstractions as the mathematical basis for this workflow. Before relying on an abstraction, query it through the repository tooling and record the selected stable concept/operation/claim IDs and their semantic mapping. Names and examples in this skill are search hints, not retrieved evidence; do not substitute remembered or invented definitions or laws.

Retrieve catalog content only through `scripts/catalog.py`, `scripts/agent_query.py`, or `ai/skills/sdd-test/scripts/query.py` (and `scripts/lean.py get ID` for binding evidence). Do not directly open, browse, grep, glob, or parse `concepts/`, `data/shared.json`, generated catalog pages, embedded viewer data, or runtime RDF to obtain catalog facts. The tools may read those files internally. Reading instructions, target code, consulted external sources and selected Lean source declarations is separate from catalog retrieval. Direct record edits are allowed only for authorized catalog maintenance or promotion, after tool-based discovery.

If the required abstraction or applicable operation, law or proof cannot be found, **report the gap to the user before acquisition or any further dependent step**: name the need, list queries and closest matches, explain what is missing or incompatible, and identify blocked work. Resolve synonyms, relevant candidates and all truncated fetches first; distinguish unavailable tooling from absent mathematics. Do not silently fall back to general knowledge or continue on unsupported assumptions. Follow the [shared catalog-use policy](../sdd-test/references/catalog-use.md) for gap handling and the acquisition exceptions; read it when a gap or retrieval blocker occurs.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

## Establish the review baseline

Read the target project's instructions, specification and mapping. Before inspecting
implementation for selected behavioral obligations, follow [contract-derived examples](../sdd-validate-spec/references/contract-examples.md).
Then read the relevant implementation and tests. Disclose prior implementation
exposure when applicable. Record revisions/hashes and relevant uncommitted changes. Check that selected catalog records still match the mapping's recorded baseline; changed semantics require review, not automatic fingerprint refresh.

If no mapping exists, construct the minimum explicit interpretation needed using [sdd-design](../sdd-design/SKILL.md) and its [template](../sdd-design/assets/implementation-map.md). Keep provisional assumptions visible. Compare the mapping itself against the normative clauses before using it as an oracle; an incorrect mapping can make incorrect code appear conformant. Do not assume an earlier consistency review occurred or passed.

The catalog dependency is located relative to this skill file's directory: starting from `<skill_dir>` (the directory containing this `SKILL.md`), the catalog root is three levels up at `<skill_dir>/../../..`. This relative layout works directly from git checkouts or extracted zip archives without requiring git.

Verify catalog availability with Python's standard library:

```sh
python3 <skill_dir>/../../../scripts/catalog.py check
```

Retrieve only disputed or needed records:

```sh
python3 <skill_dir>/../../../scripts/catalog.py get Stack --sections operations
```

These commands use authoritative Markdown and Python's standard library. For ONTFS queries use the existing [bounded retrieval guide](../sdd-test/references/retrieval.md); report the backend, follow needed premises, and respect truncation and source freshness. Never transfer axioms through prerequisites or specialization links. Preserve legacy provenance gaps and distinguish editorial claims from fresh compiled witnesses.

Start with focused concept/operation records for the disputed obligations. Load a selected law or axiom when checking that obligation, and a theorem only when a needed result or relied-on proof requires it. Use `--view lean` and the relevant part of the [formulation guide](../sdd-test/references/formulations.md) only for typed correspondence or witness evidence. Do not prefetch theorem lists, proof sketches, all sources or complete dossiers. Preserve assumptions and partial-model limits; resolve discrepancies against normative clauses before treating a formula as an oracle.

## Fill a required mathematical gap

After reporting a required catalog gap under the mandatory policy above, use [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md). Search for reusable entries first, acquire or construct only the missing mathematics, and compile/audit the required Lean model and claims. After verification, offer catalog promotion (default) or task-local retention and wait for the user's choice unless already specified. Then resume this workflow with the explicit semantic mapping. Unverified assumptions require an explicit user choice for conditional continuation.

## Inspect every selected obligation

Build an obligation-to-evidence table using the mapping's stable local IDs. Mark each as supported within stated scope, violated, blocked by ambiguity, or unchecked. A missing implementation or test is not automatically a semantic contradiction.

Check constructor establishment of the representation invariant, operation preservation, the abstraction function/relation, equality and observability, admissible inputs and allowed outcomes. Inspect error paths and state after failures, aliasing, numeric boundaries, empty cases, capacity and totality where relevant. Include required inputs that the code rejects even when happy-path equations pass. Do not infer total correctness or progress from partial-correctness assertions.

For nondeterministic behavior, compare all possible implementation outcomes to the permitted set; one matching trace is insufficient, while choosing a subset can be valid. Concurrent conformance needs the specified history relation, ordering and scheduler/fairness assumptions; sequential tests alone cannot establish it. Do not add liveness, fairness or performance promises absent from the contract.

The [worked stack example](../sdd-design/references/stack-example.md) shows why a representation invariant and passing local laws can coexist with a required-domain violation.

## Construct and run evidence

Use focused inspection for direct mismatches, [sdd-test](../sdd-test/SKILL.md) for executable properties, and an independent abstract reference model for operation sequences when useful. Annotate generated tests with obligation IDs, catalog claim IDs and the exact observation/assertion mapping. Exercise preconditions on nonempty valid domains; do not make failing requirements disappear through filters or assumptions. Test invalid inputs against the product's error contract.

Run relevant existing tests and any justified checks in the target project's environment. Retain commands, tool versions, code/specification/mapping hashes, results, bounds and minimized counterexamples or seeds. An unavailable backend, timeout, `unknown` or unexecuted test is unchecked/inconclusive evidence. Finite enumeration is exhaustive only for its declared finite model; samples do not establish universal conformance.

For requested formal refinement, inspect the actual concrete-to-abstract encoding and prove the mapped obligations in the chosen assistant. Follow this catalog's `lean/README.md` when using its Lean project and keep pins unchanged. Require fresh compiler and axiom-audit evidence; neither a model binding nor an abstract theorem proves target-code correspondence. State any gap between encoded code and executed software.

## Report and handle requested repairs

For each finding give severity based on actual consequence, specification clause/locator, mapping obligation, catalog IDs, code location, triggering input/trace, expected versus actual observations, and the evidence scope. Separate implementation defects, mapping defects, ambiguities, specification conflicts and unchecked obligations. Route actual requirement conflicts to [sdd-validate-spec](../sdd-validate-spec/SKILL.md); a defect in one implementation does not show the specification is impossible.

Summarize covered and unchecked obligations without equating a count to completeness. Report citation gaps separately from behavioral findings. Do not call an entire implementation verified based on selected passing tests or abstract Lean witnesses.

When repair is requested, fix behavior consistent with the normative contract, update the mapping when representation changes, and rerun affected checks. Do not weaken requirements or alter tests to accept the defect. Keep review artifacts in the target project or requested scratch location; use the acquisition workflow for catalog edits and proof promotion when a required mathematical gap is found. Skills in `ai/skills/` require explicit reading or host registration for discovery.

## Assurance review mode

For a request to audit verification claims or a lifecycle delivery review, read [assurance review](references/assurance-review.md). Challenge traceability in both directions, expected proof propositions, evidence freshness and trusted assumptions. Disclose when the reviewer is also the author or same agent; do not claim independent review. Ordinary code conformance reviews need not load this mode.

## Lifecycle evidence integration

For an authorized end-to-end assurance task, use [spec-driven-development](../spec-driven-development/SKILL.md) and its [shared ledger guide](../spec-driven-development/references/assurance.md). Preserve requirement/obligation IDs, exact inputs and evidence kinds. A model proof, finite test, review receipt and actual-source refinement prove different things; required missing or stale evidence blocks admission. This integration does not expand the user's requested scope.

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
