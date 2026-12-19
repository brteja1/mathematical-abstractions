# Bounded canvas navigation

Gate LIVE-NAV-013; specification revision 13, R35–R38.
Supplied: smaller page-width canvas, running and selected-node context, fit,
zoom, scrolling and stable drawing. Agent choices: clamp(260px,42vh,420px),
immediate neighbors, explicit Open task, SVG scaling and native scrollbars.

Specification revision 13 supplies R35–R38. Page width, recording and evidence rules remain. Height and direct-open behavior are revised as stated in the specification.

Mapping and impact: ../formal-reasoning/live-observability/nav-design.md.
Complete-set consistency: nav-consistency.md in that folder. Inputs, full logs,
DOM, screenshots and result: evidence/nav-revision13/. Prior browser receipts
are historical for changed HTML. The first AI run overlapped source edits and
is not the final-input receipt. The final run uses the completed source.
Finite Chrome tests and same-agent review do not prove all browser behavior or
frame time. No Lean proof, catalog build, dependency or capture change applies.
