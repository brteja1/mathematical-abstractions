---
name: sdd-design
description: Map specifications modeled with the mathematical abstractions catalog to concrete software types, APIs, state representations and implementation obligations. Use before generating or changing code from a catalog-based specification.
---

## Workflow outcome

Record the architecture and component contracts. Link requirements to catalog abstractions, APIs, carriers, equality, state relations, numeric semantics, preconditions, and failure outcomes. Reuse existing mappings after a fingerprint check. Record abstraction mappings in abstractions/ and link them from the architecture.

## Project record

Before work, read the [project store contract](../spec-driven-development/references/project-store.md).
Check the database baseline and affected records. Use the new-development, repair, or requirement-change route.
Update the same project records. Do not create a competing contract.

Write the stage outcome under `sdd-docs/architecture/<task-id>.md`.
Record inputs and fingerprints, supplied and assumed requirements, decisions, output links, gaps, status, and the next handoff.
Use stable IDs. Append a database record for the outcome and its dependencies.
Write human-readable outputs in ASD-STE100 English. Use the [writing guide](../spec-driven-development/references/ste-writing.md).
Keep derivations, lookup logs, proof sources, counterexamples, and check logs in `sdd-docs/formal-reasoning/<task-id>/`.
Required evidence is separate from optional observability. Carry task-scoped consent across handoffs.


# Map a model to software

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Produce a versioned implementation mapping beside the target software. The mapping connects normative specification clauses and selected catalog records to concrete behavior; it is not a replacement specification or a proof. Generate code only when requested by the task, using the resolved mapping.

## Mandatory catalog use

