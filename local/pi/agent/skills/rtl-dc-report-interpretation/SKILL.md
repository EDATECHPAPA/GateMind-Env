---
name: rtl-dc-report-interpretation
description: Interpret existing Synopsys Design Compiler reports with provenance, units, and flow-specific caveats.
---

# Design Compiler Report Interpretation

Use only when the project has existing Synopsys DC reports. For other tools, use `rtl-synthesis-report-extraction` and the tool's own report definitions.

1. Identify DC version, design revision/top, library and operating corner, constraints, run stage, and report set. Verify reports belong to one run.
2. Extract area, timing/slack, power, QoR, warnings, and critical path details using project scripts/documentation where available. Preserve exact units and tool terminology.
3. Check path endpoints, unconstrained paths, timing exceptions, and report completeness. Do not infer CTS/routed timing from synthesis reports or compare incompatible corners/configurations.
4. Compare against project budgets only when metric definitions and conditions match. Explain missing or ambiguous fields and any parser limitations.
5. Report extracted values with source file/section and whether the result is measured, estimated, or unavailable. Do not run DC or create a parser unless requested.

This is tool-specific interpretation, not approval of constraints or signoff.
