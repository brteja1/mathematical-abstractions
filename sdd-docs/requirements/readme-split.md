# Modular repository documentation

RD-0. Preserve current workflow requirements, source authority, evidence limits,
acknowledgments and component entrypoints. No catalog, runtime, skill policy or
build/dependency behavior changes. Keep pre-existing ONTFS edits separate.
RD-1. Replace the 252-line root README with an approximately 80–100-line entry
page: purpose, quick start, three query commands, main limitations and guide map.
RD-2. Move skill selection/usage into ai/README.md (test design last); record/storage
and maintenance into docs/CATALOG_MAINTENANCE.md; atlas/offline/Pages into visualization/README.md.
RD-3. Reuse INSTALL.md and existing docs/AGENT_WORKFLOWS.md, lean/README.md,
sdd-docs/README.md and docs/README.md for detailed setup, retrieval, proof and
project-store material. Prefer links to established detailed guides over duplication.
RD-4. Preserve local links after relocation and review old README fragment references.
Keep generated concept JSON and outputs unchanged. Do not add a README to concepts/: the loader interprets all its Markdown as records.
RD-5. Retain before/after content mapping, checks and unresolved limitations in local
task evidence. Documentation reorganization does not establish mathematical truth.

Source: user-approved plan, 2026-12-20. No prior behavioral guarantee withdrawn.
Required readers: first-time user, catalog maintainer, AI-skill user, viewer maintainer.
All must reach the detailed guide from the root README. External unknown inbound
bookmarks cannot be enumerated; preserve useful root section anchors where practical.

Revision 2: RD-2 guide location corrected after loader inspection. Revision 1
proposed concepts/README.md; its no-runtime-change requirement is retained.
