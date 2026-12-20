# Mathematical Abstractions

A knowledge graph of mathematical abstractions for modeling software,
developing formal proofs, and deriving software tests. It describes mathematical
behavior independently of particular implementations.

Definitions, operations, assumptions, laws and sources are available to people
and AI agents. Each concept states its carrier, equality and semantic limits.

Start with the [subject guide](CATALOG.md), the generated
[concept index](CONCEPTS.md), or the
[interactive atlas](https://brteja1.github.io/mathematical-abstractions/).

## Quick start

Clone this repository, then run from its root:

```sh
make
```

This installs the pinned ONTFS backend and builds the catalog, ontology,
coverage report and viewer. See [installation](INSTALL.md) for prerequisites
and troubleshooting.

For a build with only Python’s standard library:

```sh
make markdown
```

Open `visualization/index.html` to browse offline. The viewer, `CONCEPTS.md`
and `COVERAGE.md` are generated local outputs and are ignored by Git.
See the [atlas guide](visualization/README.md) for navigation and Pages setup.

## Query from AI agents

These queries need Python 3 and its standard library, with no service or credentials:

```sh
python3 scripts/catalog.py list --search group
python3 scripts/catalog.py get Group --sections operations
python3 scripts/agent_query.py node urn:csabs:concept/Group
```

Agents must retrieve mathematical facts through the catalog tools, preserve
assumptions and report required gaps before dependent work. See the
[agent workflows](docs/AGENT_WORKFLOWS.md) and [AI skills guide](ai/README.md).

## Guides

| Goal | Guide |
| --- | --- |
| Find mathematical subjects | [Catalog navigation](CATALOG.md), [topic guides](docs/README.md) |
| Install and validate | [Installation](INSTALL.md), [Make workflow](docs/MAKE_WORKFLOW.md) |
| Maintain and extend the catalog | [Storage and maintenance](docs/CATALOG_MAINTENANCE.md), [contribution requirements](AGENTS.md) |
| Select and use AI skills | [AI skills, prompts and evaluations](ai/README.md) |
| Browse or maintain the viewer | [Interactive atlas](visualization/README.md) |
| Work with formal models and proofs | [Lean project](lean/README.md) |
| Maintain workflow records | [SDD project records](sdd-docs/README.md) |
| Inspect sources and provenance | [Provenance](docs/PROVENANCE.md) |
| Understand RDF and SPARQL | [Ontology](docs/ONTOLOGY.md) |

## Storage and fields

`concepts/<shortForm>.md` contains each concept’s authoritative marked JSON
records. `data/shared.json` holds shared vocabulary and sources. Edit the JSON
blocks, then rebuild; readable page prose, backlinks and exports are generated.
See [record fields and maintenance](docs/CATALOG_MAINTENANCE.md).

## Evidence and limits

Catalog and SHACL checks validate structure and citation metadata, not mathematical
truth or source entailment. Counts do not establish mathematical completeness.

Lean models can be partial. Model coverage does not mean that all claims have
compiled proofs. Tests, bounded checks, review and proof retain distinct scopes.
See the [Lean guide](lean/README.md) and [skill evidence guidance](ai/README.md).

Subject nesting, prerequisites and specialization links do not transfer axioms.
Software refinement needs an explicit semantic mapping and suitable evidence.

## Acknowledgments

Thanks to Mr. Devendra Bhave for introducing abstraction-guided software test
design, and to [Archify](https://github.com/tt-a1i/archify) for the optional skill
observability proposal and rendering integration. Details are in the
[AI skills guide](ai/README.md).
