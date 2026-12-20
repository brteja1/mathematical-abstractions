# Catalog storage and maintenance

[Repository overview](../README.md). Run commands from the repository root.

Key subject areas include logic and foundations (including [fuzzy sets and fuzzy logic](../docs/FUZZY_LOGIC.md)), algebra and linear algebra, probability and statistics (including [stochastic processes](../docs/STOCHASTIC_PROCESSES.md)), geometry, data structures, data modelling (including [Codd relational algebra](../docs/RELATIONAL_ALGEBRA.md) and [SKOS Core ontology semantics](../docs/SKOS.md)), programming semantics, concurrency, cryptography and information theory. See the concept index for current coverage and individual concept pages for definitions, assumptions and sources.

Programming-semantics coverage includes [coroutines and cooperative execution](../docs/COROUTINES.md), with explicit resume/yield lifecycles, waiting and scheduler handoff, and [compiler transformation obligations for LLVM and MLIR](../docs/COMPILER_TRANSFORMS.md), including memory, numeric, control-flow, concurrency and runtime profiles.

## What each concept records

- A definition, notation, carrier, equality convention and chosen mathematical basis.
- Operations with signatures, preconditions, outcomes and definedness.
- Axioms, laws and theorems with stable identities, assumptions, applicability and derivation premises.
- Typed links to prerequisites, specializations and related concepts, without automatic axiom inheritance.
- Source references, precise locators and provenance notes.
- Separate Lean model and proof-witness bindings where available.

## Installation

Clone this repository and run `make` to install ONTFS and build the catalog, viewer and ontology. See [INSTALL.md](../INSTALL.md) for prerequisites, setup, usage and troubleshooting.

The optional Lean project pins Mathlib and [CSLib](https://github.com/leanprover/cslib) for mathematical and computer-science models. Its [CSLib bridge](../lean/Catalog/CSLib.lean) proves correspondence of the existing labelled paths and finite traces with CSLib's transition systems. Each additional abstraction still needs an explicit mapping and proof.

After reviewing catalog changes against their Lean mappings, run `make update-lean-bindings` to refresh binding fingerprints, then `make check-lean` and `make test-lean`. Preview changes with `LEAN_FLAGS=--dry-run`, or select bindings with `LEAN_IDS="Graph BipartiteGraph"`. See the [Lean workflow](../lean/README.md).

## Storage and fields

| Location | Role |
| --- | --- |
| [`docs/`](../docs/README.md) | Topic guides, architecture and workflow documentation; start with the documentation index. |
| [`lean/`](../lean/README.md) | Pinned Lake project, Lean sources, bindings and proof-target registries. |
| [`ai/`](../ai/README.md) | Agent skills, skill consistency contract and evaluation fixtures. |
| [`examples/`](../examples/) | Runnable examples with their specifications and explanations beside the code. |
| [`scripts/`](../scripts/) and [`tests/`](../tests/) | Catalog tools, build/check commands and regression tests. |
| [`ontology/`](../ontology/) and [`deps/`](../deps/) | Ontology schema and pinned ONTFS dependency. |
| `sdd-docs/formal-reasoning/` | Local task decisions, mappings and retained evidence; mostly ignored by Git. |
| [`concepts/`](../concepts/) | One editable Markdown file per concept, with typed links, backlinks, readable operations/claims, and an authoritative marked JSON record block. |
| [`data/shared.json`](../data/shared.json) | Authoritative categories, concept kinds, vocabulary and shared sources. |
| [`CATALOG.md`](../CATALOG.md) | Maintained subject guide with representative records and topic links. |
| [`CONCEPTS.md`](../CONCEPTS.md) | Generated complete concept index. |
| [`COVERAGE.md`](../COVERAGE.md) | Generated counts and basis coverage, not a completeness certificate. |
| [`visualization/template.html`](../visualization/template.html) | Readable page shell for the standalone viewer. |
| [`visualization/styles.css`](../visualization/styles.css) | Viewer theme, graph styles and responsive layout. |
| [`visualization/app.js`](../visualization/app.js) | Organized graph rendering, labels, selection, details and camera behavior. |
| [`visualization/index.html`](../visualization/index.html) | Generated offline page with the styles, script and catalog embedded. |

Edit concepts directly in their `concepts/<shortForm>.md` files. Each file stores its authoritative structured records in a marked JSON block; the readable sections above that block are generated from those records. Update definitions, operations, claims and references in that block, then run `make` to refresh the page, links, indexes, viewer and ontology. Shared vocabulary and sources live in `data/shared.json`.

ONTFS supplies the generated RDF projection for SHACL validation and SPARQL coverage reporting. Ordinary catalog queries and viewer generation read the Markdown records directly. See the [editing workflow](../INSTALL.md#edit-and-validate).

See [agent workflows](../docs/AGENT_WORKFLOWS.md) for proof planning, test design and specification consistency reviews, and [AGENTS.md](../AGENTS.md) for the catalog's contribution requirements.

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

For AI build/check execution, follow the [Make workflow](../docs/MAKE_WORKFLOW.md): quiet commands, retained full logs, impact-based target selection and fresh evidence. Tup integration is deferred.

## Lean formalization

Every concept page now includes a readable mathematical formulation and the selected Lean declaration, with its carrier/assumption mapping, source module and limitations. Registered witness claims also show their quantified Lean proposition and direct premise mapping. These fields live in the authoritative Markdown JSON records and are visible in the offline viewer. Read excerpts in their linked module context; library aliases are interpretations, and partial models retain their missing obligations. `make check-lean` rejects excerpts or mappings that drift from the Lean sources/bindings. The local formulation sources are distinct from independent mathematical references and do not repair historical citation gaps.

The [`lean/`](../lean/README.md) Lake project provides models or explicitly partial interfaces for all current catalog concepts, with pinned Lean/Mathlib versions and individually mapped law/theorem witnesses. A separate [`bindings.json`](../lean/bindings.json) links stable catalog IDs to declarations, expected types, premise mappings and limitations. `make test-lean` compiles and audits witnesses, rejects admitted or fabricated proofs, and records fresh compiler evidence. Model coverage does not mean every catalog claim has been proved. See the [formalization guide](../lean/README.md) for setup, coverage and adding a new theorem.

## ONTFS ontology backend

Bounded agent search uses ontology declarations to select text fields. See
[agent text discovery](../docs/ONTOLOGY.md#agent-text-discovery) for the policy and extension rules.

[ONTFS](https://github.com/brteja1/ONTFS) is a local ontology knowledge-graph tool for organizing and querying linked records. This repository uses it to expose the catalog through RDF/SPARQL, validate graph constraints with SHACL, and retrieve bounded context for AI test design. Markdown remains the authoritative source. See the [ontology guide](../docs/ONTOLOGY.md) for the model and query workflow.
