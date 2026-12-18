# Pilot tests

AI-P1..4: test interval operations, certificate rejection, concrete traces,
unsupported semantics, and analysis limits. Seven regression tests pass.
The separate functional evaluation passes 40 counter-loop cases and four extra
checks. Twenty loop cases are safe and twenty have faulty assertion bounds.

Test rationale, catalog operation mappings, oracle limits, and commands are in
formal-reasoning/abstract-interpretation/tests.md. Full logs and input hashes are
in formal-reasoning/abstract-interpretation/evidence/. The evaluator was written
after the analyzer. The same author selected its cases and expected answers.
This is a functional holdout with limited independence. No matched LLM sessions,
cost comparison, or skill-efficacy estimate is supplied.

Next: use independent tasks and equal budgets before measuring agent benefit.

Repository validation: make -s test-ai passed 88 tests with one compiler-backed skip. Relevant input hashes stayed unchanged. The pilot Make target passed.
