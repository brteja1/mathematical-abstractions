# Consistency of repository skills

## Contract-derived examples review (2026-12-20)

Same-agent review covers the new shared reference and both entrypoint routes.
Review baseline now reads the contract before code. Prior exposure is disclosed.
Nondeterministic outcomes and missing guarantees remain explicit. Cases retain
their actual evidence kind; acquisition, consent, admission and handoffs remain.
Three reviewed source hashes were updated; finite policy formulas are unchanged
because they do not encode this ordering. No efficacy claim is made.

## Generated check evidence review (2026-12-20)

Same-agent review covers the shared verification maintenance rule and the
sdd-verify link. Generated inputs and transformed outputs needed by a result
stay in task evidence with their command and result links. Missing and
reconstructed artifacts remain explicit; a later rerun is new evidence.
Existing receipt formats, evidence kinds, admission rules and handoffs remain.
This is a documentary retention rule, not a new hook or semantic proof.
Only the two reviewed skill source hashes are refreshed. The finite policy
formulas are unchanged; no agent efficacy result is claimed.

The 2026-11-21 review covers all 11 repository skill entrypoints, shared catalog/evidence policies and their handoffs. It combines a prose review with executable checks of selected shared decisions. It was performed by the same agent that implemented the lifecycle skills; it is not an independent review or an empirical skill-efficacy evaluation.

Run the dependency-free check and regression suite:

```sh
make check-skills
```

`make test-ai` also runs these checks. The reviewed [contract](../ai/skill-consistency/contract.json) names source clauses, handoff artifacts, source hashes and scenarios. [The checker](../scripts/check_skill_consistency.py) validates the skill inventory/frontmatter, local Markdown file links, clause excerpts and handoff endpoints. It rejects changed or added normative skill Markdown until the review baseline is deliberately updated. Hashes cover supporting Markdown as a drift boundary; they do not certify every example or sentence as semantically verified. Markdown fragments, external URLs, host registration and executable-tool interfaces are not validated by the link check.

## Consolidated entrypoints

Assurance review is a mode of sdd-review; verification maintenance is a reference workflow of spec-driven-development. Their traceability, independent-review disclosure, impact/invalidation and rerun requirements remain intact. Maintenance-only requests do not authorize a full lifecycle. Evaluation cases 16 and 17 retain their tasks and criteria and now select these host skills; no efficacy runs are claimed. The handoff graph records skill boundaries; maintenance is an internal orchestrator step.

## Findings and repairs

| Finding | Repair and reviewed scope |
| --- | --- |
| Requirements formalization unconditionally delivered a lifecycle ledger, while the orchestrator limits lifecycle machinery to authorized scope. | Standalone requirements retain traceable obligations in their specification; lifecycle work uses the shared ledger. Rules P2/P5 and standalone/lifecycle scenarios cover the selected authorization decisions. |
| Six lifecycle skills grouped retrieval failures with missing mathematics. | Separate tooling/setup blockers from acquisition; fallback remains conditional on the active skill. P1 models retrieval readiness after any permitted fallback. |
| Unsupported external verifier results were automatically labeled bounded/review. | Preserve the actual evidence kind; unsupported results remain blocked from this runner's automated proof admission. P4 checks supported, fresh, unconditional evidence. |
| Discovery could label finite checks simply “satisfied.” | Evidence labels distinguish proofs, finite exhaustive checks, samples, conditional results and unchecked obligations. Comparator comparability is separate from determinism; comparator results need sign reversal, not matching magnitudes. Floating-point aggregation keeps its numeric-semantics caveat. |
| Model-checking guidance promised minimal traces, stuttering cycles and broad small-scope guarantees. | Require backend evidence for minimality, allow nonstuttering cycles, state finite bounds and avoid population guarantees. Removed an unsupported TLC symmetry snippet. No backend execution is asserted by this edit. |
| The ticket-lock Python example claimed deadlock/liveness checks but only checks a bounded safety predicate. | Correct prose, docstring and success output; execute both normal and duplicate-ticket mutation cases in regression tests. This does not execute the TLA+ model. |
| Mapping template requested source hashes without identifying the permitted retrieval path. | Record fingerprints of CLI-returned catalog records; storage browsing remains prohibited. |

The handoff table records compatible artifact transfers: requirements/clauses, catalog-to-API mapping, checked model actions, proof trust boundaries, acquisition verification plus retention choice, evidence impact and review findings. It does not compel every skill to run on every task. Existing sdd-test retrieval tests, assurance-runner tests and evaluation-fixture tests remain responsible for their own executable interfaces.