Read and maintain the [catalog lookup log](../sdd-test/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `sdd-docs/formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Use catalog abstractions as the mathematical basis for this workflow. Before relying on an abstraction, query it through the repository tooling and record the selected stable concept/operation/claim IDs and their semantic mapping. Names and examples in this skill are search hints, not retrieved evidence; do not substitute remembered or invented definitions or laws.

Retrieve catalog content only through `scripts/catalog.py`, `scripts/agent_query.py`, or `ai/skills/sdd-test/scripts/query.py` (and `scripts/lean.py get ID` for binding evidence). Do not directly open, browse, grep, glob, or parse `concepts/`, `data/shared.json`, generated catalog pages, embedded viewer data, or runtime RDF to obtain catalog facts. The tools may read those files internally. Reading instructions, target code, consulted external sources and selected Lean source declarations is separate from catalog retrieval. Direct record edits are allowed only for authorized catalog maintenance or promotion, after tool-based discovery.

If the required abstraction or applicable operation, law or proof cannot be found, **report the gap to the user before acquisition or any further dependent step**: name the need, list queries and closest matches, explain what is missing or incompatible, and identify blocked work. Resolve synonyms, relevant candidates and all truncated fetches first; distinguish unavailable tooling from absent mathematics. Do not silently fall back to general knowledge or continue on unsupported assumptions. Follow the [shared catalog-use policy](../sdd-test/references/catalog-use.md) for gap handling and the acquisition exceptions; read it when a gap or retrieval blocker occurs.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

For abstract interpretation, complete the [analysis contract](../sdd-verify/assets/analysis-contract.md) before selecting a backend. Record the target language semantics and source correspondence obligations. The integer pilot does not constrain the target language.

## Establish the contract

Read the target repository's instructions, specification, existing API and nearby tests. Preserve clause IDs and locators; assign local IDs when absent. Record document revisions or content hashes. Separate normative requirements, catalog definitions, environment assumptions, agent proposals and unresolved choices. Existing code is evidence about implementation, not authority to weaken a requirement.

If a mapping already exists, update it rather than creating a competing interpretation. Use [assets/implementation-map.md](assets/implementation-map.md) as a starting point when none exists; adapt its detail to the component. Store completed mappings in the target project, outside this catalog's authoritative records. Preserve the normative text unless specification changes are requested.

## Retrieve the selected semantics

The catalog dependency is located relative to this skill file's directory: starting from `<skill_dir>` (the directory containing this `SKILL.md`), the catalog root is three levels up at `<skill_dir>/../../..`. This relative structure is preserved whether cloned or extracted from an archive or zip without requiring git.

First verify catalog availability with Python's standard library:

```sh
python3 <skill_dir>/../../../scripts/catalog.py check
```

Then query concepts and operations using standard-library commands:

```sh
python3 <skill_dir>/../../../scripts/catalog.py list --search stack
python3 <skill_dir>/../../../scripts/catalog.py get Stack --sections operations
```

Search by behavior and synonyms. Start with the selected concept and relevant operations. Retrieve an axiom or law only to resolve a current interface obligation; fetch a theorem only when a required result or proof needs it. Follow premises only to check applicability or a derivation, and sources when checking provenance. Do not prefetch all claims or a prerequisite closure. For bounded ONTFS retrieval, use the existing [retrieval helper and guide](../sdd-test/references/retrieval.md). Disclose the backend used. Respect pagination, truncation and depth boundaries; retrieve necessary omitted premises. Do not overwrite modified projections. Prerequisites and specialization links do not transfer axioms.

Record selected stable IDs and source-file hashes or a catalog revision plus relevant dirty-file hashes. Preserve source locators, citation gaps and review status. A graph edge, Unicode equation or Lean binding is not evidence that the software conforms.

Use the focused `mathematicalFormulation`, scope and limitations to map the contract. Load `--view lean` and the relevant part of the [formulation guide](../sdd-test/references/formulations.md) only when a typed interpretation or witness is needed; `--view full` is mandatory for every fetched claim and for a required complete-record audit. Record only relied-on equations and evidence. A partial interface leaves explicit obligations; it does not authorize narrowing the product contract.

## Fill a required mathematical gap

After reporting a required catalog gap under the mandatory policy above, use [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md). Search for reusable entries first, acquire or construct only the missing mathematics, and compile/audit the required Lean model and claims. After verification, offer catalog promotion (default) or task-local retention and wait for the user's choice unless already specified. Then resume this workflow with the explicit semantic mapping. Unverified assumptions require an explicit user choice for conditional continuation.

## Define the concrete interpretation

When a guarantee relies on an external call, record its [trusted-call contract](references/trusted-calls.md) in the existing mapping.

For each selected operation, map all of the following that affect its behavior:

- Abstract carriers to language types, admissible values, units and numeric ranges.
- Abstract equality to an explicit observation/equivalence, including identity, aliasing and mutable before/after state where relevant.
- Concrete state to abstract state through an abstraction function or relation, with a representation invariant and initial states.
- Constructors, updates and observers to API symbols, argument/result order, preconditions, allowed outcomes, errors and failure-state guarantees.
- Totality/termination, allocation or capacity limits, overflow/rounding, nondeterminism and concurrency guarantees where relevant.

An operation refinement obligation is: related valid initial states and a permitted input lead to outcomes allowed by the abstract contract, and successful concrete states remain related and valid. Account for permitted failures explicitly. Termination and progress require separate obligations when promised. For nondeterministic operations, all possible implementation outcomes must be permitted; implementing every permitted outcome is not generally required. Concurrent operations require a history/observation model rather than just sequential equations.

Write traceable obligations with local IDs and acceptance evidence. Include constructor establishment, invariant preservation, operation simulation, definedness and required input coverage as applicable. Mark each choice as required, justified design choice, or unresolved; do not describe proposed semantics as approved requirements. Read [references/stack-example.md](references/stack-example.md) for a total-operation/capacity mismatch and a worked mapping.

When a verification claim relies on an abstraction of requirements or code, deliver a [reviewable abstraction mapping](references/abstraction-review.md) with source coverage, reasons for choices and separate preservation obligations.

## Handle mismatches and generate within scope

Do not silently narrow a required input domain, change equality, add failure outcomes, strengthen preconditions or import extra catalog laws. Explain a mismatch and its behavioral alternatives. Ask only when a consequential unresolved choice blocks dependent work; continue independent mapping and implementation. Ordinary representation choices consistent with the contract do not require an approval round.

If requirements appear inconsistent, use the existing [sdd-validate-spec skill](../sdd-validate-spec/SKILL.md) for that analysis. A missing decision is not itself a contradiction.

When code generation is requested, use the target project's language, conventions and dependencies. Implement resolved obligations, including error paths and observers, and retain obligation-to-symbol links in the mapping. Do not add catalog/ONTFS runtime dependencies unless the software actually requires them. A partial implementation must identify remaining obligations; do not present it as complete.

## Deliver and check

Deliver the mapping, unresolved decisions and, when requested, code and relevant execution results. Use [sdd-test](../sdd-test/SKILL.md) for derived tests and [sdd-review](../sdd-review/SKILL.md) for comparison against the mapping. Run appropriate target checks for code changes. Mapping alone does not require installing a solver or running this catalog's full build.

Distinguish static inspection, tests, bounded exploration and compiled proofs. Formal proof of the abstract model does not establish its relation to this implementation. Skills in `ai/skills/` can be read explicitly; automatic discovery depends on the agent host.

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
