# Explicit trusted-call contracts

TC-0. Preserve existing design/refinement obligations, normative authority,
catalog retrieval, evidence kinds, generated evidence retention, contract examples,
specification-strength guidance and proof admission. Existing skills already
require trust limits and source correspondence; these remain in force.

TC-1. For an external call relied on by a claimed guarantee, record its callee
and version or identity, preconditions, allowed outputs, errors and relevant
side effects in the existing mapping. Mark unavailable identity information.
TC-2. State why the callee contract is trusted, link available tests or proof
with its actual scope, and identify guarantees that depend on it. Unsupported
assumptions remain visible; review or tests do not become universal proofs.
TC-3. Add shared guidance linked from sdd-design and implementation-refinement.
Reuse existing mapping and evidence formats; add no receipt schema, backend,
review mandate or requirement to verify all dependency internals.
TC-4. A proof of code after a call does not establish the callee contract or
wrapper behavior. Check relevant call-site preconditions and error/effect
handling separately. Preserve existing gates for missing required evidence.

Acceptance: a parser wrapper relying on malformed-input rejection records the
parser identity, rejection/error/effect assumptions, trust reason, dependent
wrapper guarantee and available evidence/gaps. A downstream proof alone does
not discharge that boundary. No external call needs no invented contract.
Unknown versions and unverified contracts are reported, not assumed correct.
All requirements can be met through explicit records even when the requested
software correctness claim remains blocked. No new environment assumption.
Source: user-approved proposal, 2026-12-20. This is policy guidance, not efficacy.
