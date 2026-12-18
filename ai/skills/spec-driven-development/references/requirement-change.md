# Check revised requirements before implementation

Whenever the user revises a requirement, run this check before changing the affected behavior. Scale the check to the change. A standalone assessment uses an impact record and the existing traceability, with a lifecycle ledger only when the task already calls for one. A wording-only revision still gets an impact review that explains why obligations and evidence are unaffected.

1. Preserve the previous and proposed requirement text and revisions. Record stable clause IDs, changes to assumptions, required inputs, allowed outcomes and explicit withdrawals. Follow reverse dependencies to affected guarantees, components, tests, proofs and reviews. Expand the review when traceability is incomplete. Use [verification maintenance](verification-maintenance.md) to track evidence impact and [specification consistency](../../sdd-validate-spec/SKILL.md) for catalog retrieval, mapping, satisfiability, input coverage and nonvacuity.
2. Check each revision against its own assumptions and required scenarios. Identify inconsistent premises and scenarios that became impossible before interpreting universal checks. Check retained guarantees independently of any assertion that already requires the guarantee. Compare the same proposition over compatible carriers and observations. If a guarantee was redefined or the domain changed, state what changed and compare the shared domain where meaningful. Check newly admitted inputs and withdrawn coverage separately.
3. For a retained guarantee `G`, check whether the relevant assumptions and behavior model `C` admit a violation by asking if `C ∧ ¬G` is satisfiable. Do this for both revisions, using comparable bounds and semantics. Replay a satisfying witness against the clause mapping and record its input, state or trace. An unsatisfiable violation query supports the guarantee within the justified model and scope after the relevant scenarios pass nonvacuity checks. For a newly found violation, check whether its behavior was previously excluded and which changed assumptions or clauses explain that difference. If the old revision or a comparable result is missing, mark the comparison unresolved and still check the proposed revision.
4. Report the affected guarantee IDs, before and after outcomes, changed assumptions or clauses, and supporting witnesses or scope to the user before implementing affected behavior. Distinguish guarantees that still hold, newly fail, now hold, fail in both, are expressly withdrawn or replaced, and remain inconclusive. Flag weakened coverage and distinguish a conflict in the revised requirements from a retained guarantee that the proposed model violates. Surface material findings as soon as established. For a demonstrated conflict, apply the [specification consistency opt-in](../../sdd-validate-spec/SKILL.md#deliver-evidence-and-preserve-scope) before exploring concessions. Resolve any blocking decision with the user before implementing affected behavior. Continue independent work and rerun the checks for the resulting contract.

## Choose and run a checker

Use a direct derivation or complete enumeration when the model is small enough to review. For Boolean constraints, exact linear arithmetic, fixed-width arithmetic and other supported SMT theories, consider [Z3](https://microsoft.github.io/z3guide/docs/logic/basiccommands/) or [cvc5](https://cvc5.github.io/docs/). Use [formal model checking](../../formal-model-checking/SKILL.md) for transition and temporal properties, including TLC for suitable finite TLA+ models. Use Lean when a checked derivation is needed and the proof obligations fit the supported environment. See the [consistency backend guide](../../sdd-validate-spec/references/checking-and-reporting.md) for scope and evidence limits. Choose a backend with appropriate semantics, installed version and license for the target. Match integer, real and bit-vector behavior, and state any timing abstractions, unrolling, fairness, quantifier restrictions or omitted dynamics.

With SMT, keep a replayable input such as SMT-LIB and run the installed backend, for example `z3 -smt2 change-check.smt2`. Check the background and required scenarios first, then check each guarantee violation. Use fresh solver contexts or `push`/`pop` to isolate old and new premises and each query. Preserve the mapping from named assertions to stable clause IDs. After `sat`, request and replay the model. After `unsat`, request a core if helpful and if enabled, and recheck it with the fixed background. A core can identify a sufficient conflicting set. Minimality requires separate checks. Record `unknown`, timeouts, unavailable tools and unsupported encodings as inconclusive. See [Programming Z3](https://z3prover.github.io/papers/programmingz3) for incremental checks, models and cores.

Retain the old and new inputs or hashes, clause and catalog mappings, tool version, command, options, scope, results and replay evidence. Keep unsupported obligations visible and attach the findings to the existing impact record or ledger. Use the evidence type and trust limits of the actual check when reviewing admission.

## Specification-first gate

This order is mandatory for every changed requirement, including wording-only changes.
Before editing project files, read the specification and inspect the existing worktree.
Keep unrelated edits as the starting state. Do not reset them.
Declare all authoritative specification files. Do not label design notes or code as specifications.
Use the catalog's current `scripts/sdd_store.py` against the target project:

```sh
python3 <catalog>/scripts/sdd_store.py --project <target> requirement-gate begin --id CHANGE-001 --spec sdd-docs/requirements/task.md
```

Update only the declared specification files. Keep old revisions and clause IDs in the specification.
Record the user's change, retained requirements, assumptions, and unresolved decisions there.
Do not update plans, task indexes, memory notes, tests, generated files, or other documents yet.
Gate metadata is the only earlier bookkeeping exception.
Then run:

```sh
python3 <catalog>/scripts/sdd_store.py --project <target> requirement-gate spec-ready --id CHANGE-001
```

This checkpoint rejects changes outside the specification, including added or deleted files.
It compares the starting files, so unrelated edits already present do not fail the checkpoint.
A failed checkpoint blocks continuation. Report premature edits. Do not reset the snapshot to hide them.
The gate requires Git. It includes tracked files, unignored untracked files, and all SDD documents.
Ignored files outside SDD and external inputs require explicit review and remain a coverage limit.

After this checkpoint, write consistency evidence through sdd-validate-spec.
Check the complete revised requirements, retained clauses, assumptions, required inputs, and nonvacuity.
Resolve conflicts and blocking ambiguities before design or implementation.
Use the comparison procedure above for affected guarantees. Preserve its findings and trust limits.
Create a JSON receipt with these fields:

```json
{
  "result": "consistent",
  "scope": "complete-revised-set",
  "specHashes": {"sdd-docs/requirements/task.md": "SHA256_OF_CURRENT_SPEC"},
  "method": "Actual method and justified scope",
  "evidence": ["sdd-docs/formal-reasoning/task/consistency.md"],
  "blockingGaps": []
}
```

The hashes must cover every declared specification file.
Record actual checks and their limits. A receipt is not a consistency proof.
An inconclusive or bounded result cannot support an unqualified whole-set result.
Then run:

```sh
python3 <catalog>/scripts/sdd_store.py --project <target> requirement-gate validate --id CHANGE-001 --receipt sdd-docs/changes/consistency.json
python3 <catalog>/scripts/sdd_store.py --project <target> requirement-gate check --id CHANGE-001
```

Only a successful check permits dependent document, design, and code edits.
Carry the gate ID, specifications, hashes, evidence, and gaps across handoffs.
Run check before dependent edits, after resume, and before delivery.
Any further requirement revision requires a new gate and renewed whole-set consistency validation.
Do not overwrite old gate files or rewrite old evidence.

The commands enforce checkpoints. They cannot intercept arbitrary editor writes or infer undeclared human intent.
Changes restored between checkpoints are not detected. Receipts require honest semantic review.
No host write hook is installed. Persistent skill instructions require use of the gate.
