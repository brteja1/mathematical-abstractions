# Task document links — sdd-validate-spec
Gate LIVE-DOCS-016, specification revision 16, R45–R46.

Supplied: links to requirements, design and abstraction mapping inside the task
browser. All updates remain through the agent terminal.
Agent choices: optional bounded UTF-8 snapshots attached to complete context
revisions; plain text in the existing drawer; source path, hash and revision.

The selected task shows three links above its context sections. The drawer
shows recorded text. Browser HTTP adds no route and reads no arbitrary files.
Missing attachments show unavailable; source edits require a new terminal
revision. Earlier contexts replay unchanged. Recorded work, evidence, graph
navigation and approval meaning remain separate.

Abstraction mapping, API/carrier/absence conventions, design and test rationale:
sdd-docs/formal-reasoning/live-observability/documents-design.md.
Complete-set direct consistency argument: documents-consistency.md in that
folder. Evidence: evidence/documents-revision16/. Results are retained there;
finite browser/unit/regression checks and same-agent review are not a proof.
No graph, Lean, dependency pins or skill-policy changes apply.

Validation: 116 tests in eight suites passed; one pinned Lean runtime check
skipped. Browser link and navigation checks passed at 1280 and 600 pixels.
