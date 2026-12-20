---
name: sdd-validate-spec
description: Find conflicting requirements, impossible operation contracts, and vacuous specifications using the mathematical abstractions catalog, explicit semantic mappings, and executable checks. Use for specification review; implementation testing is a separate workflow.
---

## Workflow outcome

Compare old and revised guarantees. Check required inputs, nonvacuity, conflicts, ambiguity, and compatibility. Record conflicts, resolutions, and blocked obligations. A missing decision is not a demonstrated contradiction.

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


# Specification consistency

When LHL could help with this task, explicitly ask whether the user wants an LHL-based approach before using it, unless they have already explicitly opted in for this task and scope. Pending or declined means do not use LHL; continue applicable non-LHL work. Carry the choice across skill handoffs without asking again within the accepted scope. Follow the [LHL opt-in and verification guide](../spec-driven-development/references/lhl-verification.md) before any LHL setup, modeling, execution or proof work. General permission to verify software is not LHL consent.

Review whether a specification's requirements can hold together under its intended semantics. Deliver traceable findings and executable evidence where feasible. Catalog validation, SHACL success, source citations, and Lean model bindings alone do not establish specification consistency.

## Mandatory catalog use

Read and maintain the [catalog lookup log](../sdd-test/references/catalog-lookup-log.md) whenever querying the catalog. Record actual commands, retrieved IDs, target mappings and misses; cover every semantic domain touched, including preserved or copied flags/attributes. Keep indexed rationales for substantive decisions, consistency arguments and tests, linked to requirements, lookups and validation evidence. Deliver the task-local log and carry it through skill handoffs. Read every fetched claim in full using `--view full`; resolve all fetch truncation before relying on results. Never pipe a claim or concept fetch through `head`, `tail` or `cut`. Deliver derivations, consistency arguments and linked evidence under `sdd-docs/formal-reasoning/`; maintain its project memory note and persistent agent-context routing for subsequent modifications.

Use catalog abstractions as the mathematical basis for this workflow. Before relying on an abstraction, query it through the repository tooling and record the selected stable concept/operation/claim IDs and their semantic mapping. Names and examples in this skill are search hints, not retrieved evidence; do not substitute remembered or invented definitions or laws.

Retrieve catalog content only through `scripts/catalog.py`, `scripts/agent_query.py`, or `ai/skills/sdd-test/scripts/query.py` (and `scripts/lean.py get ID` for binding evidence). Do not directly open, browse, grep, glob, or parse `concepts/`, `data/shared.json`, generated catalog pages, embedded viewer data, or runtime RDF to obtain catalog facts. The tools may read those files internally. Reading instructions, target code, consulted external sources and selected Lean source declarations is separate from catalog retrieval. Direct record edits are allowed only for authorized catalog maintenance or promotion, after tool-based discovery.

If the required abstraction or applicable operation, law or proof cannot be found, **report the gap to the user before acquisition or any further dependent step**: name the need, list queries and closest matches, explain what is missing or incompatible, and identify blocked work. Resolve synonyms, relevant candidates and all truncated fetches first; distinguish unavailable tooling from absent mathematics. Do not silently fall back to general knowledge or continue on unsupported assumptions. Follow the [shared catalog-use policy](../sdd-test/references/catalog-use.md) for gap handling and the acquisition exceptions; read it when a gap or retrieval blocker occurs.

A catalog miss is an acquisition trigger, not a reason to drop an in-scope obligation or its intended conclusion. Preserve it as pending and unsupported, report the gap, then read and invoke [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md) without waiting for a separate request to use that skill. Carry its obligation ID and required evidence through acquisition and resume the original workflow after resolution. If acquisition is blocked, retain the obligation and report partial or blocked delivery; do not call the task complete by omitting it. This does not establish the intended conclusion or bypass verification, retention choices or task authorization.

## Establish the specification and its interpretation

For selected behavioral obligations, follow [contract-derived examples and specification-strength checks](references/contract-examples.md)
before implementation inspection. Record allowed and rejected outcomes from the
contract, including ambiguity and any prior implementation exposure.

