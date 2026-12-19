# Larger task canvas and closed secondary panels

Gate LIVE-LAYOUT-005, R16–R18. All configured task contexts render without
task or status selectors. Canvas uses available width and increased height.
Native flow and audit disclosures start closed and retain state over polling.

Mapping and plan: ../formal-reasoning/live-observability/layout-design.md.
Whole-set argument: ../formal-reasoning/live-observability/layout-consistency.md.
Browser tests and limits: ../formal-reasoning/live-observability/layout-checks.md.
Four browser cases and six focused tests passed; full AI suite passed (107 tests, 8 suites, exit 0).
Supplied: remove selectors, increase canvas, closed minimizable panels.
Assumed: exact dimensions and separate sections for multiple configured tasks.
No compiled proof or independent review is claimed.
