---
name: rtl-regression-triage
description: Triage multi-run RTL regression results for stable failures, intermittency, seed/configuration patterns, and coverage trends.
---

# RTL Regression Triage

Use when multiple comparable regression runs, seeds, configurations, or coverage reports are available. This analyzes existing evidence; it does not run or modify regressions by default.

1. Identify the exact design revision, testbench revision, simulator/configuration, seed list, and log/report sources. Do not combine incomparable runs without labeling the differences.
2. Summarize pass/fail/skip counts by test and run. Classify consistent failures separately from mixed outcomes. Call an outcome intermittent only when multiple observations support it; report sample size and pass rate.
3. Map failures to seeds/configurations and common error/assertion signatures. Treat correlation as a lead, not proof of cause. Keep infrastructure errors separate from DUT failures unless evidence links them.
4. Compare coverage or performance trends only across compatible reports with matching metric definitions. Show actual points and sample counts; do not project convergence from insufficient data or import generic thresholds.
5. Recommend reproducible next steps, such as rerunning a failing seed or inspecting a common assertion. Do not alter tests, RTL, scripts, waive failures, or run additional jobs unless requested.

Output: source/revision table, per-test statistics, intermittent/deterministic/infrastructure classification, seed/configuration correlations, trend evidence, and unresolved causes.
