# Ontology discovery: sdd-test

Supplied requirement: improve agent discovery, with mymem SDD guidance.
Assumed requirements: OD-1..5 select a bounded metadata policy change.

The [task index](../formal-reasoning/ontology-discovery/README.md) gives the
mapping, decisions, derivation, test rationale and evidence limits.
The [specification](../requirements/ontology-discovery.md) is authoritative.
Gate DISCOVERY-001 covers this revision. No other requirement change is declared.

Result: regression design covers marked and unmarked fields, concept values,
operation values, transitive declarations and resource-value exclusion.
Execution results are in the task logs/result.json and logs/checks.log.

Execution: make -s build test test-rdf test-ai passed (exit 0).
Complete logs and input identity are retained in the linked task folder.
