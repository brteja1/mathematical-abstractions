# SDD project records

This folder stores workflow outcomes and the project database.
Read [the store contract](../ai/skills/spec-driven-development/references/project-store.md) before updates.
Use `python3 scripts/sdd_store.py status` to check declared inputs.
Use `python3 scripts/sdd_store.py query ID` to read a record and its dependents.

The migration task uses ID `SDD-MIGRATION`.
Read requirements, architecture, plans, implementation, tests, verification, reviews, and changes for its stage outcomes.
Read `formal-reasoning/sdd-migration/README.md` for local check logs and detailed evidence.
The formal reasoning folder retains local historical artifacts and remains ignored by Git.
The project database and stage documents are normal project files.

Skill users must declare requirement changes.
A fingerprint match does not establish unchanged intent or semantic correctness.
