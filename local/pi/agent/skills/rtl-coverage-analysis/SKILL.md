---
name: rtl-coverage-analysis
description: Analyze existing RTL verification coverage reports and prioritize gaps using project requirements, test plans, and actual report evidence.
---

# RTL Coverage Gap Analysis

Use this after a regression has produced coverage artifacts. The workflow reviews available evidence and recommends follow-up; it does not execute simulations or modify tests, RTL, exclusions, or coverage databases.

When Pi Subagent support is available, delegate the read-only analysis to `rtl-coverage-analyst`; otherwise follow the workflow directly.

## Workflow

1. Confirm the remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Locate one specific regression run, its tool/version/configuration, test list and seeds, raw and merged coverage artifacts, project targets, and any exclusions. Do not combine artifacts from different runs.
3. Inspect the report format and metrics actually collected. Report functional coverage separately from line, branch, toggle, FSM, assertion, or other metrics. Include numerator/denominator and scope when the report supplies them.
4. Read the test plan, approved requirements/acceptance criteria, relevant architecture/microarchitecture, RTL, and test results. Map gaps to requirements and planned scenarios only where artifacts support the link.
5. Classify each gap as `NOT_HIT`, `MISSING_COVERPOINT`, `POSSIBLY_UNREACHABLE`, `OUT_OF_SCOPE`, or `UNKNOWN`. Distinguish missing stimulus from missing instrumentation and configuration limits.
6. Prioritize by requirement criticality and plausible failure impact. Recommend concrete follow-up scenarios for actionable gaps, including setup, stimulus outline, expected observation, and linked requirement.
7. Treat an uncovered bin as unproven reachability status unless formal or structural evidence supports a stronger claim. Never silently waive or edit exclusions.
8. Present the analysis and its source reports. If a saved report is requested, propose its path and write it only after authorization through `rtl-remote`.

## Guardrails

- Do not assume fixed line/FSM/toggle/function coverage targets; use only project-approved goals.
- Do not invent coverage numbers, future convergence estimates, test IDs, requirements, or tool results.
- Do not claim a bin is unreachable from zero hits alone. Any exclusion needs project evidence and its approval process.
- Do not generate directed tests or rerun regression as a side effect of coverage analysis.
- A high coverage percentage is not a proof of functional correctness or signoff.

## Completion report

Include worktree/run identity, tools and versions, report files, scope and metrics, gap classifications and priorities, requirement/test-plan links, recommended scenarios, exclusions/evidence, and unresolved limitations.
