# Read-only task context — sdd-test
Gate LIVE-CONTEXT-015; specification revision 15, R41–R44.

New tests cover revision history, resolved decisions, invalid records, corrupt suffixes, concurrent writers, context-only discovery and symlink refusal. Chrome checks cover both widths, safe text, drawers and retained section/graph state.

Supplied requirements: four task sections; all updates through the agent terminal.
Agent choices: complete explicit JSONL context revisions; unknown for missing
context; source locators displayed as text. No automatic specification parsing.

Mapping, decisions, test rationale and impact:
../formal-reasoning/live-observability/context-design.md.
Consistency: ../formal-reasoning/live-observability/context-consistency.md.
Evidence: ../formal-reasoning/live-observability/evidence/context-revision15/.
The first full regression run passed 115 tests across eight suites, with one
pinned Lean runtime skip. Chrome context and navigation checks passed at
1280 and 600 pixels. The confirmation run also passed; see result.json and the final full log.
These results do not establish authenticity, universal correctness or user approval.
No catalog, Lean, skill-policy or dependency-pin edits apply. Earlier context-free
receipts remain historical; new input hashes cover the changed code and contract.
Next: finish evidence review and delivery. No commit or push is requested.
