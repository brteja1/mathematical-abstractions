---
name: sdd-plan
description: Plan traced implementation increments for new software, repairs, and requirement changes.
---

# sdd-plan

Read the requirements, design, mappings, and impact report. Plan dependency-ordered increments. Link each task to an obligation or a justified setup dependency. Define the check for each increment. Check both directions: every obligation has work, and every task has a reason. Record preserved guarantees and evidence that must be refreshed. Resolve blocking plan gaps before dependent code changes.

## Project record

Before work, read the [project store contract](../spec-driven-development/references/project-store.md).
Check the database baseline and affected records. Use the new-development, repair, or requirement-change route.
Update the same project records. Do not create a competing contract.

Write the stage outcome under `sdd-docs/plans/<task-id>.md`.
Record inputs and fingerprints, supplied and assumed requirements, decisions, output links, gaps, status, and the next handoff.
Use stable IDs. Append a database record for the outcome and its dependencies.
Write human-readable outputs in ASD-STE100 English. Use the [writing guide](../spec-driven-development/references/ste-writing.md).
Keep derivations, lookup logs, proof sources, counterexamples, and check logs in `sdd-docs/formal-reasoning/<task-id>/`.
Required evidence is separate from optional observability. Carry task-scoped consent across handoffs.

Read the orchestrator's [catalog and evidence discipline](../spec-driven-development/SKILL.md#catalog-and-evidence-discipline) before catalog-backed work. Read the relevant method skill before executing it. Report missing mathematics and invoke acquisition before dependent work. For LHL, ask for explicit task-scoped consent before setup, modeling, execution, or proofs. Pending or declined means no LHL use.
