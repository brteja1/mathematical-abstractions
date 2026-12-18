---
name: abstraction-discovery
description: Compatibility entrypoint for sdd-discover-abstractions. Use sdd-discover-abstractions for new tasks.
---

# Compatibility entrypoint

Read and use [sdd-discover-abstractions](../sdd-discover-abstractions/SKILL.md). Keep existing receipt identities unchanged.
Use the same sdd-docs database and task records. Do not start a second workflow.

## Requirement change gate

For every requirement change, update the authoritative specification before code or any other document.
Read-only inspection is allowed. Gate metadata is the only earlier write exception.
Then check the complete revised requirement set for consistency, including retained clauses, required inputs, and nonvacuity.
Do not start design or implementation with failed, missing, stale, blocked, or inconclusive consistency evidence.
Use the [specification-first gate](../spec-driven-development/references/requirement-change.md#specification-first-gate).
Run its check before dependent edits, after handoff or resume, and before delivery.
If a new change appears during work, stop dependent edits and start a new gate.
This rule applies to standalone stages, repairs, extensions, and documentation changes.
