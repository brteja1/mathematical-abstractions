# Proof-failure diagnosis

PD-0. Preserve all existing acquisition, verification, catalog retrieval, source
provenance, semantic mapping, input coverage, nonvacuity, retention-choice and
proof/audit gates, including prior approved skill guidance.
PD-1. Reproduce the exact failing command when feasible and retain diagnostics,
input identity and original obligation. Label unavailable reproduction clearly.
PD-2. Distinguish tool/environment failures, semantic mapping errors, missing
premises/supporting lemmas, candidate-model defects and unresolved proof gaps.
An unsolved goal alone does not prove the target false or the model invalid.
PD-3. Isolate a smaller diagnostic check without replacing or weakening the
original obligation. Repair supporting proofs or justified invariants/models;
do not assume the target, strengthen hypotheses silently or change requirements.
PD-4. After relevant repair, compile the original required theorem(s), expected
type checks and axiom audits; refresh affected evidence and return resolution
or exact blocker to the originating task. Unverified work stays pending.
PD-5. Add one shared guide linked from sdd-acquire-abstractions and sdd-verify.
No new backend, automatic retry loop, fixed attempt count or reviewer mandate.

Acceptance: for an upper-bound merge obligation, distinguish a missing import
from an incorrect order mapping or missing lemma; a concrete failing candidate
requires repair/rejection rather than tactic retries. A smaller check is only
diagnostic. Successful repair must satisfy the original mapped obligation and
audits. Inconclusive diagnosis may remain an explicit blocker. No compiler or
mathematical success is assumed. Guidance efficacy is untested.
Source: user-approved proposal and explanation, 2026-12-20.
