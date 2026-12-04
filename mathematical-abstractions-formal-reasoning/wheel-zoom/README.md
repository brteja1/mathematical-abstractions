# Laptop wheel zoom repair

2026-12-04. Scoped specification-driven maintenance, requested using mymem guidance.
Status: complete; regression reproduced on old code, repaired behavior and existing navigation checks passed in all five Chrome scenarios. No lifecycle ledger.

| Obligation | Contract and evidence |
| --- | --- |
| ZOOM-001 | Negative vertical delta zooms in; positive zooms out; reversals act from the visible camera. |
| ZOOM-002 | Wheel events commit immediately and cancel prior camera animation; fractional bursts accumulate. |
| ZOOM-003 | The graph point under the pointer retains its screen position. |
| ZOOM-004 | Normalize pixel/line/page deltas before limiting sensitivity. |
| ZOOM-005 | Preserve span limits without pan drift; retain buttons, selection, Fit, keyboard and drag behavior. |

See [mapping](mapping.md), [lookup log](lookup-log.md), [decisions and derivation](arguments.md), and [tests/evidence](tests.md).

Invoked workflows (paths relative to repository):
- `ai/skills/spec-driven-development/SKILL.md` and `references/verification-maintenance.md`: scoped impact and refreshed evidence.
- `ai/skills/requirements-formalization/SKILL.md`: observable requirements above.
- `ai/skills/implementation-mapping/SKILL.md` and `references/abstraction-review.md`: camera/API correspondence and human walkthrough.
- `ai/skills/implementation-conformance/SKILL.md`: check final code against contract and preserved controls.
- `ai/skills/mathematical-tests/SKILL.md`, `references/catalog-lookup-log.md`, `references/test-design.md`: finite numeric/stateful regression evidence.

Also invoked `/home/raghub/.agents/skills/mymem/SKILL.md`. Recalled capture
`urn:mymem:node/08dc8022-9bd1-468d-a7a6-83cc0b8299f0`, “Using the mathematical-abstractions spec-driven-development skill effectively,” source `session:2026-11-25`; use focused maintenance with honest evidence scope. No KB capture or vocabulary mutation.

Human review: offered a walkthrough; user requested it, then explicitly confirmed “Yes, this matches” after the sign, visible-state, cursor-anchor, burst and limit mapping. Ordinary two-finger scrolling remains zoom. Sensitivity defaults are implementation policy; hardware comfort remains a manual observation.

Impact: `visualization/app.js` camera/wheel behavior invalidates previous zoom evidence and generated `visualization/index.html`. Extend `tests/viewer_label_checks.js`; rebuild only the standalone viewer with `python3 scripts/build_visualization.py`. Existing unrelated dirty graph, Lean, source, viewer synonym changes and dependency pins are preserved. No catalog/Lean edits, theorem claims or skill-policy edits; graph/RDF/Lean and skill tests do not validate this camera change and are outside this maintenance scope. Future changes to the wheel handler, camera, SVG transforms or label/layout refresh must reopen this mapping and rerun browser checks.
