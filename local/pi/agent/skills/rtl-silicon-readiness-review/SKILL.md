---
name: rtl-silicon-readiness-review
description: Assemble an evidence-based readiness assessment from existing constraint, synthesis, timing, CDC, integration, and functional reports.
---

# RTL Silicon Readiness Review

Use after functional verification when the project asks for a silicon-oriented readiness summary. This aggregates evidence; it does not itself run STA, CDC, synthesis, formal, or signoff tools.

1. Identify top-level scope, release revision, project signoff criteria, required reports, constraints/corners, and responsible owners via `rtl-remote`.
2. Inspect matching reports for constraints, synthesis, STA, CDC/RDC, equivalence (if required), integration, and top-level functional checks. Verify report provenance and that each applies to the same RTL revision/configuration.
3. Separate PASS evidence, failures, warnings, missing reports, not-applicable items, and stale/mismatched runs. Do not infer signoff from tool installation or a summary without source reports.
4. Compare against project-owned signoff checklist only. Report open blockers and evidence needed; do not invent release thresholds or mark readiness based on generic criteria.
5. Return a readiness matrix for responsible owners. Do not create persistent gate state or automatically authorize tapeout/release.
