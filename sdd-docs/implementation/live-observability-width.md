# Page-width canvas

Gate LIVE-WIDTH-012; R34. Supplied: canvas width equals page width. Agent
choice: cancel the main content gutters for project and task canvases; keep
internal scrolling and graph coordinates. R1–R33 remain. No layout change.

Mapping and evidence impact: ../formal-reasoning/live-observability/width-design.md.
Complete-set consistency: width-consistency.md in that folder. Fresh Chrome
checks pass at 1280 and 600 pixels: both canvases align to the page edges,
wide content does not widen the page, SVG/scroll remain stable, and selection
and direction work. Logs, DOM, screenshots and hashes: evidence/width-revision12/.
CSS-only scope uses browser and diff checks; unchanged AI suite not rerun.
Review is by the same agent; finite tests do not prove every browser.
