---
name: rtl-bug-reproduction
description: Reduce a reported remote RTL failure to an isolated reproducible test, using existing logs/waveforms and the project's native verification flow.
---

# RTL Bug Reproduction

Use this when a user asks to reproduce or isolate a reported RTL bug. This workflow may create a separate repro-only test after authorization; it does not fix production RTL.

When Pi Subagent support is available, delegate to `rtl-bug-reproducer`; otherwise follow this workflow directly.

## Workflow

1. Confirm remote project/worktree and the reported failing test, configuration, expected behavior, and reproduction scope.
2. Read the failure log, current test, simulator command/configuration, contract, and relevant RTL. Use `rtl-waveform-analysis` when an existing trace is available.
3. Identify the minimum stimulus and smallest testbench layer that should preserve the failure. Keep reset, ordering, concurrency, parameters, timing, and environment assumptions that could be causal.
4. Present the repro artifact path and reduction plan. After authorization, create only an isolated reproduction test following the project's existing testbench conventions.
5. Run the repro only when explicitly requested or required by the task, using the project's existing command. Record tool/version, configuration, seed, exact command, exit status, failure point, and logs.
6. If it reproduces, report the confirmed behavior and trace. If it does not, report the tested conditions and label the issue unresolved; do not declare it fixed or disproven.
7. Keep a root-cause hypothesis distinct from a confirmed cause. Do not edit RTL; hand off the diagnosis for a separate fix request.

## Guardrails

- Do not change production RTL, constraints, or existing regression tests.
- Do not assume a VCD diff script, waveform parser, simulator, or directory layout.
- A suspected RTL location is not a confirmed root cause without a reproducing trace and source analysis.
- Do not add repro cases to the standard regression unless separately requested.

## Completion report

Include worktree, failure source, reduction plan, repro files, run command/configuration if run, result and logs, failure point, cause confidence, and unresolved conditions.
