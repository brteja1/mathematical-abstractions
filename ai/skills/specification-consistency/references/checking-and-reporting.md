# Checking methods and evidence

Use only the portions relevant to the chosen model. These are workflow instructions, not new catalog claims or proof witnesses.

## Backend selection

| Method | Evidence it can provide | Limits to report |
| --- | --- | --- |
| Exhaustive finite enumeration | A satisfying valuation, or exhaustion of the entire declared finite model space | Exponential growth; artificial finite restrictions may exclude valid models of the original specification |
| SAT/SMT | SAT model or UNSAT result for a supported encoding; a tracked core when available | Match mathematical versus machine arithmetic, quantifiers and solver theories; record `unknown`/timeout and unsupported constructs |
| Bounded model checking | Concrete trace or absence of a violation within stated bounds | A trace-length bound alone does not establish unbounded safety, liveness, realizability or inconsistency |
| Complete finite-state checking | Reachable states, bad traces/deadlocks, temporal checks supported by the backend | Initial states, stuttering, fairness, environment moves and acceptance conditions must match the specification |
| Lean | Compiled contradiction from named hypotheses, or a concrete model with proved requirements | A conditional theorem does not show assumptions are satisfiable; correspondence with the source specification remains a separate obligation |
| Manual derivation or sampled tests | Explained candidate conflict or concrete counterexample | Label a manual derivation as such; sampling cannot establish absence of conflicts |

Determine whether an abstraction preserves the conclusion being drawn. Restricting an infinite carrier to a small finite one may make a satisfiable specification look UNSAT. Failure to find a model within that restriction is not a general inconsistency result. Conversely, check that a reported model or counterexample actually represents permitted original behavior. Do not silently identify undefined operations with arbitrary total functions.

When using embedded formulations, retain `formulationSource`/`formulationLocator`, scope and limitations beside the clause encoding. Read [the shared formulation guide](../../mathematical-tests/references/formulations.md) for local source queries and fresh witness evidence. A Lean structure can assume a desired property, and a `def ... : Prop` can state an unproved target. In either case the compiler accepting the declaration is not evidence that the specification has an inhabited model or that the target has been proved. Establish required inputs, initial states and output coverage independently.

For a finite operation contract, enumerate each required input, enumerate its permitted outputs, and retain an input with no output as evidence of a coverage failure. If a precondition is imposed by the specification, check its nonemptiness and compatibility with required inputs before using it. If the contract permits explicit failure, include that failure outcome; do not assume success is required.

For SMT, track original clause IDs independently of solver-generated symbols. Document integer/rational/real versus bit-vector semantics, signedness, overflow, rounding, quantifier ranges, and any finite unrolling. Recheck an extracted core together with the fixed background. A core names constraints used in the encoded conflict; it need not be minimal or identify the only conflict.

For temporal specifications, check initial-state existence before universal path properties. State which executions count: finite versus infinite, deadlock handling, fairness and nondeterminism. A counterexample to a property on a proposed system disproves that system's conformance; it does not show that every possible implementation violates the specification. An unrealizability claim needs the appropriate environment/system quantifiers or strategy argument.

## Optional conflict tradeoff analysis

After the user opts in, identify which requirements, environment assumptions and required scenarios they consider fixed. Treat the remaining requirements as candidates for change without inventing priorities. If the fixed constraints alone conflict, explain that resolving the conflict requires revisiting at least one of them and ask the user which can be reconsidered.

Search for small sets of clauses to remove or relax. For a small conjunction, enumerate removal sets. For supported SMT encodings, track candidate clauses with assumption literals and use a core-guided search for minimal correction sets. A conflict core identifies a subset that cannot hold together. A correction set must restore satisfiability of the full remaining conjunction under the fixed background. Removing a clause from one core can leave another conflict. A removal set is inclusion-minimal if the remainder is satisfiable and restoring any one removed clause makes it unsatisfiable. Claim minimum size or lowest cost only if established using an explicit objective. Label incomplete searches and any inconclusive checks. [Programming Z3, §5.4](https://z3prover.github.io/papers/programmingz3.html)

Translate each promising result into a concrete change to the contract, such as weakening a bound, adding a narrow exception or dropping a promise. Recheck the exact revised text under the full modeled context, including required input/output coverage, nonvacuity and retained guarantees. Check every affected scenario and preserve shared decisions that must work across scenarios. Use a suitable strategy or temporal check when the original obligation requires one.

For each checked option, give the clause IDs and proposed wording, the concrete behavior or coverage the user would give up, what remains guaranteed, and the scope and results of the rechecks. Use a witness to show newly allowed behavior or a scenario that loses support when available. Present the option as viable only within the demonstrated scope. Keep the choice of concession with the user.

## Report shape

Scale the report to the review, but retain the following information:

```text
Scope: specification paths/revisions/hashes; clauses checked and omitted
Interpretation: carriers, equality, inputs/outputs, quantifiers, behavior conventions
Background: environment assumptions and whether they are satisfiable
Mapping: clause ID + source locator -> encoded constraint -> catalog IDs/premises
Formulation: local source/symbol, scope, interpretation differences and omissions
Proof reuse: relied-on expected types/premise mappings and actual fresh evidence
Method: tool/version, encoding path/hash, command, domain/trace bounds

Finding:
  Classification: demonstrated conflict / conditional conflict / ambiguity /
                  missing requirement / inconclusive
  Clauses and required scenario:
  Reason: derivation, no-output input, witness or trace
  Evidence: exact executed result and reproducible artifact
  Scope and translation limitations:
  Optional tradeoff analysis: offer after reporting the conflict
  If requested: proposed clause edits, lost and retained behavior, recheck evidence

Remaining coverage: unchecked clauses/scenarios and why
```

For a clean finite result, say “No conflict in the complete declared Boolean model” or “Every input in the declared finite domain has an allowed outcome,” as appropriate. For a bounded or sampled check, say exactly what was explored. Do not upgrade a local result to “the specification is consistent” without an appropriate model/completeness argument and justified translation.
