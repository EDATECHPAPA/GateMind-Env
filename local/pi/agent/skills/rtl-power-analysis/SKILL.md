---
name: rtl-power-analysis
description: Analyze project power targets and available RTL, activity, synthesis, and power reports with explicit assumptions and evidence tiers.
---

# RTL Power Analysis

Use when a project defines power targets or requests power-risk analysis. RTL-only estimates are qualitative or order-of-magnitude; they are not signoff estimates.

1. Locate approved power budgets, operating modes, voltage/frequency corners, activity sources, power intent, and available synthesis/implementation/power reports via `rtl-remote`.
2. Separate measured/report-derived power from RTL-level hypotheses. Record tool, version, libraries, corner, activity source, and report provenance when available.
3. Review switching/activity risks, clock gating, operand isolation, memories, power modes, and domain isolation/retention only where relevant. Coordinate clock gating concerns with clock/reset review and do not infer physical cell behavior from RTL patterns.
4. Compare against explicit project budgets only. Do not invent voltage, capacitance, toggle factors, accuracy percentages, or savings estimates. If required inputs are missing, list the inputs needed instead of producing synthetic numbers.
5. Recommend investigation or design options with expected tradeoffs; do not modify RTL or power intent unless requested. Run power tools only through an approved project flow and when requested.

Output: target and operating assumptions, evidence sources, measured results or clearly labeled qualitative risks, budget comparison, gaps, and validation limits.
