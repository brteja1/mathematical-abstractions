# Targeted specification-strength checks

## Previous requirements retained

SS-0. Preserve contract-examples.md CE-0 through CE-5, input coverage,
nonvacuity, generated-artifact retention, catalog retrieval and proof admission.
Current guidance derives contract-based allowed and rejected outcomes but does
not explicitly try an incorrect implementation against the contract.

## Approved addition

SS-1. For selected behavioral guarantees, challenge the contract with a plausible
incorrect outcome or a small incorrect implementation. Trace the trial to clauses,
inputs, assumptions and observations; scale the effort to the task.
SS-2. If the trial satisfies the contract but violates an intended guarantee,
report the missing guarantee or ambiguity. A disagreement with unstated intent
is not a demonstrated violation of the normative contract.
SS-3. Preserve normative specifications. Keep trial variants and evidence in task
artifacts. Any repair to normative requirements needs its own authorized revision.
SS-4. Treat failed proofs, timeouts and incomplete checks as inconclusive for
specification weakness. Distinguish review, bounded tests and universal proofs.
SS-5. Extend the existing shared example guidance and validation route. No full
mutation campaign, fixed count, backend, reviewer or new proof gate is required.

## Acceptance and assumptions

For a sorting contract requiring only sorted output, document that always returning
an empty list satisfies that clause but loses the input elements. Identify element
preservation as missing if required by intended behavior. A complete sorting contract
rejects that trial for a nonempty input. Do not edit either trial into the production
contract. Reviewers can locate clauses, trial, result and evidence limits.
This is workflow guidance, not a claim of agent efficacy. No new assumptions or
unresolved decisions. Source: user-approved next proposal, 2026-12-20.
