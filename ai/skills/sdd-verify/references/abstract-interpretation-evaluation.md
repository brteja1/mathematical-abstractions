# Evaluate abstract interpretation guidance

Separate functional checks from measurements of LLM efficacy.

## Functional checks

Freeze contracts and expected observations before the run. Include safe/faulty
programs, invalid invariants, infeasible branches, empty domains, infinite bounds,
loop limits, and unsupported semantics. Replay failures against the actual target.
Use a separate concrete oracle where possible. Record shared code dependencies.
Compare adapters only on their common declared semantic subset.

Use at least two source-language profiles before claiming portability in practice.
Consult the target language specifications for each profile. For example, one
profile can use exact integers and another can require wrapping or rounding.
Reject the second if the backend only models the first. Illustrative profiles
are not validated adapters. Check mutations that remove initial coverage, an edge,
a fault condition, or a source feature. Report false-safety results first.
Retain cases, seeds, commands, proof audits and failed runs. Finite agreement is
not refinement evidence for all inputs.

## Matched LLM evaluation

Follow the [paired evaluation protocol](../../../evaluations/README.md).
Give both arms the same prompt, source, contract, catalog access, tools, model
configuration and time/token limits. Use fresh sessions. Expose skill guidance
only to treatment. If tools also differ, report a tool-plus-skill comparison.
Keep expected results, mutation keys, reference proofs and evaluator files out
of both sessions. Freeze tasks before sessions start. Include held-out defects
and correct implementations. Retain translation failures in the report.

Measure false safety claims, source defects detected, false alarms, admitted input
coverage, inconclusive/unsupported results, translation failures, and time/token
cost. Check supporting evidence as well as status words. Report model proof
success separately from source correctness. Repeat pairs to estimate variability.
Keep reports outside the repository. Unmeasured fields stay empty, not zero.
Fixtures, same-author cases, and paired adapter execution do not measure LLM
improvement. Published prompts alone do not establish efficacy.
