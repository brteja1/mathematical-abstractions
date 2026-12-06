# Make workflow for repository AI tasks

Use the existing Make targets. Tup integration is deferred by the user's
2026-12-06 decision. The isolated viewer benchmark measured reduced log tokens
from quieter commands; it did not establish incremental Tup savings or total
agent-token savings. This policy applies across repository AI workflows.

## Select the required work

Read the task's impact record and the validation requirements in
[AGENTS.md](../AGENTS.md). Use the smallest relevant target set that includes
all mandatory checks. Typical routes are:

| Changed inputs | Build/check route |
| --- | --- |
| Catalog Markdown records or shared graph data | `make -s build`, then `make -s test test-rdf` |
| Viewer shell, CSS or JavaScript | `make -s markdown`, applicable viewer checks and inspection |
| Skill policy or retrieval tooling | `make -s test-ai` (includes `check-skills`); review the skill contract before updating its baseline |
| Lean sources, bindings or formulations | `make -s check-lean test-lean`, plus any graph checks required by changed graph records |
| Assurance pilot/checker changes | Applicable AI tests and `make -s test-assurance` for compiler-backed pilot/rejection checks |
| Documentation only | Relevant link/policy checks; graph and Lean suites only when their inputs or obligations are affected |

These are routes, not waivers of task-specific checks. A successful `test-ai`
already includes `check-skills`; repeat it only for changed inputs or a specific
review requirement. Multiple compatible goals in one Make invocation share
prerequisites, but different recipes can still run the same underlying checker.
Keep graph generation before validation; avoid `-j` for overlapping generators
and checks unless their independence has been established.

## Generated files and Git

`make` regenerates `CONCEPTS.md`, `COVERAGE.md` and
`visualization/index.html`; these standalone outputs are ignored by Git.
After a fresh clone, build before using them or running freshness checks.
`make markdown` regenerates the index and viewer without ONTFS; coverage needs
`make` or `make coverage-report`. Keep the viewer template, styles, JavaScript,
scripts, ontology definitions and authoritative catalog data tracked.
Concept Markdown files include generated prose alongside authoritative JSON
blocks, so the files themselves remain tracked. GitHub Pages builds the viewer
before publishing it; it does not require a committed generated HTML file.

## Keep output small and evidence complete

Use `make -s TARGET...` to suppress recipe echoes. Programs retain their own
output and exit behavior. Capture complete stdout/stderr in the task's required
verification evidence directory and report the command, status, relevant counts
and log path. For example, run from the repository root, substituting the current
task folder and a new filename for each run:

```sh
log=mathematical-abstractions-formal-reasoning/TASK/evidence/test-ai-RUN.log
mkdir -p "$(dirname "$log")"
if make -s test-ai >"$log" 2>&1; then
    status=0
else
    status=$?
fi
printf 'make test-ai: exit=%s; full log=%s\n' "$status" "$log"
exit "$status"
```

Retain command, relevant source/checker/tool fingerprints and environment with
the evidence; an exit code alone is not a freshness receipt. On failure, inspect
the retained diagnostics, report the relevant error and resolve it before claiming
a pass. Do not discard errors with `|| true` or lose Make's exit status through a
pipe. Existing required evidence is separate from optional skill observability;
this guidance does not opt into telemetry or attempt archives.

For catalog records, keep the existing complete-fetch policy: narrow the query
before fetching, then read every selected record in full and recover truncation.
Do not use log capture to substitute a summary for required mathematical reads.
Use supported compact summaries (such as assurance `--summary`) for status;
retain authoritative full receipts.

## Reuse evidence with current inputs

Most current Make build/check targets are `.PHONY` and rerun their recipes.
`-s` changes log volume only. Do not infer verification freshness from `make -q`
or add timestamp-only success stamps around validation. Let existing mechanisms
such as Lake and the ONTFS installation target track their own dependencies.

After a successful check, reuse it within the task only after checking that its
relevant sources, generated inputs, checker/configuration, tools and assumptions
are unchanged. Prefer existing executable freshness checks for Lean/assurance
receipts. If dependencies are uncertain, rerun the affected check. Preserve
failed/stale evidence and link its replacement. Follow
[verification maintenance](../ai/skills/spec-driven-development/references/verification-maintenance.md).

Future Make incrementality changes need declared inputs and outputs, deletion
and input-inventory handling, generated-input ordering, and comparisons against
clean builds after relevant and unrelated edits. Preserve stale-artifact and
local-edit rejection. The viewer benchmark is an experiment, not production
freshness evidence; no production caching is introduced by this policy.
