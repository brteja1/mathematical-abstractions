# Contract-derived examples

Change: CONTRACT-EXAMPLES-001. User approved this change on 2026-12-20.

## Previous revision

CE-0. Specification validation checks input coverage, nonvacuity and consistency.
Implementation review checks normative clauses against mappings and behavior.
Examples do not prove universal conformance. The previous policy does not require
expected and rejected outcomes to be recorded before implementation inspection.

## Approved revision

CE-1. Preserve CE-0, catalog retrieval, evidence kinds, consent, source provenance,
and proof admission. Preserve the approved generated-artifact retention rule.
CE-2. Before inspecting implementation for a selected behavioral obligation,
derive representative allowed outcomes and plausible wrong outcomes from the
normative contract. Record clause IDs, inputs, assumptions, observations and
the condition that admits or rejects each outcome. Scale the cases to the task.
CE-3. Do not invent an exact answer when the contract allows several answers.
Expose ambiguity or a missing guarantee when a plausible wrong answer cannot
be rejected. A failed proof alone does not establish a weak specification.
CE-4. If implementation was already read, disclose that fact. Do not claim
independent derivation or erase history. Reuse suitable existing contract cases.
CE-5. Link shared guidance from sdd-validate-spec and sdd-review. Distinguish
documentary expectations from executed tests or compiled proofs. Do not require
new backends, arbitrary case counts, mutation campaigns or external reviewers.

## Acceptance and scope

A reviewer can trace each selected case to a clause and see why its observation
is allowed or rejected before it is used to assess implementation. Nonbehavioral
obligations can record why example outcomes do not apply. This is documentary
workflow guidance, not evidence that agents will comply or find more defects.
No PDD Kit, graph, dependency or receipt schema change is required.
There are no new assumed requirements or unresolved user decisions.
