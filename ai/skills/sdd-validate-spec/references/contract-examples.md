# Derive examples from the contract

Before inspecting implementation for a selected behavioral obligation, derive
representative allowed outcomes and plausible wrong outcomes from the normative
contract. Record clause IDs, inputs, assumptions, observations, and the condition
that admits or rejects each outcome in the task reasoning artifacts. Scale the
cases to the task and reuse suitable existing contract cases.

Use the complete allowed outcome set when the contract is nondeterministic;
do not invent a unique answer. If a plausible wrong outcome cannot be rejected,
record the missing guarantee or ambiguity for specification review. A failed
proof alone does not demonstrate that a specification is weak.

If implementation was already read, disclose that fact and do not claim the
examples were derived independently of it. Preserve earlier records. For an
obligation without behavioral outcomes, explain why examples do not apply.

For example, a contract that requires returning an input list in sorted order
while preserving its elements admits `[1, 2]` for input `[2, 1]`. It rejects
`[1, 1]` because element preservation fails, even though the output is sorted.
The rejection must follow the contract, not the implementation's current output.

Keep documentary expectations distinct from executed assertions and compiled
proofs. Cases do not establish universal conformance. This procedure requires
no fixed case count, new backend, mutation campaign or external reviewer.

## Challenge the specification

For selected behavioral guarantees, try a plausible incorrect outcome or a small
incorrect implementation against the contract. Record the clauses, input,
assumptions, observations, trial and result. Scale the effort to the task; reuse
suitable rejected outcomes above. This checks specification strength, while a
mutation of production code checks a different obligation.

If the trial satisfies the contract but violates intended behavior, identify the
missing guarantee or ambiguity. Unstated intent is not a normative requirement.
Keep trial variants in task evidence; do not edit them into the authoritative
specification. Any proposed repair follows the requirement-change workflow.
A failed proof, timeout or incomplete check is inconclusive, not evidence that
the trial satisfies the contract. Label documentary reasoning, bounded checks
and universal proofs separately, and retain inputs and outputs used by results.

For example, a sorting contract that requires only sorted output admits an
implementation that always returns an empty list. For input `[2, 1]`, the output
`[]` is sorted but loses both elements. If element preservation is intended,
report it as missing. A contract that also requires preserving the input elements
rejects this trial. These are documentary arguments, not executed proof results.
No full mutation campaign, fixed case count or new backend is required.
