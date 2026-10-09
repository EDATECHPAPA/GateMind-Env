---
name: rtl-cross-layer-design-review
description: Audit consistency across approved requirements, architecture, microarchitecture, RTL, and verification evidence.
---

# Cross-Layer RTL Design Review

Use for an end-to-end consistency audit across design layers. This complements single-boundary stage review and requirement traceability; it does not impose fixed completeness thresholds.

1. Identify available authoritative artifacts and their revisions: requirements/spec, architecture, microarchitecture, RTL, assertions/tests, and relevant existing review/run evidence. Use `rtl-remote`.
2. Trace selected requirements through intermediate design decisions to RTL and verification. Preserve project IDs/schema; cite file and section/line at each link.
3. Identify semantic drift, missing intermediate decisions, interface/parameter/reset/clock mismatches, unresolved assumptions, and design debt that has evidence. Separate confirmed defect from possible gap.
4. State coverage and denominator explicitly. Missing or incompatible artifacts limit the scope; do not treat absence as proof of failure or claim complete review when only a subset was inspected.
5. Summarize structural patterns (module boundaries, port/interface complexity, repeated assumptions) descriptively unless the project has explicit thresholds. Keep qualitative design advice separate from evidence-based findings.

Do not modify design files or use generic metric thresholds. Return an evidence-linked trace and unresolved questions. Gate approval remains with the owner.
