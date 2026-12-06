# Impact and consistency

Before: a Lean topic guide resides outside docs and docs lacks a central index. After: topical prose is under docs and reachable from the existing Lean/topic entrypoints. Root and component READMEs remain conventional entrypoints. File destinations are distinct; relative links must resolve from their new parent. No shared filename is treated as evidence of duplicate content.

Affected evidence: old location-based links to lean/INFORMATION_THEORY.md become stale; both known incoming references and moved outgoing links must be refreshed. Historical logs are historical, not rewritten. Existing Lean/compiler and graph receipts are not reused as evidence for this cleanup; their semantic inputs are unchanged. No ledger exists for this maintenance task.

Preservation: compare all preexisting tracked and untracked files outside the explicit change set by SHA-256; verify the moved content against the original with only path substitutions. Environment caches are not source. No concurrent edits are assumed during verification.

This is a documentary argument and finite filesystem check, not a solver or proof-assistant result.

After: source preservation and link existence checks passed (evidence/checks.json). The old guide path is absent and all active tracked incoming references have been migrated. No further invalidation was found within the documented scope. Existing pre-task evidence was not rewritten.

GEN-001/002: generated-file availability now requires a build after cloning. This expressly replaces immediate source-checkout availability; source retrieval and build-before-Pages-deploy guarantees remain. Direct reconstruction from an archive lacking the outputs provides a nonvacuous regeneration check. Full build/test/RDF results and ignored-index inspection pass for the working tree; no claim of remote workflow/deployment execution is made.