Read the target project's instructions and the relevant specification versions. Preserve clause IDs or assign local IDs with file/section/line locators and exact excerpts. Distinguish normative requirements, definitions, examples, environment assumptions, required inputs/scenarios, and optional behavior. Do not silently resolve precedence between documents.

Record carriers, equality/observations, operations and before/after states, quantifier scope, preconditions, allowed outcomes, and definedness. Resolve relevant numeric ranges, units, overflow/rounding, empty cases, errors, termination, concurrency, and fairness. Separate user requirements from assumptions introduced by the agent. Ambiguous interpretations get separate conditional analyses; an ambiguity or omitted guarantee is not itself a contradiction.

Ask for missing information only when it blocks the interpretation; continue with independent checks. Do not strengthen preconditions, exclude required scenarios, or invent priorities to make the specification pass.

## Fill a required mathematical gap

After reporting a required catalog gap under the mandatory policy above, use [sdd-acquire-abstractions](../sdd-acquire-abstractions/SKILL.md). Search for reusable entries first, acquire or construct only the missing mathematics, and compile/audit the required Lean model and claims. After verification, offer catalog promotion (default) or task-local retention and wait for the user's choice unless already specified. Then resume this workflow with the explicit semantic mapping. Unverified assumptions require an explicit user choice for conditional continuation.

## Retrieve applicable mathematics

The catalog dependency is located relative to this skill file's directory: starting from `<skill_dir>` (the directory containing this `SKILL.md`), the catalog root is three levels up at `<skill_dir>/../../..`. This relative structure is preserved whether cloned or extracted from an archive or zip without requiring git.

First verify catalog availability with Python's standard library:

```sh
python3 <skill_dir>/../../../scripts/catalog.py check
```

Then query concepts and operations using standard-library commands:

```sh
python3 <skill_dir>/../../../scripts/catalog.py list --search propositional
python3 <skill_dir>/../../../scripts/catalog.py get PropositionalLogic --sections operations
```

Search by mathematical meaning and synonyms. Start with the selected concept and operations. Fetch axioms/laws for constraints actually used in the encoding, and a theorem only when the check needs its result or proof. Fetch premises to justify those uses and sources when checking provenance; do not preload them for every candidate. Use a bounded `dossier CONCEPT --purpose proof --limit 80` only when that larger context is needed; check `truncated` and retrieve omitted premises explicitly. Preserve source gaps and distinguish informal statements from compiled witnesses. Neither `requiresConcept` nor `specializationOf` transfers axioms.

Use focused readable formulations, scope and limitations to identify carriers, guards and quantifiers. Retrieve `--view lean` and the relevant part of the [formulation guide](../sdd-test/references/formulations.md) only when constructing or reusing a formal encoding/proof. A `def ... : Prop` states a target and structure fields impose hypotheses; neither shows satisfiability. Check inhabited inputs and nonvacuity separately. Omitted partial-model behavior remains unchecked.

For ONTFS/SPARQL retrieval, reuse the existing bounded helper rather than creating another graph export:

```sh
<skill_dir>/../../../.venv/bin/python <skill_dir>/../sdd-test/scripts/query.py search hoare --limit 4 --max-chars 4000
<skill_dir>/../../../.venv/bin/python <skill_dir>/../sdd-test/scripts/query.py interface HoareTriple --sections operations --limit 6 --max-chars 8000
```

Read [the shared retrieval reference](../sdd-test/references/retrieval.md) for setup, source/premise queries and scratch projections. Respect `nextOffset`, `depthBoundary` and `needsLargerBudget`; projection and source hashes must match. Preserve modified runtime graphs. If using the dependency-free commands instead, disclose that backend choice. A query returning no matching claim is not evidence of consistency.

Map each selected catalog operation/claim ID to the specification's symbols and assumptions. Use only applicable laws; a useful abstraction is not an additional product requirement. Route by the actual semantics:

