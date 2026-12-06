# Repository layout cleanup

Status: complete; scoped checks pass. Baseline: existing dirty working tree; see evidence/baseline.json.

LAYOUT-001: keep topical guides in docs; relocate lean/INFORMATION_THEORY.md without losing content or confusing it with the existing catalog overview.
LAYOUT-002: make documentation and directory roles discoverable from README and docs/README.md.
LAYOUT-003: remove disposable local Python bytecode only; preserve sources, user changes, pinned dependencies, runtime projections and historical evidence.
LAYOUT-004: repair relative links and check preservation and reference integrity.

Maintenance scope: no lifecycle ledger or mathematical proof is needed for documentation relocation. Requirements originate in the user cleanup request; directory conventions are implementation choices.

Skills read and selected: /home/raghub/.agents/skills/mymem/SKILL.md (recall); ai/skills/spec-driven-development/SKILL.md and references/verification-maintenance.md (scaled maintenance); ai/skills/implementation-conformance/SKILL.md and references/assurance-review.md (same-agent final review). Optional observability declined.

Plan: inventory and baseline (001/003); move and fix links (001/004); index directory roles (002); delete only inventoried bytecode (003); compare content, links, and baseline files (004). No code, catalog mathematics or dependency changes are planned.

Rationale index: [decisions](decisions.md), [impact and consistency](consistency.md), [derivations](derivations.md), [lookup log](catalog-lookup-log.md), [checks](tests.md), evidence/.

Maintenance: read PROJECT_MEMORY.md and this index before further modifications; refresh checks after moves, reference or inventory changes. These artifacts document the cleanup, not mathematical correctness or independent review.