The requirements handoff now includes gaps exposed by reviewing the draft for observable outcomes, relevant failure behavior and measurable promises. The lifecycle skill also reviews the implementation plan against the contract in both directions, using the existing mapping and project constraints. These reviews use the existing clarification, authorization and evidence policies. The finite check below models those policies and leaves checklist adequacy and plan coverage to review. The additions draw on GitHub Spec Kit's [requirements checklist](https://github.com/github/spec-kit/blob/main/templates/commands/checklist.md), [task template](https://github.com/github/spec-kit/blob/main/templates/tasks-template.md), and [cross-artifact analysis](https://github.com/github/spec-kit/blob/main/templates/commands/analyze.md).

## Catalog lookup logging review (2026-11-27)

All 11 skill entrypoints now require the shared [lookup log](../ai/skills/sdd-test/references/catalog-lookup-log.md) before catalog queries. The catalog-use policy and implementation-map template connect it to existing artifacts. Each handoff carries the same log, domain inventory and unresolved entries; standalone tasks retain a log without requiring a lifecycle ledger. This review was performed by the implementing agent.

The reviewed requirements cover executed commands and their returned stable IDs, candidate/inspected/selected distinctions, concrete target mappings, and unsuccessful queries. Domain coverage follows the actual target semantics, including copied fast-math flags and other propagated attributes; an arithmetic mapping alone does not discharge flag obligations. Misses, incompatible candidates, missing claims/witnesses, incomplete retrieval and tooling failures remain distinct. Existing gap reporting, acquisition/retention choices, progressive retrieval and proof limits still apply.

Contract clause anchors cover the shared logging requirement and its route from every entrypoint; source hashes include the new reference. Handoff metadata includes log transfer. These structural checks do not validate the contents of future task logs or prove that agents identify every semantic domain. The finite policy encoding below is unchanged; it does not model log completeness or semantic coverage. No behavioral skill-efficacy evaluation is claimed.

The logging review also covers an indexed rationale for each substantive decision, consistency argument and test. Stable local IDs, target symbols and evidence links support later queries in both directions; missing, reconstructed and stale rationales remain explicit. The records contain reviewable justifications, not private internal reasoning. Entry-point anchors and handoffs now carry this requirement. The checker verifies these documentary anchors, not the truth or completeness of future rationale records.

## Reasoning deliverables and continued-use review (2026-11-27)

The implementing agent reviewed all eleven entrypoints, the shared log/artifact policy, target-agent persistence rule, mapping template and maintenance handoffs. Each entrypoint requires `sdd-docs/formal-reasoning/` deliverables, project memory and persistent routing. The shared policy defines explicit derivations, consistency arguments, test rationale, runnable evidence and artifact roles. Every later modification selects relevant skills and refreshes affected evidence; this is an instruction requirement, not an installed auto-activation hook. Standalone documentation work does not acquire a lifecycle ledger or unrelated mathematical obligations. Existing gap, provenance, retention-choice and proof-admission constraints remain unchanged.

Reviewed source hashes and exact clause anchors cover these additions; all handoffs preserve the task folder and memory/routing context. The finite Boolean policy below remains unchanged because artifact packaging and future instruction compliance are not modeled by it. Structural checks validate the anchors and declared handoffs, not future invocation or the truth of delivered arguments. The task's actual evidence and documentary argument are indexed in `sdd-docs/formal-reasoning/2026-11-27-catalog-traceability/README.md`.

## Complete-fetch review (2026-11-27)

All eleven entrypoints now require full claim reads, recovery of query and tool-display truncation, and a ban on piping concept/claim fetches through `head`, `tail`, `cut` or equivalent discarding filters. Shared catalog-use/retrieval/log policies require completion receipts, all selected pages and depth-boundary resolution; unresolved reads block reliance. Narrow selection remains allowed, and broad abandoned fetches remain explicitly incomplete. The implementing agent reviewed the affected clauses and all handoffs, which carry these receipts. New exact anchors and selectively refreshed hashes check instruction presence; the finite encoding is unchanged and does not enforce actual agent reading or shell behavior.

## Finite semantic check

