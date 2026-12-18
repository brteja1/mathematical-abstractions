# Abstract interpretation pilot

AI-P1..4 are supplied requirements from the user's 2026-12-18 pilot request.
Assumption: functional testing is the first experiment. No claim of improved LLM
reasoning is made without matched agent sessions.

The prototype checks exact integer control-flow graphs. The optional method is
in ai/skills/sdd-verify/references/abstract-interpretation.md. The implementation
is in examples/abstract-interpretation/analyzer.py. It supports constant and
variable-plus-constant assignment, constant upper-bound guards, assertions,
and halt. It rejects unsupported semantics.

Certificate acceptance requires initial coverage, edge closure, and assertion
validity. A round limit alone cannot pass. A separate concrete interpreter can
return assertion-failure traces. Safety does not establish termination.

Catalog mappings: urn:csabs:concept/IntervalDomain and
urn:csabs:concept/AbstractInterpretation. Operations map to interval bounds,
concretization, hull, guard intersection, addition, and transition closure.
See formal-reasoning/abstract-interpretation/catalog-lookup-log.md for full queries
and formal-reasoning/abstract-interpretation/derivations.md for the argument.

The solver and checker share abstract transfer rules. They are trusted Python
software. No compiled soundness proof, host-source correspondence, or agent
comparison is supplied. Keep the method optional. Next handoff: sdd-review can
assess a source mapping when a real target program is selected.

Evidence and input hashes: formal-reasoning/abstract-interpretation/evidence/.
