# Mathematical Abstractions

A knowledge graph of mathematical abstractions for modeling software, developing formal proofs, and deriving software tests. The catalog describes mathematical behavior independently of particular implementations, making definitions, assumptions and reusable properties available to people and AI agents.

Start with the [concept index](CONCEPTS.md), explore the [interactive atlas](https://brteja1.github.io/mathematical-abstractions/), or query selected records with Python.

Key subject areas include logic and foundations (including [fuzzy sets and fuzzy logic](docs/FUZZY_LOGIC.md)), algebra and linear algebra, probability and statistics (including [stochastic processes](docs/STOCHASTIC_PROCESSES.md)), geometry, data structures, data modelling (including [Codd relational algebra](docs/RELATIONAL_ALGEBRA.md) and [SKOS Core ontology semantics](docs/SKOS.md)), programming semantics, concurrency, cryptography and information theory. See the concept index for current coverage and individual concept pages for definitions, assumptions and sources.

Programming-semantics coverage includes [coroutines and cooperative execution](docs/COROUTINES.md), with explicit resume/yield lifecycles, waiting and scheduler handoff, and [compiler transformation obligations for LLVM and MLIR](docs/COMPILER_TRANSFORMS.md), including memory, numeric, control-flow, concurrency and runtime profiles.

Run `make` after cloning to generate `CONCEPTS.md`, `COVERAGE.md` and `visualization/index.html`. These standalone build outputs are ignored by Git. `make markdown` generates the concept index and viewer using only Python’s standard library.

## What each concept records

- A definition, notation, carrier, equality convention and chosen mathematical basis.
- Operations with signatures, preconditions, outcomes and definedness.
- Axioms, laws and theorems with stable identities, assumptions, applicability and derivation premises.
- Typed links to prerequisites, specializations and related concepts, without automatic axiom inheritance.
- Source references, precise locators and provenance notes.
- Separate Lean model and proof-witness bindings where available.

## Browse online

The [interactive atlas](https://brteja1.github.io/mathematical-abstractions/) supports subject categories, specialization hierarchies, search, relationship filters, concept details, keyboard selection, pan and zoom. Concept links open the corresponding Markdown records on GitHub. The standalone [`visualization/index.html`](visualization/index.html) also works offline.

Choose **Subjects**, **Specializations**, or **Dependencies** in the atlas. Subjects use nested arcs; the other views place general concepts or prerequisites above their dependents. Dependency cycles share a level. See the [hierarchy guide](docs/HIERARCHY.md) for navigation and relationship conventions.

Subject categories use `parentCategory` in `data/shared.json` for nesting. Broad subjects appear on outer arcs; subsubjects appear on inner arcs within the same angular span. Selecting a subject includes its subsubjects; this navigation hierarchy does not imply concept specialization or axiom inheritance.

The [Pages workflow](.github/workflows/pages.yml) rebuilds, validates and publishes the viewer on pushes to `main`.

In **Settings → Pages → Build and deployment**, select **GitHub Actions** as the source to use this workflow. It publishes the rebuilt viewer directly at the site root. For local use, run `make markdown` and open `visualization/index.html`. The root `.nojekyll` marker prevents Jekyll from interpreting mathematical Markdown when serving a prepared static tree. Branch publishing from a source-only checkout does not include the ignored generated viewer; use the Actions workflow for GitHub Pages.

## Installation

Clone this repository and run `make` to install ONTFS and build the catalog, viewer and ontology. See [INSTALL.md](INSTALL.md) for prerequisites, setup, usage and troubleshooting.

The optional Lean project pins Mathlib and [CSLib](https://github.com/leanprover/cslib) for mathematical and computer-science models. Its [CSLib bridge](lean/Catalog/CSLib.lean) proves correspondence of the existing labelled paths and finite traces with CSLib's transition systems. Each additional abstraction still needs an explicit mapping and proof.

After reviewing catalog changes against their Lean mappings, run `make update-lean-bindings` to refresh binding fingerprints, then `make check-lean` and `make test-lean`. Preview changes with `LEAN_FLAGS=--dry-run`, or select bindings with `LEAN_IDS="Graph BipartiteGraph"`. See the [Lean workflow](lean/README.md).

## Storage and fields

| Location | Role |
| --- | --- |
| [`docs/`](docs/README.md) | Topic guides, architecture and workflow documentation; start with the documentation index. |
| [`lean/`](lean/README.md) | Pinned Lake project, Lean sources, bindings and proof-target registries. |
| [`ai/`](ai/skills/spec-driven-development/SKILL.md) | Agent skills, skill consistency contract and evaluation fixtures. |
| [`examples/`](examples/) | Runnable examples with their specifications and explanations beside the code. |
| [`scripts/`](scripts/) and [`tests/`](tests/) | Catalog tools, build/check commands and regression tests. |
| [`ontology/`](ontology/) and [`deps/`](deps/) | Ontology schema and pinned ONTFS dependency. |
| `sdd-docs/formal-reasoning/` | Local task decisions, mappings and retained evidence; mostly ignored by Git. |
| [`concepts/`](concepts/) | One editable Markdown file per concept, with typed links, backlinks, readable operations/claims, and an authoritative marked JSON record block. |
| [`data/shared.json`](data/shared.json) | Authoritative categories, concept kinds, vocabulary and shared sources. |
| [`CATALOG.md`](CATALOG.md) | Maintained subject guide with representative records and topic links. |
| [`CONCEPTS.md`](CONCEPTS.md) | Generated complete concept index. |
| [`COVERAGE.md`](COVERAGE.md) | Generated counts and basis coverage, not a completeness certificate. |
| [`visualization/template.html`](visualization/template.html) | Readable page shell for the standalone viewer. |
| [`visualization/styles.css`](visualization/styles.css) | Viewer theme, graph styles and responsive layout. |
| [`visualization/app.js`](visualization/app.js) | Organized graph rendering, labels, selection, details and camera behavior. |
| [`visualization/index.html`](visualization/index.html) | Generated offline page with the styles, script and catalog embedded. |

Edit concepts directly in their `concepts/<shortForm>.md` files. Each file stores its authoritative structured records in a marked JSON block; the readable sections above that block are generated from those records. Update definitions, operations, claims and references in that block, then run `make` to refresh the page, links, indexes, viewer and ontology. Shared vocabulary and sources live in `data/shared.json`.

ONTFS supplies the generated RDF projection for SHACL validation and SPARQL coverage reporting. Ordinary catalog queries and viewer generation read the Markdown records directly. See the [editing workflow](INSTALL.md#edit-and-validate).

See [agent workflows](docs/AGENT_WORKFLOWS.md) for proof planning, test design and specification consistency reviews, and [AGENTS.md](AGENTS.md) for the catalog's contribution requirements.

## Query from AI agents

Repository skills require tool-based catalog retrieval before relying on mathematical abstractions. Agents must not browse catalog storage directly for facts, and must report required gaps before acquisition or dependent work. See the [catalog-use policy](ai/skills/sdd-test/references/catalog-use.md) for the retrieval boundary and explicit acquisition exceptions. Every querying skill maintains a task-local [lookup log](ai/skills/sdd-test/references/catalog-lookup-log.md) with actual commands, retrieved IDs, target mappings and misses across all semantic domains touched, including copied flags and attributes. Its rationale index links substantive decisions, consistency arguments and tests to requirements, catalog mappings and validation evidence for later queries. Deliver these artifacts in `sdd-docs/formal-reasoning/<task-id>/`; the [project memory note](sdd-docs/formal-reasoning/PROJECT_MEMORY.md) explains their roles, and `AGENTS.md` requires relevant skills and evidence-impact review on subsequent modifications.

Python 3 and the standard library are sufficient; no service, credentials, embedding model or network is needed.

```sh
python3 scripts/catalog.py list --search group
python3 scripts/catalog.py list --search "Galois field"
python3 scripts/catalog.py get "Galois field" --sections operations
python3 scripts/catalog.py name-collisions
python3 scripts/catalog.py list --category probability
python3 scripts/catalog.py get Group --sections operations
python3 scripts/agent_query.py node urn:csabs:concept/Group
```

Category queries include all descendant subjects and accept a suffix or full category ID; for example, `--category synchronization` includes Lock, Mutex and LamportBakery.

Retrieve provenance for any concept or stable claim/operation ID with `python3 scripts/catalog.py sources Group`; add `--members` for its operations, axioms, laws and theorems, or `--premises` for explicit derivation premises. `python3 scripts/catalog.py provenance --missing` audits source gaps; `source-usage SOURCE_ID` finds incoming citations. Results include source details, locators, notes, attribution kind and explicit pagination. See [source maintenance and queries](docs/PROVENANCE.md), including historical gaps and the distinction between direct citations, concept references and local Lean sources.

Every concept records `synonyms`: alternative names, acronyms and descriptive discovery labels within its stated mathematical profile. The CLI, bounded ONTFS search, duplicate auditor, Markdown index and offline viewer expose these names. `catalog.py get` and `agent_query.py` accept exact synonyms as well as stable IDs; the offline CLI also ignores case, punctuation and spacing in name lookup. `name-collisions` lists normalized names shared by concepts. Ambiguous lookup reports candidate IDs; use an ID to disambiguate. Name matches flag candidates for review and cannot guarantee absence of semantic duplicates. Keep convention-sensitive names qualified, such as “Tropical semiring (min-plus convention)”.

Commands emit JSON and read current Markdown records directly. `get` expands only requested sections; `node` fetches a selected stable concept/claim/operation/source ID. Focused fields are the default, with `--view lean` for needed typed material and `--view full` for complete records. Fetch a theorem by ID or request `--sections theorems` only when its result or proof is required. `neighbors` supports chosen edge types and incoming edges. Use a `dossier` only when the task needs its broader interface/prerequisite/claim closure; its node limit is not a relevance filter. Retrieve only needed omitted premises before relying on a truncated result.

The graph helps agents select definitions, assemble proof obligations, follow premises and derive test properties. Catalog statements and proof sketches are informal specifications; selected claims have separate compiled Lean witnesses. Applying either to software requires mapping the mathematical carriers, operations, equality and assumptions to the target API.

## Maintain and extend

1. Search names, synonyms, notation and meaning before adding a concept or claim. Reuse existing records when appropriate; keep distinct semantic variants explicit.
2. Edit the marked JSON array at the bottom of the relevant concept page. Keep the Concept and its operation/claim records together; shared claims have exactly one stored record and may be referenced from multiple concepts. Do not duplicate their IDs. To add a page, use the same block markers and filename equal to `shortForm`.
3. Add sources and vocabulary to `data/shared.json` as needed. Every new Concept/Axiom/Law/Theorem requires direct links to consulted sources, `sourceLocator`, `sourceNote` and `provenanceKind`. Derived claims need `dependsOn` and a meaningful proof sketch. Record actual source consultation dates and keep citation gaps visible.
4. Record carriers, equality, empty cases, totality, overflow, rounding, nondeterminism and concurrency assumptions as relevant. Explain specialization mappings; never infer automatic axiom inheritance.
5. Run the build and checks:

```sh
make build
make test
make test-rdf  # ONTFS SHACL validation and SPARQL count check
```

`make build` validates authoritative records, regenerates readable page bodies and backlinks, builds and validates the ONTFS projection, and rebuilds SPARQL coverage and the offline viewer. Changes to generated prose alone are overwritten; `make test` rejects stale Markdown pages, ontology projections, coverage and viewer data. Claims shared by pages are stored once in the first linked page by shortForm sort order after building. Find the marked record by stable ID to edit it.

Checks cover unique IDs and short forms, typed references, operation ownership, claim applicability, explicit bases and assumptions, acyclic derivation/specialization links, source provenance, page links and generated-artifact consistency.

Validation checks structure and citation metadata. Mathematical correctness, source entailment and informal-to-formal correspondence require separate review; compiled proof evidence is checked through the Lean workflow.

For AI build/check execution, follow the [Make workflow](docs/MAKE_WORKFLOW.md): quiet commands, retained full logs, impact-based target selection and fresh evidence. Tup integration is deferred.

## Acquiring missing mathematical abstractions

The [sdd-acquire-abstractions skill](ai/skills/sdd-acquire-abstractions/SKILL.md) lets the AI workflows fill required gaps before returning to a problem. It reuses existing entries, prefers the pinned Lean/Mathlib and consulted primary sources, or constructs a sourced model. Lean checks establish satisfaction of the selected axiom basis and the additional claims needed by the task; they do not establish software refinement or absolute consistency.

After preparing definitions, mappings and compiled proofs, the agent offers **Promote to catalog (default)** or **Keep with this task**, waits for the choice, and resumes the original workflow. Unsupported assumptions require an explicit choice to continue conditionally. See the [runnable Lean example](ai/skills/sdd-acquire-abstractions/references/watermark-example.md) and [agent workflow](docs/AGENT_WORKFLOWS.md#missing-abstractions-and-proofs).

## Evaluating the AI skills

The [paired evaluation suite](ai/evaluations/README.md) provides twelve user prompts covering all seven skills, evaluator-only scoring criteria and matching workspaces with and without skill instructions. Harder cases assess code, specifications, test defect detection and readability through separate quality criteria and human comprehension questions. Both arms receive the same catalog and task inputs. Actual model runs and their limitations belong in the suite's results directory; fixture checks alone do not establish efficacy.

## AI skill for specification consistency

The AI skills retrieve context progressively: start with compact candidates and focused concept/operation records, fetch axioms/laws for the current obligation, and fetch theorems only when their results or proofs are needed. Lean excerpts and full records are opt-in through `--view lean` and `--view full`; operation-only interfaces are the default. Their shared [formulation guide](ai/skills/sdd-test/references/formulations.md) is consulted when typed correspondence or witness evidence is needed. Retained assumptions and partial-model limits remain explicit. Mathematical citations stay separate from local Lean sources queried with `sources ID --kind formulation`.

The [sdd-validate-spec skill](ai/skills/sdd-validate-spec/SKILL.md) guides agents in finding conflicting requirements and impossible operation contracts. It maps specification clauses to catalog definitions and explicit assumptions, then helps agents construct and execute suitable checks. It covers joint satisfiability, required input coverage, vacuous preconditions, and stateful or temporal obligations.

To use it, ask an agent:

> Read `ai/skills/sdd-validate-spec/SKILL.md` and check `path/to/spec.md` for inconsistencies. Report conflicting clause IDs, required scenarios, reproducible evidence, assumptions and unchecked obligations.

Agents can read the skill explicitly or register its directory using their host's skill-discovery mechanism. It reuses the standard-library catalog commands and, when available, the bounded ONTFS retrieval helper. Depending on the specification, checks may use exhaustive finite enumeration, an installed solver/model checker, or Lean. The skill does not install a general-purpose consistency solver.

The [runnable Boolean example](ai/skills/sdd-validate-spec/references/boolean-example.md) uses only Python's standard library. It demonstrates a conflict missed by pairwise checks, an input with no permitted output, and verification of a proposed repair. The [checking and reporting guide](ai/skills/sdd-validate-spec/references/checking-and-reporting.md) explains backend selection and evidence requirements.

The [duplicate-candidate audit](docs/duplicate-audit/README.md) applies these workflows to catalog maintenance. Run `python3 scripts/audit_duplicates.py --limit 10` for a read-only review queue, or pass `--changed` with stable IDs for an incremental audit. Its [specification](docs/duplicate-audit/spec.md), mapping and tests distinguish heuristic similarity from mathematical equivalence.

The [semantic triage experiment](docs/duplicate-audit/TRIAGE.md) adds cached source context, AI review proposals and a concise [pilot report](docs/duplicate-audit/triage-pilot/report.md). Machine classifications remain separate from human receipts and catalog edits; coverage and independent-calibration limits are explicit.

Catalog and SHACL validation check structure; semantic consistency requires a justified model and a separate check. Findings distinguish demonstrated conflicts from ambiguities, conditional results and inconclusive searches. A bounded search or a single satisfying instance does not establish that every required input or behavior is supported.

## AI skills for specification-driven development

The lifecycle entrypoints connect intent to maintained evidence:
[sdd-specify](ai/skills/sdd-specify/SKILL.md),
[compositional-verification](ai/skills/compositional-verification/SKILL.md),
[implementation-refinement](ai/skills/implementation-refinement/SKILL.md),
[sdd-review](ai/skills/sdd-review/SKILL.md) with its
[assurance review mode](ai/skills/sdd-review/references/assurance-review.md), and the
[spec-driven-development orchestrator](ai/skills/spec-driven-development/SKILL.md).
The orchestrator includes [verification maintenance](ai/skills/spec-driven-development/references/verification-maintenance.md).
They reuse the existing mapping, consistency, acquisition, model-checking and test workflows.
The optional [LHL verification guide](ai/skills/spec-driven-development/references/lhl-verification.md) requires explicit user opt-in before LHL use and includes an [array-fill pilot with a pinned Lake Git dependency](examples/lhl/README.md).
See the [invocation prompt and ledger loop](ai/skills/spec-driven-development/references/invocation.md) for task inputs and practical usage.

The [shared ledger guide](ai/skills/spec-driven-development/references/assurance.md)
documents executable admission and freshness checks. The
[actual-source Lean pilot](examples/assurance-counter/README.md) proves properties
of its pure function, checks 208 example outputs and demonstrates defect and stale-evidence rejection
with `make test-assurance`. Tests, bounded checks, review and proof retain distinct scopes;
the gate does not establish human-intent correspondence or deployment correctness.

## AI skills for implementation and review

Use [sdd-design](ai/skills/sdd-design/SKILL.md) to translate a catalog-based specification into concrete types, API operations, equality/observations, state representations, errors and implementation obligations. Its [mapping template](ai/skills/sdd-design/assets/implementation-map.md) belongs beside the target software and records specification clauses, catalog IDs, decisions and evidence. When code generation is requested, the skill guides implementation from that mapping.

Use [sdd-review](ai/skills/sdd-review/SKILL.md) to compare code with the specification and mapping. It checks the mapping's interpretation as well as implementation behavior, distinguishes defects from ambiguities, and reports supported, violated and unchecked obligations with scoped evidence. The [worked stack example](ai/skills/sdd-design/references/stack-example.md) demonstrates a capacity mismatch that small push/pop tests can miss and includes runnable Python checks.

For example, ask an agent:

> Read `ai/skills/sdd-design/SKILL.md`, map `path/to/spec.md` to the API in `path/to/project`, then implement the resolved obligations using that project's conventions. Keep unresolved semantic decisions explicit.

> Read `ai/skills/sdd-review/SKILL.md` and review `path/to/project` against its specification and implementation mapping. Report clause/obligation IDs, counterexamples, execution evidence and unchecked behavior.

The skills reuse existing catalog retrieval, sdd-validate-spec and mathematical-test workflows. Read them explicitly or register their directories with the agent host; placing them in `ai/skills/` alone does not enable automatic discovery. They add no runtime dependency to generated software. Tests and abstract model proofs do not by themselves establish implementation refinement.

## AI skill for abstraction discovery

[`ai/skills/sdd-discover-abstractions/SKILL.md`](ai/skills/sdd-discover-abstractions/SKILL.md) guides agents in inspecting unannotated code, data structures, and APIs to uncover candidate mathematical abstractions. It maps operational signatures to catalog concepts (e.g., binary combination to `Monoid`, state reconciliation to `JoinSemilattice`, sorting/comparison to `TotalOrder`), evaluates governing algebraic laws (associativity, identity, transitivity, commutativity), produces counterexamples for violated laws, and recommends principled refactorings.

For example, ask an agent:

> Read `ai/skills/sdd-discover-abstractions/SKILL.md` and inspect `path/to/code.py`. Discover candidate mathematical abstractions, report broken algebraic laws or missing invariants with reproducible counterexamples, and propose an algebraic refactoring.

The [discovery guide](ai/skills/sdd-discover-abstractions/references/discovery-guide.md) catalogs common code anti-patterns and their mathematical causes; the [metrics aggregator example](ai/skills/sdd-discover-abstractions/references/metrics-example.md) demonstrates diagnosing broken associativity and refactoring into a sound Monoid.

## AI skill for formal model checking

[`ai/skills/formal-model-checking/SKILL.md`](ai/skills/formal-model-checking/SKILL.md) guides agents in formulating and verifying concurrent protocols, state machines, and distributed algorithms using formal model checkers (TLA+, Alloy, Z3). Grounded in catalog concepts such as `Lock`, `Mutex`, `LabelledTransitionSystem`, and `LinearTemporalLogic`, it structures state variables, atomic transition relations (`Init` and `Next`), safety invariants (such as mutual exclusion), and liveness properties under explicit fairness constraints.

For example, ask an agent:

> Read `ai/skills/formal-model-checking/SKILL.md` and model `path/to/protocol.md` with TLA+ or Alloy. Verify mutual exclusion and deadlock freedom against catalog concept `Lock`, and report any counterexample traces.

The [backend selection guide](ai/skills/formal-model-checking/references/backend-selection.md) compares verification engines and state-space mitigation techniques; the [mutex TLA+ example](ai/skills/formal-model-checking/references/mutex-tla-example.md) includes a complete Ticket Lock specification and an executable Python state-space explorer demonstrating invariant checking and error-trace generation.

## Optional skill observability

The [live local browser](docs/SKILL_OBSERVABILITY.md#live-local-browser) shows explicit work plans, prerequisites, transitions, and audit history while tasks run. Start it with `python3 scripts/skill_observability_live.py serve TASK`.

Use the [renderer-independent observability tools](docs/SKILL_OBSERVABILITY.md) to export task evidence, query bounded records, browse an offline navigator, or explicitly capture skill/check attempts. Existing assurance admission remains authoritative. Full evidence stays in files; compact summaries and focused queries reduce repeated log dumps. Thanks to [Archify](https://github.com/tt-a1i/archify) for the observability proposal and optional offline rendering integration. Optional symbol mappings show concepts used by functions and tests, their direct requirement links, and test targets, with source freshness and declared/reconstructed provenance.

## Repository skill consistency

`make check-skills` checks the 11 skills against a reviewed source baseline, local links, handoffs and a finite shared-policy model. See [the audit and limits](docs/SKILL_CONSISTENCY.md). It also runs as part of `make test-ai`; passing does not prove all natural-language instructions consistent.

## AI skill for abstraction-based tests

[`ai/skills/sdd-test/SKILL.md`](ai/skills/sdd-test/SKILL.md) guides agents from a software API to applicable mathematical concepts, axioms and laws, then to runnable tests. It covers API/operation mappings, definedness, numeric policies, nondeterminism and evidence limitations. Agents should read the skill explicitly or register this directory using their host's skill-discovery mechanism.

Its Python helper uses the ONTFS projection for compact searches and selected interfaces, claims, premises and direct citations. Responses have hard record/character budgets, pagination and depth-boundary flags; complete mathematical records are preserved. Stale or locally edited runtime graphs are rejected. After [installation](INSTALL.md):

```sh
.venv/bin/python ai/skills/sdd-test/scripts/query.py search queue --limit 4 --max-chars 4000
.venv/bin/python ai/skills/sdd-test/scripts/query.py interface Queue --limit 6 --max-chars 8000
make test-ai
```

The helper works from other repositories via its absolute path. See the skill's [retrieval guide](ai/skills/sdd-test/references/retrieval.md) for setup, source freshness, pagination and exact limits. No full graph dump or embedding service is needed.

### Acknowledgment

I would like to thank my colleague, Mr. Devendra Bhave, for introducing me to the technique of using mathematical abstractions to guide software test design.

## Lean formalization

Every concept page now includes a readable mathematical formulation and the selected Lean declaration, with its carrier/assumption mapping, source module and limitations. Registered witness claims also show their quantified Lean proposition and direct premise mapping. These fields live in the authoritative Markdown JSON records and are visible in the offline viewer. Read excerpts in their linked module context; library aliases are interpretations, and partial models retain their missing obligations. `make check-lean` rejects excerpts or mappings that drift from the Lean sources/bindings. The local formulation sources are distinct from independent mathematical references and do not repair historical citation gaps.

The [`lean/`](lean/README.md) Lake project provides models or explicitly partial interfaces for all current catalog concepts, with pinned Lean/Mathlib versions and individually mapped law/theorem witnesses. A separate [`bindings.json`](lean/bindings.json) links stable catalog IDs to declarations, expected types, premise mappings and limitations. `make test-lean` compiles and audits witnesses, rejects admitted or fabricated proofs, and records fresh compiler evidence. Model coverage does not mean every catalog claim has been proved. See the [formalization guide](lean/README.md) for setup, coverage and adding a new theorem.

## ONTFS ontology backend

Bounded agent search uses ontology declarations to select text fields. See
[agent text discovery](docs/ONTOLOGY.md#agent-text-discovery) for the policy and extension rules.

[ONTFS](https://github.com/brteja1/ONTFS) is a local ontology knowledge-graph tool for organizing and querying linked records. This repository uses it to expose the catalog through RDF/SPARQL, validate graph constraints with SHACL, and retrieve bounded context for AI test design. Markdown remains the authoritative source. See the [ontology guide](docs/ONTOLOGY.md) for the model and query workflow.

## SDD workflow and reusable project records

Use [spec-driven-development](ai/skills/spec-driven-development/SKILL.md) for new code, repairs, and changes to existing requirements. The stage sequence is specify, validate-spec, design, plan, implement, test, verify, and review. Use maintain to check drift and refresh affected evidence. Discovery and acquisition support any stage.

Each stage writes its outcome under `sdd-docs/`. The [project store contract](ai/skills/spec-driven-development/references/project-store.md) defines the JSON database, stable IDs, dependency links, fingerprint checks, and migration rules. Use `python3 scripts/sdd_store.py --help` for commands. The database checks declared-input freshness; the existing assurance runner still owns proof admission. See the [migration table](docs/SDD_MIGRATION.md) for earlier skill names.

The [language-neutral abstract interpretation method](ai/skills/sdd-verify/references/abstract-interpretation.md) defines semantic contracts, backend evidence and evaluation rules. The [integer pilot](examples/abstract-interpretation/README.md) tests one Python/Lean backend profile; it does not measure LLM skill efficacy.

Requirement changes use the [specification-first gate](ai/skills/spec-driven-development/references/requirement-change.md#specification-first-gate).
Update the specification first. Check the complete revised requirements for consistency before design or implementation.
