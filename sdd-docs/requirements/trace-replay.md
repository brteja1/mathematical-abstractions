# Implementation-trace replay guidance

TR-0. Preserve existing model-checking, catalog, abstraction mapping, source
correspondence, evidence retention and proof admission rules, and all earlier
approved skill policies. Model counterexample retention remains required.
TR-1. When using implementation traces to check correspondence, map recorded
events/states to model actions/states and check observed steps against the model.
Record initial-state conditions, observations and relevant configuration.
TR-2. Treat unobserved internal steps explicitly through a justified mapping,
stuttering or internal-path policy. Missing logs or unknown mappings are gaps,
not automatically permitted transitions or implementation defects.
TR-3. Retain the trace, mapping, replay method/result and first mismatch when
one is found. Distinguish a mapping/instrumentation gap from a demonstrated
source violation; report incomplete checks as inconclusive.
TR-4. Finite successful replay establishes only trace compatibility for the
recorded scope. It does not prove universal refinement, fairness or liveness.
TR-5. Extend formal-model-checking using existing evidence formats. No new
backend, mandatory instrumentation or fixed trace count is required.

Acceptance: a trace recording successful removal from an empty queue fails
against an explicit model forbidding that action, provided the initial state,
logging and state/action mapping are justified. If the trace is incomplete,
report the uncertainty. An allowed trace can replay successfully without a
universal claim; no trace available remains an explicit coverage gap when
trace-based evidence is needed. No external/runtime behavior is assumed proven.
Source: user-approved proposal, 2026-12-20. This is guidance, not efficacy evidence.
