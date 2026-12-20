# Documentation

Start with the [repository overview](../README.md), [installation and validation](../INSTALL.md), or [complete concept index](../CONCEPTS.md). Concept records live in `concepts/`; these guides explain their scope and use.

## Mathematical topics

| Topic | Guide |
| --- | --- |
| Foundations and structured data | [Foundational data models](FOUNDATIONAL_DATA_MODELS.md) |
| Logic | [Logic](LOGIC.md), [fuzzy logic](FUZZY_LOGIC.md) |
| Statistics and probability | [Descriptive statistics](DESCRIPTIVE_STATISTICS.md), [stochastic processes](STOCHASTIC_PROCESSES.md) |
| Linear algebra and geometry | [Matrix decompositions](MATRIX_DECOMPOSITIONS.md), [geometric lattices](GEOMETRIC_LATTICES.md) |
| Information and coding | [Information theory](INFORMATION_THEORY.md), [Lean formulations and witness limits](LEAN_INFORMATION_THEORY.md) |
| Security | [Cryptography](CRYPTOGRAPHY.md) |
| Programming models | [Program structures](PROGRAM_STRUCTURES.md), [object-oriented models](OBJECT_ORIENTED_MODELS.md), [coroutines](COROUTINES.md) |
| Generic programming | [Generic programming](GENERIC_PROGRAMMING.md), [template metaprogramming](TEMPLATE_METAPROGRAMMING.md) |
| Databases | [Relational algebra](RELATIONAL_ALGEBRA.md) |

## Catalog and tooling

| Purpose | Guide |
| --- | --- |
| Catalog storage and maintenance | [Maintenance guide](CATALOG_MAINTENANCE.md) |
| AI skill selection and usage | [AI skills](../ai/README.md) |
| Viewer navigation and publishing | [Interactive atlas](../visualization/README.md) |
| Record schema and import conventions | [Imported schema](IMPORTED_SCHEMA.md) |
| Subject and specialization navigation | [Hierarchy](HIERARCHY.md) |
| RDF projection and validation | [Ontology](ONTOLOGY.md), [SKOS](SKOS.md) |
| Catalog subjects | [Catalog navigation](../CATALOG.md) |
| Lean setup and bindings | [Lean project](../lean/README.md) |
| Compiler obligations | [Compiler transformations](COMPILER_TRANSFORMS.md) |
| Agent retrieval and reasoning | [Agent workflows](AGENT_WORKFLOWS.md) |
| Build and verification execution | [Make workflow](MAKE_WORKFLOW.md) |
| Skill policy checks | [Skill consistency](SKILL_CONSISTENCY.md) |
| Optional skill navigation and logging | [Skill observability](SKILL_OBSERVABILITY.md) |
| Duplicate review tools and retained pilot evidence | [Duplicate audit](duplicate-audit/README.md), [semantic triage](duplicate-audit/TRIAGE.md) |

Repository entrypoints stay at the root. Topic guides live here, component READMEs explain their own directories, and example explanations stay beside their runnable sources. Generated concept pages, indexes and the standalone viewer are rebuilt from authoritative records. Local reasoning artifacts retain task evidence separately from these guides.
