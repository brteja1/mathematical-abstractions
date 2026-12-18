# Test rationale

SF-1: unchanged specifications, code-first edits, document-first edits, additions, deletions, and SDD plan edits must fail.
SF-2: missing validation, failed/inconclusive/blocked results, partial-set scope, gaps, missing evidence, and premature implementation must fail.
SF-3: changed specification and evidence must fail. Existing gate IDs cannot overwrite history.
SF-4: shared source review and check-skills cover entrypoint routing. No agent efficacy experiment is claimed.
The success case permits code after validation. Preexisting unrelated edits remain valid starting inputs.
Tests use temporary Git projects, exact file bytes, and explicit exception/state assertions.
See tests/test_sdd_store.py RequirementGateTests and evidence/checks.log for actual results.
No universal consistency, adversarial receipt integrity, or editor interception is claimed.
