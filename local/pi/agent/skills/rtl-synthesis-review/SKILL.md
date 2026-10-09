---
name: rtl-synthesis-review
description: Review existing remote synthesis and implementation reports for configuration consistency, constraint coverage, area/timing evidence, and signoff limits.
---

# RTL Synthesis Report Review

Use this for a review of an existing synthesis or implementation run. This skill does not configure or run an EDA tool. It complements the backend portions of `rtl-review-signoff`; it does not replace project-defined synthesis signoff.

When Pi Subagent support is available, delegate the read-only report review to `rtl-synthesis-reviewer`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Locate the project's synthesis instructions, RTL/filelists, SDC/constraints, run scripts, library/corner declarations, raw logs, and summarized reports through `rtl-remote`.
3. Record tool and version, top, run stage (synthesis, placement, route), target library/corner, operating conditions, constraints, and the baseline configuration. Missing metadata limits the review.
4. Check report consistency: all artifacts from the same run; no elaboration/synthesis errors; warnings and inferred latches accounted for; unresolved black boxes and memories understood; area totals and units identified; timing paths and unconstrained endpoints visible; power metric and activity assumptions stated if power is reported.
5. Check constraint coverage and obvious mismatches against the project contract. Do not invent clocks, IO delays, false paths, multicycle paths, or operating corners.
6. Compare PPA only with a matching baseline and configuration. Label mapped synthesis estimates separately from placement or routed results. Do not translate generic-library area into a foundry-area claim.
7. Report findings with direct artifact evidence, configuration gaps, and the strongest conclusion the available evidence supports. Do not edit files or run synthesis.

## Guardrails

- No default Yosys, NanGate45, FPGA, process node, liberty file, or area conversion.
- Do not generate or edit SDC, scripts, RTL, or reports during this review.
- A clean synthesis run does not prove timing closure, physical closure, or tapeout readiness.
- If the flow, library, constraints, or run stage cannot be established, mark PPA/signoff conclusions unavailable.

## Completion report

Include worktree, flow/tool/version, top and run stage, target library/corner, constraints, baseline comparability, area/timing/power units and evidence, warnings, missing artifacts, and conclusion limits.
