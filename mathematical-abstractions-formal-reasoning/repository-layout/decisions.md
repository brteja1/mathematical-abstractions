# Decisions

DEC-001 (LAYOUT-001): move the Lean detail guide to docs/LEAN_INFORMATION_THEORY.md; preserve docs/INFORMATION_THEORY.md as the subject overview. They contain distinct content, so deletion or merging by filename would lose useful material. Keep lean/README.md as its conventional project entrypoint.
DEC-002 (LAYOUT-002): add docs/README.md and expand the existing root storage table. Keep root README, INSTALL, AGENTS, CATALOG roadmap, generated indexes and the Pages redirect as established entrypoints. Keep example explanations beside runnable source.
DEC-003 (LAYOUT-003): retain duplicate-audit pilot capsules/packets/reviews: TRIAGE.md and the pilot report use these as retained evidence. Retain local reasoning folders required by AGENTS and runtime projection/dependency caches needed by tooling. Remove only Python bytecode in project-owned source/test/example folders. Preserve all preexisting dirty and untracked files.
DEC-004 (LAYOUT-004): document-only link, content and baseline checks suffice; no new behavior tests or Lean compilation, catalog rebuild, skill baseline update or dependency downloads. No policy/skill text changes.
