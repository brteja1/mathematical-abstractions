# Optional LHL verification backend

## Explicit opt-in before use

When LHL could help with the current task, ask: “Would you like an LHL-based
approach for this task, or should I continue with the existing non-LHL tools?”
Briefly explain the proposed scope and benefit. Do not ask if an existing explicit
user instruction already opts into that scope. A preference for pinned Git
packaging, an installed dependency, or general verification authorization alone
does not authorize LHL use on future tasks.

Record the choice as pending, accepted or declined, with its task scope and the
user instruction supporting acceptance. While pending or declined, do not fetch,
install, model, execute or prove with LHL. Continue independent non-LHL work;
report any required evidence that cannot be obtained by the selected approach.
Do not silently lower required evidence. Carry consent through skill handoffs;
ask again only when the proposed LHL scope extends beyond that consent. An LHL
failure does not authorize changing backend scope or weakening the contract.

After opt-in, keep the parent skill's catalog retrieval, acquisition, review and
evidence policies. LHL is an optional external proof backend. See the runnable
[array-fill pilot](../../../../examples/lhl/README.md).

## Freeze the interpretation

Record LHL revision, dirty-source fingerprints if permitted by the task,
Lean toolchain, imported modules and exact expected theorem. Consult that
revision's `docs/LANGUAGE.md` and selected semantic/proof modules. The pilot
uses a Lake Git dependency at `1cd8c69c00f9295cbe2bd82861cafbd2684ea480`
and Lean 4.35.0. Pin the Git commit in `lakefile.toml`, retain the generated
`lake-manifest.json`, and verify the resolved revision; no separate sibling
checkout is needed. Package sources and their license stay in Lake’s managed
checkout. Fetch only after opt-in.
Do not update this repository's Lean/Mathlib pins incidentally.

Map normative clause IDs and retrieved catalog IDs to LHL state, predicates,
commands, outcomes and errors. Record carriers, equality, aliasing and variable
scope. LHL distinguishes local scalars, global scalars and global arrays;
arrays use lists of mathematical integers. Procedure calls use fresh locals
and shared globals. Mathematical integers and explicit width operations do
not silently implement a host language's overflow/division rules.

`Spec` relates initial states to exits; `Contract` handles per-call initial
globals/arguments and exits. State precisely what entry states are admitted,
including array allocation and empty cases. `Holds` rules out faults and
constrains terminating exits; termination is a separate obligation. Check
precondition feasibility and required input coverage. An inconsistent
precondition or path-discarding `assume` can make a claim vacuous.

## Select evidence and handoffs

| Existing workflow | LHL-specific work |
| --- | --- |
| Requirements formalization | Map clauses to `Spec`/`Contract`, with errors and required inputs. |
| Implementation mapping/refinement | Give a source-to-LHL state and execution correspondence; a transcription proof alone does not prove host source. |
| Composition | Discharge every relied-on procedure contract and frame/shared-state assumption; avoid circular assumed contracts. |
| Proof | Choose operational semantics, Hoare, WP or VC generation; compile the exact proposition and inspect transitive axioms. |
| Tests | Interpreter outcomes are execution evidence with explicit fuel/oracle, separate from universal proofs. |
| Consistency | Check inhabited inputs and feasible behavior separately from a partial-correctness proof. |
| Concurrency | Consult the separate `LHLConc` semantics and rely-guarantee contracts; record interleaving, atomicity and interference assumptions. Safety does not establish fairness or liveness. |

For loops, name initialization, preservation, exit and fault obligations;
write invariants against the selected state mapping. For VC generation,
annotations and generated obligations are proof inputs, not evidence merely
because generation succeeds. Hygiene checks such as `WfProgram` are not a
safety proof. Retain compiler logs, theorem types, axiom output and all source
and toolchain fingerprints. Report unchecked source correspondence and
termination explicitly when they are required.

## Admission boundary

The current assurance runner's `lean-source-v1` profile compiles inside the
catalog Lake project and audits catalog witnesses. It does not automatically
support an external LHL import. Preserve compiled external evidence as that
actual evidence kind, with its inputs and limits; do not relabel it as a
runner-admitted proof or substitute an arbitrary zero-exit command. Automated
admission requires a separately reviewed profile/dependency integration with
expected-type and axiom checks and freshness coverage. No such integration
is supplied by this guide or pilot.

Consulted local sources: LHL `README.md`, `docs/LANGUAGE.md`,
`LHL/WP/Example.lean`, `LHL/WP/WPSoundAndComplete.lean`, and
`concurrency/README.md`; semantics assessment refreshed against the pinned
checkout on 2026-12-18. This is documentary guidance, not catalog provenance
or measured skill-efficacy evidence.
