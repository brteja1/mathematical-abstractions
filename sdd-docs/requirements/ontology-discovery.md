# Ontology discovery requirements — revision 1

Source: user request, 2026-12-18: improve the catalog ontology for agent discovery,
using SDD guidance recalled through mymem capture
urn:mymem:node/08dc8022-9bd1-468d-a7a6-83cc0b8299f0.
Previous revision: no task-specific contract. Existing search uses fixed fields.

Supplied intent: better agent discovery. The clauses below are agent-selected
implementation requirements within that scope, not a claim of user review.

- OD-1: Declare a text discovery property in the ontology. Mark all currently
  searched concept and operation text fields as subproperties. Search must select
  fields through explicit subproperty paths, without an inference engine.
- OD-2: Preserve case-insensitive literal substring search, distinct concept IDs,
  category filtering, pagination, budgets, freshness checks and invalid-input errors.
  Match concept text and explicitly linked operation text only. Empty text with
  a category remains allowed; empty text without a category remains an error.
- OD-3: An extra literal field declared as a discovery subproperty must be searchable
  without a Python field-list edit. Unmarked fields must not cause a match.
- OD-4: Preserve stable IDs, authoritative records, provenance, dependency pins and
  explicit-link semantics. Discovery does not prove suitability or inherit laws.
- OD-5: Deliver regression evidence, mapping, task index, and the user-authorized
  navigator and event logs. Preserve all edits present at task entry.

Assumptions: the pinned backend can evaluate SPARQL property paths. This is a
metadata retrieval change. No new mathematical claim or concept is required.
No latency target or agent efficacy claim is supplied or assumed.
Consistency method: constructive review of the complete OD-1..5 set. A finite
RDF graph with one concept, one operation, marked and unmarked literal fields
admits both matches and misses. Deduplication, filtering and paging operate on
this selected set. No clause requires contradictory output for the same input.
Required boundary inputs are explicitly admitted or rejected by OD-2.
This is a documentary consistency argument, not a universal implementation proof.
