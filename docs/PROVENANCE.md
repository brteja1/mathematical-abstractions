# Catalog sources and provenance

The repository retains bibliographic Source records and attribution metadata in
its authoritative graph. Source records are shared in `data/shared.json`; each
concept, operation, axiom, law/property and theorem should link its own sources
in its marked Markdown JSON record. A concept's bibliography alone does not
establish attribution for its individual claims or operations.

## Retrieve source details later

Queries read the current authoritative records offline with Python's standard
library. They return complete cited Source records (title, URL, local path or
bibliographic citation, and recorded consultation date and role), together with
the citing record's locator, source note and attribution kind.

```sh
# Concept attribution, including exact locators and notes
python3 scripts/catalog.py sources Group

# Also list each operation, axiom, law and theorem's attribution separately
python3 scripts/catalog.py sources Group --members --limit 20

# Any individual claim/operation: use its exact stable ID
python3 scripts/catalog.py sources urn:csabs:axiom/Monoid-associative

# Include the explicitly recorded derivation premises' attribution
python3 scripts/catalog.py sources Group --members --premises --limit 20

# Audit all information records; narrow to one type if desired
python3 scripts/catalog.py provenance --missing --limit 20
python3 scripts/catalog.py provenance --missing --type Operation --limit 20

# Find all records referencing a Source ID returned by a source query
python3 scripts/catalog.py source-usage SOURCE_ID --limit 20
```

For IDs, use `catalog.py get Group --view full` or existing bounded agent queries.
Concept names and synonyms are accepted; other records require exact stable IDs.
Every listing has `total`, `offset`, `limit`, `truncated` and `nextOffset`. Repeat
the same query with `--offset NEXT_OFFSET` until `nextOffset` is null. Bounds:
offset >= 0, limit 1..1000. No record's citation text is shortened. Pagination
limits returned records, not internal graph loading. Large bibliographies can
still make a single record large.

`sources` separates `sources` (direct mathematical citations),
`formulationSources` (local formal-model attribution), `conceptReferences`
(contextual owner/applicability references) and `premises` (explicit dependsOn
IDs). Neither owner references, specialization nor local Lean sources repair a
missing direct citation. `--premises` follows only explicit dependsOn links;
it does not invent or inherit mathematical support. Reverse lookup labels
`source` and `formulationSource` edges separately.

The provenance audit covers Concept, Operation, Axiom, Law and Theorem records.
Properties use the existing axiom/law/theorem types. `citationStatus` means:

- `missing`: no direct source is recorded.
- `incomplete`: sources exist but links or required attribution/source metadata
  are missing or invalid.
- `recorded`: the checked metadata is present; this does **not** certify that the
  source entails the statement, the URL still works or the text is archived.

`missingFields` identifies repairs. `--missing` includes both missing and
incomplete entries. Summary `counts` and `byType` describe all entries in the
selected type before the missing filter; `total` counts the selected listing.
Historical gaps remain queryable, including `provenanceStatus` where recorded.
The audit is stricter about metadata completeness than legacy validation
exemptions; it does not redefine those exemptions or modify any records.

## Maintain attribution

Consult the actual reference before adding information. Record direct `source`
links, `sourceLocator`, `sourceNote`, and `provenanceKind` (`direct`, `adapted`, or
`derived`) on the information record, including operations. Explain conventions,
specialization and adaptations in the note. Derived claims retain explicit
`dependsOn` links and their derivation. Add Source records with a real title,
URL/path/citation, actual `accessedOn` date, and `sourceRole`. Preserve source
identity and prior citations when updating records. Correct historical gaps only
after consulting evidence, without expanding the frozen provenance baseline.

The existing validator enforces direct provenance for new concepts, axioms,
laws and theorems. Operation gaps are exposed by this audit; operation citation
completeness is currently a maintenance requirement rather than an enforced
validator rule. Run the audit when adding or updating operations.

After graph changes, run `make -s build`, then `make -s test test-rdf`, plus
affected Lean/AI checks required by AGENTS.md. Checks establish structure and
metadata integrity, not mathematical entailment. Existing uncited information
needs source-by-source review; query support does not complete that backfill.

Stored references do not automatically archive the full text of external works.
For legally retained local source material, use a durable repository-relative
`path` and keep edition/version information in the source citation. Do not
replace a consulted reference with an unverified nearby citation.
