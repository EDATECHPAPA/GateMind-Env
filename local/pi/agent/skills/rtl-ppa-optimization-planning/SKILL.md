---
name: rtl-ppa-optimization-planning
description: Propose scoped RTL optimization experiments from comparable PPA reports and explicit project goals.
---

# RTL PPA Optimization Planning

Use when project reports show a PPA gap and the user wants optimization options. This is a recommendation workflow; it does not automatically patch RTL or launch optimization loops.

1. Establish target metrics and weights, baseline and candidate reports, tool/library/corner, constraints, run stage, and allowed edit scope via `rtl-remote`.
2. Verify reports are comparable. Identify the actual limiting metric and evidence (critical path, area breakdown, activity/power data); do not infer PPA cause from RTL appearance alone.
3. Propose a small set of scoped experiments with expected mechanism, affected paths, functional/verification risks, and required measurement. Separate hypotheses from measured results.
4. Reject options that violate functional/interface contracts, lack a valid baseline, rely on unverified timing exceptions, or cannot be measured in the configured flow.
5. Present experiments for owner selection. Make changes and run synthesis, equivalence, regression, or timing checks only when explicitly authorized and according to project policy.

Do not import DC-specific thresholds, timing regression guards, generic weights, fixed iteration counts, auto-rollback commands, or cleanup state. Report when optimization is blocked by missing project/tool inputs.
