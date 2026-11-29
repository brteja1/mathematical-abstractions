# Review the abstraction used for verification

Use this procedure when a verification claim depends on translating a requirement or source program into a different semantic model. Keep the review alongside the existing mapping, with exact source versions, locators and evidence links. Scale the detail to the claims and the risk of losing behavior in the translation.

## Show the mapping in both directions

1. Freeze the original clauses and required scenarios, the source entry points and relevant runtime rules, and the model, checked properties and assumptions. For existing software, inventory the code paths independently of the model. Include initial and boundary states, success, failure and recovery, external effects, timing or interleaving where relevant. When code is still planned, label its side of the mapping provisional and complete it against the actual revision before claiming source verification.
2. Give each selected item a stable row. Use this shape in the existing mapping.

   | Requirement, scenario and expected observation | Source locator, guard and outcome | Abstract state, transition or property | Kept, merged, omitted or assumed, and why | Obligation and evidence |
   | --- | --- | --- | --- | --- |

   Read forwards from each clause and relevant source path to the model. Read backwards from each model guard, initial state, assumption and checked property to the clause or source that licenses it. Flag unmapped paths, model only behaviors and assumptions that exclude required cases. A coverage count means coverage of the declared inventory. Show who or what established that inventory and identify any uninspected areas.
3. For each material choice, show a concrete example of what maps to the same abstract value. Give the reason for that choice and compare one plausible alternative when precision or cost matters. Explain which observations the chosen model preserves, what information it loses, and what change in the guarantee would force a finer model. Mark omissions with a justification and a check when they could affect the result.

## State and check the exact claim

- **Coverage.** Check both directions of the map against the source inventory. A faithfully modeled branch can still implement the wrong requirement. Review the requirement-to-property translation independently of the code-to-model bridge.
- **Soundness for the claimed guarantee.** For a safety proof through overapproximation, state the concrete and abstract semantics and their relation. Show that every in-scope initial state is represented and every relevant concrete step and observation is covered by a matching abstract step or justified sequence. Check that each concrete violation would appear as an abstract violation, or equivalently that the abstract safety result implies the concrete property on related executions. For an inductive fact, check initialization and closure. For other proof styles state the direction needed for the claim. Termination and liveness may require progress, divergence and fairness arguments in addition to step coverage.
- **Precision and semantic completeness.** Say which question the abstraction can answer and where it may return a false alarm or an inconclusive result. To claim completeness, state the relevant semantics, operators or property class and check the precise claim. For example, for forward completeness of a transfer on a stated domain, check whether applying the abstract transfer after abstraction gives the same result as abstracting the concrete transfer result. If claiming every abstract counterexample is realizable, establish that separately at trace level. Exhaustive verification of an abstract model establishes a result about that model. Its transfer to source relies on the bridge and property obligations above. [Cousot and Cousot, *Abstract Interpretation Frameworks*](https://www.di.ens.fr/~cousot/publications.www/CousotCousot-JLC-n2--3-p103--179-1992.pdf)

Use finite enumeration for a declared finite scope, solver obligations with witnesses or a proof checker as appropriate. Where practical, replay a boundary case, challenge an omitted behavior, or deliberately alter a guard to confirm the check detects the expected gap. State which semantics the checker actually consumes, what was manually encoded, and what remains trusted or unchecked. An abstract counterexample should be mapped to a source trace, ruled out with evidence for the stated scope, or marked unresolved.

## Put the mapping in front of a human

Use one invitation record per mapping version across all callers of this procedure. Before asking, check the record and the conversation for a pending invitation or an explicit request, acceptance or decline that covers this version. Reuse that status on handoff or re-entry. If none exists, ask explicitly whether the user wants to participate in reviewing the abstraction and record the invitation as pending. Update the same record when the user replies.

Conduct the human walkthrough only after explicit acceptance. An explicit request to participate counts as acceptance. If the user declines, review the mapping autonomously and continue with tool checks and source evidence. Continue independent mapping and technical checks while an invitation is pending.

For an accepted human review, show a concise review packet before relying on the abstraction for a source-level claim. Lead with the claim and scope, then show the mapping rows for important or disputed choices, remaining gaps, and links to the full inventory and evidence. Walk through one representative concrete execution and one boundary or failure case using source values, abstract states and observations side by side. Include a precision loss example if the model merges behaviors. Ask the reviewer to challenge a specific boundary, omitted path, assumption or alternative interpretation.

For autonomous review, audit the same mapping and preservation obligations against the original clauses and source. Record the autonomous outcome, unresolved gaps and the checks that support each material finding. If the same agent prepared and reviewed the mapping, disclose that in the result.

Record the reviewer and exact artifact versions, the rows and scenarios actually reviewed, the decision and any required changes. Record pending when no response has been received and disclose author or same-agent checks separately. A human may accept the interpretation and its limits. Technical obligations retain their own evidence and status. If the user opts in, keep the human review status pending until the decision is recorded and resolve material objections before relying on disputed claims. Reopen affected rows and linked evidence after changes to the clauses, source, model or assumptions.

## Worked example: bounded queue occupancy

Assume a sequential queue with capacity three and operations that expose only success or rejection and occupancy. Q-INIT requires an empty initial queue. Q-PUSH requires increasing occupancy below capacity and rejecting at capacity without a state change. Q-POP requires decreasing occupancy when nonempty and rejecting when empty without a state change. The example treats the following function and initial value as the entire executable occupancy interface, with integer state and calls restricted to push and pop. Payload and FIFO order are outside these clauses.

```python
initial = 0

def step(n, operation):
    if operation == "push":
        return (n, "full") if n == 3 else (n + 1, "ok")
    if operation == "pop":
        return (n, "empty") if n == 0 else (n - 1, "ok")
    raise ValueError(operation)
```

Use E = {0}, M = {1, 2}, F = {3}. The abstract edges carry the operation and its result.

| Clause | Source case | Abstract mapping | Reason and obligation |
| --- | --- | --- | --- |
| Q-INIT | `initial = 0` | Init = E | Keep the exact initial state. Check concrete inclusion. |
| Q-PUSH | push, `n < 3` | E → M, M → M or F, all ok | Merge the two interior values. Check the arithmetic and lift capacity safety from the three buckets. |
| Q-PUSH | push, `n == 3` | F → F, full | Keep the rejection and state. Check result and self-loop. |
| Q-POP | pop, `n > 0` | F → M, M → M or E, all ok | Keep both possible exits from the merged bucket. Check the arithmetic and lift empty-queue safety. |
| Q-POP | pop, `n == 0` | E → E, empty | Keep the rejection and state. Check result and self-loop. |
| Call assumption | final `raise ValueError` | Outside the admitted operation alphabet | Record the excluded path and confirm the caller restriction before making any claim about the exposed interface. |

Review the rejected push at three alongside its F → F edge. Then ask whether two successful pushes from empty can reach full. The abstract trace E → M → F allows it, but the source gives 0 → 1 → 2. Four singleton states would preserve this distinction. The three buckets preserve the empty and full predicates and cover the concrete occupancy range, but the exact increment and decrement clauses still need the concrete arithmetic check. A proof of those clauses cannot be obtained from the bucket labels alone.
