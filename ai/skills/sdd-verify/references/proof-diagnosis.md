# Diagnose a failed proof

Use this guide when acquisition or verification cannot discharge a required
proof. Keep the original obligation ID, proposition, mapped carriers, equality,
operations, assumptions and required inputs in the task evidence.

## Reproduce and classify

Retain the exact command, working directory, tool/configuration versions, input
hashes, exit status and complete diagnostics. Reproduce the failure when feasible;
state when reproduction is unavailable. Do not call a tool failure a counterexample.

Classify the evidence, leaving uncertain causes explicit:

- Tool or environment failure: unavailable dependency, wrong version or invocation.
- Mapping error: wrong carrier, equality, operation, definedness or assumption.
- Missing support: an import, premise, lemma or justified invariant is needed.
- Candidate defect: a valid counterexample violates a required model property.
- Unresolved proof gap: the method has not discharged the goal.

An unsolved goal alone establishes neither falsity nor a candidate defect. Check
any counterexample against the original semantics and admitted inputs.

## Isolate and repair

A smaller example or lemma can isolate the cause. Mark it diagnostic and link
it to the original obligation; success on it does not replace the required proof.
Fix the environment or mapping, prove the supporting lemma, or repair a justified
invariant or candidate model as the evidence requires. Retrieve missing mathematical
support through the existing catalog/acquisition workflow. Keep its gap reporting,
source provenance, model-satisfaction and retention-choice gates.

Do not assume the target result, silently strengthen hypotheses, exclude required
inputs or weaken the contract to obtain success. A required specification revision
uses the existing authorization and specification-first gate. There is no automatic
retry loop or fixed attempt count.

## Return to the original obligation

After relevant repair, compile the original required theorem declarations,
expected-type checks and axiom audits in the pinned environment. Refresh affected
dependent evidence under verification-maintenance. Record the repair and actual
results; a successful isolated goal or stale compiler log is insufficient.
Return each resolution or exact blocker to the originating task with its obligation
ID and pending status. Acquisition is complete only under its existing gates;
unverified work remains unsupported.

For example, an upper-bound merge proof might fail because of an unavailable
import, a reversed order mapping, a missing supporting lemma or a genuinely bad
candidate operation. Diagnose these separately. A smaller bound check helps locate
the issue; only the original model and task proofs discharge the acquisition need.