Catalog-backed mapping uses `urn:csabs:concept/PropositionalFormula`, `urn:csabs:concept/PropositionalLogic`, and `urn:csabs:theorem/PropositionalLogic-finite-truth-table`. The theorem and its four direct premises (formula induction/substitution, truth semantics and entailment) were retrieved through `scripts/agent_query.py node ID`; they are editorial mathematical records, not claimed compiled witnesses. No new catalog mathematics is needed or added.

Carrier: the declared finite Boolean atom names. Formula equality: syntax-tree equality, distinct from equivalence across all valuations. `not`, `and`, `or`, `implies` and `iff` map to classical truth functions; each scenario fixes all input atoms. `evaluate(expr, valuation)` interprets the finite AST; `check_policy(contract)` enumerates every input/output valuation. There is no use of Python `eval` or a solver timeout. Rule source locators are exact excerpts in the contract.

The encoding checks:

- Joint satisfiability and outcome coverage for **every** assignment of the ten input Booleans, separately from scenario expectations.
- Required scenario conclusions across **all** allowed outcomes; permitted implementation, promotion and proof outcomes must also have witnesses.
- Retrieval readiness and explicit gap resolution/conditional continuation before dependent work; scope authorization before implementation; verified acquisition plus explicit promotion choice before promotion.
- Supported/fresh proof admission without conditional assumptions; lifecycle-ledger requirements scoped to lifecycle work.

`retentionChosen` means the acquisition workflow's explicit retention choice is complete; `promotionAuthorized` means that choice specifically permits promotion. `retrievalReady` means required retrieval succeeded, including any fallback permitted by the active skill. `supportedProof` and `proofFresh` abstract the runner's more detailed validation; this model does not replace it. `continueDependent` means the mathematical prerequisite permits continuation, not that all other task decisions or assurance gates have passed. `conditionalChosen` means relevant assumptions are explicitly conditional; the conservative rule blocks unconditional proof admission in that context. A math gap is reported before this decision point; independent work and the earlier reporting event are outside this synchronous model.

These human-written formulas do not establish complete correspondence with natural-language instructions, arbitrary skill combinations, workflow liveness, mathematical correctness of produced artifacts or future agent compliance. A passing source snapshot plus this encoding supports only the reviewed findings and declared finite decisions.

## Maintaining the review

When a check reports source drift, inspect the changed clauses and affected handoffs. Revise the encoding/scenarios if behavior changed, recheck original scope and evidence distinctions, then deliberately update only the reviewed SHA-256 entries in `sourceHashes`. For new skill Markdown add its reviewed baseline; for a new skill also update the inventory and applicable handoffs. There is no automatic “bless current sources” command. The contract and checker are ordinary version-controlled review artifacts, not tamper-proof attestations.

Regression tests inject contradictory policies, missing permitted outcomes, weakened proof guards, changed sources, missing skills/handoffs and broken links. These demonstrate detection within this encoding; they do not establish real model skill efficacy.

## Requirement change review (2026-11-29)

The lifecycle and maintenance routes both require an early [requirement change check](../ai/skills/spec-driven-development/references/requirement-change.md). The check uses the existing sdd-validate-spec handoff for clause and catalog mappings, feasibility, coverage and nonvacuity, then compares affected guarantees and reports regressions before dependent implementation. Standalone assessments retain an impact record. The implementing agent reviewed the affected handoff and source anchors. The finite policy encoding continues to cover its declared authorization and admission decisions. The early reporting step is an instruction.

## Conflict tradeoff review (2026-11-29)

