# Specification-first requirement changes

SF-1 through SF-4 are defined in ../../requirements/specification-first.md.
Status: implemented. make -s test-ai passed (exit 0, 100 tests).
Verification: evidence/checks.log and evidence/inputs.json.
Source: current user requests and mymem capture urn:mymem:node/08dc8022-9bd1-468d-a7a6-83cc0b8299f0.
The original specification was written before source or other document changes in this task.
The executable gate was not yet available. No retrospective gate receipt is claimed.
Skills read: ai/skills/spec-driven-development/SKILL.md, ai/skills/sdd-specify/SKILL.md,
ai/skills/sdd-maintain/SKILL.md, ai/skills/sdd-validate-spec/SKILL.md, ai/skills/sdd-implement/SKILL.md,
and /home/raghub/.codex/skills/.system/skill-creator/SKILL.md.
Shared verification-maintenance and catalog-lookup-log references apply.
Optional observability is disabled. No LHL or catalog mathematics is needed.
See decisions.md, consistency.md, tests.md, derivations.md, catalog-lookup-log.md.
Impact: gate CLI, all skill entrypoints, project-store contract, AGENTS routing, and reviewed source hashes.
Earlier AI receipts remain historical. Unrelated worktree edits are retained.
Recheck after gate logic, routing, receipt schema, or snapshot scope changes.
Query: rg -n 'SF-2|consistency|test_design' sdd-docs/formal-reasoning/specification-first tests/test_sdd_store.py
