# Abstract interpretation

Use abstract states and inductive invariants to check safety. Select the language,
domain, analyzer, and proof backend from the target contract. The LLM can propose
invariants and transfers. A proposal is not verification evidence.

## Establish the semantics

Use sdd-design to complete the [analysis contract](../assets/analysis-contract.md).
Record the source revision, language edition, runtime, semantics sources, concrete
states, admitted inputs, transitions, faults, and safety predicates. Check that
admitted inputs exist and include the required input domain. Include numeric,
memory, call, exception, and concurrency behavior when used. Record exclusions.
Do not remove required source behavior to fit the analyzer.

Query `AbstractInterpretation` operations through the catalog CLI. Query the
selected domain separately. `IntervalDomain` uses exact integers; it does not
supply overflow or rounding semantics. Retrieve claims and premises only when
required. Follow the parent skill's gap and acquisition rules for missing support.

State the abstract carrier, order direction, concretization, bottom, top, and
join. Separate semantic bottom from uninitialized solver state. Map source
constructs to concrete and abstract transitions. Keep domain soundness, analyzer
implementation, and source correspondence as separate obligations.

## Check the invariant

Give these obligations stable IDs for a forward analysis:

1. Initial coverage: `Init ⊆ γ(Inv(entry))`.
2. Transfer soundness: `post_edge(γ(a)) ⊆ γ(F♯_edge(a))` for each modeled edge.
3. Edge closure: `F♯_edge(Inv(src)) ⊑ Inv(dst)`.
4. Safety: every node invariant excludes each specified fault at that node.
5. Source correspondence: the model covers every required source behavior.

Record why abstract inclusion implies concrete inclusion. Model faults and
terminal states explicitly. The successful assertion edge alone does not prove
assertion safety. Use the [backend evidence interface](abstract-interpretation-backends.md).
Check certificates independently of solver convergence. Record shared solver and
checker code as a trust dependency. Tests of transfers remain bounded evidence.

An iteration limit is inconclusive. Monotonicity does not imply finite convergence.
If widening is used, check its soundness and the final invariant. An inductive
overapproximation can suffice; do not require a least fixed point without need.
Safety does not establish termination, fairness, or required outputs.

## Classify and hand off

Use `safe` for the checked model only with applicable evidence for all required
safety obligations. State trusted software and compiled proof dependencies.
Extend the result to source code only with source correspondence. Use
`concrete-defect` for an admitted input and a replayed failing source trace.
A model trace alone is a model defect until replay or correspondence.
Use `possible-defect` for an abstract fault without a concrete witness.
Use `inconclusive` for limits, timeouts, or unresolved obligations. Use
`unsupported` for semantics outside the backend profile. Neither is a pass.

Send replayable failures and expected observations to sdd-test. Send mappings
and trust dependencies to sdd-review. Use sdd-maintain to track source, semantics,
domain, transfers, certificates, checkers, expected proof statements, dependency,
and configuration fingerprints. Write the stage outcome and database record.

Use the [evaluation protocol](abstract-interpretation-evaluation.md) before
claiming improved LLM results. The [integer pilot](../../../../examples/abstract-interpretation/README.md)
is one backend example. Its JSON syntax and Python/Lean tools are not general
skill requirements. Read its usage only when that profile fits the target.