| Specification | Candidate catalog concepts | Check to construct |
| --- | --- | --- |
| Boolean rules | PropositionalFormula, PropositionalLogic | Joint satisfiability and required scenarios |
| Quantified objects/relations | PredicateLogic | Explicit structures, quantifiers and domain restrictions |
| Operation contracts | HoareTriple, WeakestPrecondition | Permitted outcomes for each required input; termination separately |
| Stateful or temporal behavior | TransitionSystem, KripkeStructure, LinearTemporalLogic | Initial states, reachability, invariant preservation, deadlock and progress obligations |
| Numeric requirements | Appropriate exact, bounded or floating-point concept | Range, units, rounding and overflow compatibility |

## Construct the right obligations

Check environment assumptions and required domains for satisfiability first. If those already conflict, distinguish that failure from a conflict introduced by a requirement.

Joint satisfiability asks whether some model satisfies the conjunction of all selected clauses. Pairwise checks are insufficient. Also check **input coverage**: for an operation relation `R(i,o)` and required domain `D`, require `∀i∈D, ∃o, R(i,o)` when the contract promises an outcome for every such input. A single satisfying input/output pair does not establish this. Check required scenarios individually; do not conjoin mutually exclusive scenarios as if they were one execution. Preserve shared implementation choices across scenarios when checking one implementation can support them all.

Check that preconditions and initial states are inhabited where required. Partial-correctness Hoare triples may hold when no execution terminates; they do not imply implementability or termination. For stateful specifications, distinguish an unreachable bad state from an impossible required transition. For reactive systems, distinguish the existence of one permitted trace from a strategy that meets requirements against all permitted environment behavior. Include scheduler/fairness assumptions when checking progress.

Read [references/checking-and-reporting.md](references/checking-and-reporting.md) when choosing a backend or writing findings. For a complete dependency-free demonstration, read and run [references/boolean-example.md](references/boolean-example.md).

## Execute and diagnose

Choose exhaustive enumeration for genuinely finite domains, an installed SAT/SMT or model-checking backend for a supported encoding, or the pinned Lean project for explicit proof obligations. Keep the encoding and commands in the requested output location or a scratch directory, separate from authoritative graph records. Do not use `eval` on specification text. Inspect the generated encoding against the clause mapping before trusting its result.

Run the check. Retain tool/version, specification and encoding hashes, bounds, assumptions, commands, results, and a witness, trace, conflicting set or derivation. An unavailable tool, timeout, `unknown`, or incomplete search is inconclusive. Inspect SAT witnesses against the original clauses; recheck conflicting sets and their assumptions. An UNSAT result diagnoses the encoding; report an original-specification inconsistency only to the extent the translation is justified.

When practical, shrink a conflict by removing clauses and rechecking. Call it inclusion-minimal only after every single-clause removal is satisfiable with the background fixed; this does not establish minimum cardinality. Include indispensable background assumptions and required scenarios in the finding, even if the backend omits them from its core. Check the full selected set, not only the easiest clauses.

## Deliver evidence and preserve scope

Lead with findings and their scope. For each finding, give clause IDs/locators, the interpretation, catalog IDs and semantic mapping, the conflict or failing input, reproducible evidence, and limitations. Distinguish demonstrated conflicts, conditional conflicts, ambiguities, missing requirements, and inconclusive checks. A finite search with no conflict supports only its stated domain/bound unless a completeness argument applies.

After reporting a demonstrated conflict, ask whether the user wants to see what they would have to give up to restore consistency, unless they already asked for that analysis. Run tradeoff analysis only after the user explicitly requests or accepts it. If they decline or have yet to answer, keep the conflict finding and continue independent work. After opt-in, follow the [tradeoff analysis procedure](references/checking-and-reporting.md#optional-conflict-tradeoff-analysis). Permission to analyze leaves the normative requirements unchanged. Keep specification findings outside catalog records. For required missing mathematics, use the acquisition workflow and the user's retention choice. New graph claims still require consulted sources and the repository's full build/validation workflow. For Lean, follow `lean/README.md`; prove contradictions from explicit hypotheses without global axioms or `sorry`, and require fresh compilation before claiming a proof. A proof conditional on inconsistent hypotheses does not establish that those hypotheses have a model.

This skill lives in the requested `ai/skills/` location. Agents can read it explicitly; automatic discovery depends on the host's skill configuration. Keep it attached to this checkout so its infrastructure links resolve.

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
