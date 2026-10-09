---
name: rtl-system-design-note
description: Produce a source-grounded system-level design note for RTL handoff and maintenance.
---

# RTL System Design Note

Use for system-level handoff documentation. This complements `rtl-module-documentation`, which focuses on individual modules.

1. Agree scope, audience, destination, and source revision. Inspect approved requirements, architecture/microarchitecture, RTL hierarchy, interfaces, and relevant verification/review evidence through `rtl-remote`.
2. Document actual implementation: system purpose, block relationships/data flow, key interfaces, clock/reset domains, control sequencing, configuration/parameters, and significant design decisions.
3. Distinguish design intent from observed implementation. Cite source paths and sections/lines. Include diagrams only where they clarify real hierarchy or flow; use repository-supported formats.
4. Include verification status only from inspected reports, naming tool/configuration and gaps. Do not infer PASS from the existence of tests or claim PPA without a matching report.
5. Write only to the agreed documentation path. Review names, widths, and diagrams against RTL before delivery; do not modify design sources.

Keep unknown or conflicting details explicit. A design note is not a signoff report.
