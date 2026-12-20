# Generated check evidence

Change: GENERATED-EVIDENCE-001. User approved this change on 2026-12-20.

## Previous revision

GE-0. Retain complete check logs, commands, exit status and input identity.
Apply existing evidence freshness and admission rules. The Make workflow and
verification maintenance already require these items. They do not explicitly
require separate generated input and transformed output files for ad hoc checks.

## Approved revision

GE-1. Preserve GE-0 and existing receipt formats, evidence kinds and admission rules.
GE-2. When a reported result depends on generated test inputs or transformed
outputs, retain those files in the task evidence directory. Record the generating
command and link the files from the result. This includes ad hoc checks outside
the assurance runner.
GE-3. Mark reconstructed or missing artifacts explicitly. A later rerun is new
evidence, not recovery of the original run.
GE-4. Put the shared rule in verification-maintenance.md and link to it from
sdd-verify. Do not change PDD Kit or add receipt fields.

## Scope and acceptance

This is a documentary policy change. No retrospective reconstruction or rerun
is required. A reviewer can locate retained inputs and outputs from the reported
result without rerunning the check. Historical gaps remain explicit.
No catalog mathematics, runtime behavior, dependency pin or proof claim changes.
No new assumption or unresolved user decision is required.
