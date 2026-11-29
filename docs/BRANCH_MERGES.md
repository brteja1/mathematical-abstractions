# Reviewing a branch merge

1. Run `python3 scripts/merge_preview.py TARGET INCOMING > preview.json` before
   merging, including fast-forwards. Supply local refs or fetched fork refs.
   The report identifies the unique merge base and both tips. It reads committed
   records, ignoring generated prose and record placement. Missing refs, unrelated
   histories and ambiguous merge bases require resolving the baseline first.
   Pull requests also publish this report as the **catalog-merge-preview** artifact.
2. Read the counts, divergent records, deletions, changed contexts and candidate
   pairs. For each added or changed concept or claim, search both revisions by
   meaning, signatures, governing laws and synonyms using the catalog CLI in
   separate worktrees. Candidates use names and token overlap in definitions,
   interfaces and bases. Rewording, dual presentations and changed quantifiers
   need mathematical review even with an empty queue. Inspect reverse references
   before deleting or remapping IDs. Review Git changes to Lean, schema, provenance
   baselines and other non-record inputs separately, including Lean-only changes.
3. Record a row per substantive decision in the merge task index with both IDs,
   disposition, canonical ID, assumptions, evidence and unresolved obligations.
   Use the following rules for the mathematical decision.

   | Decision | Evidence to review |
   |---|---|
   | Equivalent presentations | Map carriers, equality, operations, definedness and bases. For arbitrary models, prove both translations preserve structure and round-trip up to the stated equivalence. Keep one stable ID, appropriate synonyms, source locators and the old-to-new ID mapping. |
   | Union of knowledge | For each added theorem check its hypotheses and premises against the common basis. Preserve independent provenance and proofs. A locally assumed result requires justification before export as a derived theorem. |
   | Defined operation | Every old model must admit the expansion, with its original operations preserved and the added operation determined under the chosen equality. |
   | Stronger axiom or changed convention | A checked countermodel can establish strictness. Keep a specialization or explicit variant with its own applicability and basis. |
   | Open | Keep the identities separate pending review. Record missing formalizations or inconclusive proofs. |

4. Use pinned Lean/Mathlib for formalized obligations. Review the expected
   propositions independently, identify the exact source-to-Lean mapping and
   record partial coverage. Recheck transported theorems on arbitrary models.
   A shared Lean type, successful compilation of unrelated witnesses, or failure
   to find a proof cannot decide equivalence. Where Lean covers only part of a
   mapping, document the remaining mathematical argument and reviewer decision.
5. Apply reviewed changes to authoritative records on the integration branch.
   Reconcile typed references, premises, bindings and source metadata. Rebuild
   generated artifacts with `make build`, run `make test` and `make test-rdf`,
   and for affected Lean interfaces or proofs run `make check-lean` and
   `make test-lean`. Review fingerprints before refreshing them. Compare the
   resulting records against the decision rows and account for every incoming
   change. Retain the preview, decision rows and check results together.

The PR preview is informational. A successful run means the snapshots could be
compared. The merge reviewer owns the semantic decision and evidence.

[Compiled Lean example](../examples/branch-merge/MergeExample.lean)
demonstrates three decisions on one carrier. An idempotent function fixes every
point in its image, and conversely. Naming its fixed-point predicate has a
unique interpretation. Requiring every input to be fixed excludes a Boolean
model. The example can be replayed from `lean/` with
`lake env lean ../examples/branch-merge/MergeExample.lean`.
