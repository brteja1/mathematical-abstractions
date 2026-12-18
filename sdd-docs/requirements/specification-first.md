# Specification-first changes

Revision 1. Source: user requests, 2026-12-18, current session.

SF-1: For every requirement change, update the authoritative specification before any project code or other document changes.
This includes repairs, extensions, wording changes, direct skill use, and resumed tasks.
Read-only inspection is allowed. Gate metadata is the only bookkeeping exception before the specification update.
Keep old clause IDs and revisions. Record supplied requirements separately from assumptions.
Existing unrelated edits form the starting snapshot. They must not be removed or treated as new task changes.

SF-2: Check the complete revised requirement set for consistency before design or implementation.
Check retained and changed clauses together, admitted inputs, and nonvacuity.
Failed, blocked, missing, stale, and inconclusive results cannot open the gate.
Record the actual method, scope, evidence, gaps, and result. Do not infer consistency from a complete status alone.

SF-3: Use executable gate commands to record the starting snapshot, specification update, and consistency receipt.
Reject an unchanged specification, earlier changes to other files, and a changed specification after validation.
A new revision requires a new gate. Carry gate identity and fingerprints across handoffs.

SF-4: Apply shared instructions to every skill entrypoint. Run the gate before dependent edits and delivery.
The gate enforces declared workflow checkpoints. It is not an operating-system write barrier or a natural-language consistency solver.
Changes made and restored between checks cannot be detected. Undeclared requirement changes remain a trust limit.

Validation scenarios: specification-only update succeeds. Code-first and document-first updates fail.
Missing or unsuccessful consistency evidence fails. Changed validated inputs fail.
A fresh specification with a successful, scoped consistency receipt permits dependent work.

Agent proposal review: accepted for implementation under the user's requested scope.
No stakeholder acceptance or independent review is asserted.