The [specification consistency skill](../ai/skills/sdd-validate-spec/SKILL.md#deliver-evidence-and-preserve-scope) now reports a demonstrated conflict and offers tradeoff analysis. That analysis requires explicit opt-in. The revised requirement route uses the same gate. The reviewed handoff carries the user's decision when known. The source anchor protects the instruction against unreviewed drift. The finite policy encoding does not model this conversation sequence.

## Abstraction review

The [abstraction review procedure](../ai/skills/sdd-design/references/abstraction-review.md) is shared by mapping, model checking, conformance and lifecycle maintenance. Review the routing and handoffs when the mapping inventory, preservation evidence or review status changes. The shared procedure owns the invitation and reuses its recorded status across handoffs for the same mapping version. Human participation requires explicit acceptance. A decline routes to autonomous review. The source anchor and handoff checks cover the declared policy. They do not validate a downstream abstraction or record a human decision.

## Acquisition obligation preservation review (2026-12-02)

All ten consuming entrypoints now explicitly invoke acquisition after reporting a required catalog gap and preserve pending obligations through the handoff. Acquisition returns a resolution or exact blocker for each obligation. Mathematical-tests distinguishes an inapplicable premise from absent catalog support; only the former justifies rejecting that law. Unresolved required obligations mean partial or blocked delivery, never completion through omission. Verification, explicit retention choices, conditional-continuation authorization and tooling-failure distinctions are unchanged.

The implementing agent reviewed these clauses and handoffs; this is not independent review. The contract anchors obligation preservation and acquisition invocation, with source hashes for the reviewed edits. The existing finite encoding still checks continuation and admission decisions; it does not model the temporal invocation sequence, obligation coverage, or actual agent compliance. The worked missing-composition-test scenario is documentary guidance, not a measured skill-efficacy result.

## Observability consent review (2026-12-06)

The orchestrator asks once whether optional observability is wanted, unless an explicit task request already supplies consent. Pending/declined keeps it off; consent is scoped to selected outputs, carried across handoffs and can be withdrawn. No backfill or inference from silence/existing files is permitted. Required lookup logs, specifications and verification evidence remain required. Reviewed orchestrator handoffs now carry choice/scope; optional telemetry creates no new required lifecycle artifact. The OBSERVABILITY-CONSENT anchor and selectively refreshed orchestrator hash cover documentary drift. The finite Boolean encoding is unchanged and does not model this conversation sequence or enforce real agent consent. Same-agent review; no behavioral efficacy evaluation claimed.

## Make execution policy review (2026-12-06)

The implementing agent reviewed the new AGENTS-wide execution rule and
[Make workflow](MAKE_WORKFLOW.md) against the existing maintenance and skill
handoffs. Quiet execution and compact summaries retain full required evidence,
exit failures, complete catalog fetches and freshness/admission checks. Target
selection preserves mandatory validation; optional observability remains opt-in.
No skill handoff, finite policy formula or proof-admission rule changes. Only
the reviewed AGENTS source hash is refreshed. This is documentary same-agent
review, not independent review or measured whole-agent token efficacy.

## Invocation guidance review (2026-12-17)

The orchestrator links a reusable prompt, scenario inputs and an impact/run/check
loop checked against its current scope and the shared ledger guide. Existing
authorization, acquisition, consent and admission clauses and handoffs remain
unchanged. Same-agent documentary review supports the entrypoint and new reference
hashes only; finite policy formulas are unchanged. No behavioral efficacy result
is claimed.

## LHL backend guidance review (2026-12-18)

Same-agent review covers the optional orchestrator route and shared LHL guide.
The existing handoffs, finite policy rules, acquisition and admission guards
remain unchanged. External compilation remains external evidence: no new
runner proof profile, catalog witness or dependency pin is introduced.
Reviewed hashes cover only the changed entrypoint and new reference.
The array-fill pilot reuses an upstream proof and explicitly exposes its
semantic consequence; this is not a skill-efficacy evaluation.

## LHL opt-in and packaging review (2026-12-18)

Same-agent review: all eleven skill entrypoints route LHL candidates through
explicit task-scoped consent, defaulting to no LHL while pending/declined.
Consent travels across handoffs; acquisition and required evidence gates remain.
The shared guide distinguishes packaging preference from future-task consent.
The standalone pilot uses a commit-pinned Lake Git dependency and preserves
external-proof/admission, partial-correctness and source-correspondence limits.
Only affected source hashes are refreshed; unrelated AGENTS baseline drift is
not approved. These prose handoffs are reviewed here, not newly encoded as a
complete consent state machine in the finite Boolean contract.

## AGENTS source review repair (2026-12-18)

Same-agent review of the current AGENTS instructions, including the added
synonym rule: discovery labels remain scoped to the existing definition;
ambiguous names require candidate review and stable-ID disambiguation.
Synonyms confer no axioms or proof evidence. Existing mandatory retrieval,
provenance, acquisition, consent and evidence handoffs remain compatible.
Refresh only the AGENTS source fingerprint after this review; no finite
policy formulas or handoff endpoints change. This is documentary review,
not an empirical efficacy result or a mathematical completeness claim.

## SDD stage and project store review (2026-12-18)

The implementing agent reviewed the stage routes for new development, repair, and changed requirements. This is a same-agent review. Old entrypoints route to their successors. Verification methods remain callable through sdd-verify. Existing acquisition, full-fetch, source provenance, abstraction review, LHL consent, observability consent, and proof-admission limits remain in effect.

Each stage emits an outcome in sdd-docs and records its dependencies. Skill users declare requirement changes. The database checks declared fingerprints and reverse dependencies. A new baseline does not refresh stale evidence. Historical evidence moved without content changes; the old local path remains available. New documents use the ASD-STE100 writing guide. The source hashes cover these reviewed source changes, including the preserved retrieval synonym guidance. The finite Boolean rules retain their original scope. They do not prove stage completeness, language compliance, agent efficacy, or database dependency completeness.

## Abstract interpretation pilot review (2026-12-18)

Same-agent review covers the optional sdd-verify method and reference. Initial coverage, transition closure, and assertion checks remain separate. Bounded tests do not establish universal soundness. A limit is inconclusive; safety does not establish termination or host-source correspondence. Existing acquisition, consent, provenance, and proof-admission rules remain in effect. No finite policy formula or handoff changes. Only the two reviewed method source hashes are updated. The functional cases do not measure agent efficacy.

## Language-neutral analysis review (2026-12-18)

The implementing agent reviewed the abstract interpretation method, backend
evidence interface, contract template and evaluation protocol. Design supplies
semantics; verification checks model obligations; testing replays source defects;
review checks correspondence; discovery can select control-flow analysis without
a binary-operation gate. The integer pilot remains optional. Existing catalog
retrieval, acquisition, consent and proof-admission policies remain applicable.
The finite policy model is unchanged. Source hashes cover the reviewed routes,
not future adapter soundness or LLM efficacy. This is a same-agent review.

## Specification-first review (2026-12-18)

Same-agent review covers every skill entrypoint and the shared project-store and requirement-change routes.
The order is specification update, whole-set consistency, then dependent design and implementation.
Gate metadata is the sole earlier write exception. Handoffs carry gate identity and input hashes.
The executable checkpoints reject premature edits and stale specification or evidence inputs.
Existing provenance, consent, acquisition, and proof admission rules remain applicable.
The finite Boolean policy model is unchanged. This is not an agent efficacy result or an editor write hook.

## Ontology discovery guide review (2026-12-18)

Same-agent review covers the shared retrieval guide. The field list describes
current defaults; ontology subproperty declarations select searchable literals
on concepts and explicitly linked operations. Candidate review, bounded retrieval
and explicit claim selection remain required. No handoff or finite policy rule
changes. Refresh only the reviewed retrieval guide hash. This review does not
measure agent efficacy.

## Task browser document snapshot guidance review (2026-12-19)

The SDD orchestrator and relevant specification, design, plan, implementation,
test, verification, review and maintenance handoffs link to one focused guide.
When this optional browser is used, it attaches requirements at specification,
then design and abstraction mapping as available, and refreshes changed snapshots
with a complete revision. Missing artifacts remain unavailable; no inference,
automatic capture, approval or freshness claim is added. Scope, existing optional
observability consent and required SDD evidence remain unchanged. The three
snapshots are bounded UTF-8 text and display inertly with path, hash and revision.
Reviewed source hashes cover the added guide and edited entrypoints. The finite
Boolean contract and handoff graph do not change; this documentary review does
not enforce future agent compliance or establish snapshot freshness. The focused
`make -s check-skills` suite passed 10 tests.

SPEC-STRENGTH-001: same-agent review extends contract examples with targeted
incorrect-outcome/implementation trials. Existing routes, normative authority,
evidence kinds and admission rules remain. No encoded handoff or formula change;
two reviewed source hashes refreshed. No independent review is claimed.

TRUSTED-CALLS-001: same-agent review of design/refinement shared call-contract
routing. Preconditions, errors/effects, trust reasons and dependent guarantees
reuse mappings. Existing admission, acquisition and evidence kinds remain.
No encoded handoff/formula changed; three reviewed source hashes refreshed.
No independent review is claimed.

TRACE-REPLAY-001: same-agent review adds finite implementation-trace guidance.
Explicit observation/internal-step mapping preserves LTS semantics, counterexample
handling and evidence/admission limits. No encoded handoff/formula change; two
reviewed source hashes refreshed. No independent review is claimed.

## Proof diagnosis review — 2026-12-20

Same-agent review of SPEC proof-failure guidance (PROOF-DIAGNOSIS-001): acquisition
and verification route to one shared reference. Original obligations, catalog gap
handling, source provenance, retention choice and compiler/axiom-audit gates remain.
No schema, handoff, proof admission or retry rule changes. Three reviewed source
hashes (two entrypoints and new reference) refreshed; finite encoding unchanged.
