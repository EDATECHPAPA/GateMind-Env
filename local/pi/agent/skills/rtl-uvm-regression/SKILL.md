---
name: rtl-uvm-regression
description: Run requested UVM tests or regressions on the remote VMware host using the project's existing simulator command and report reproducible per-seed results.
---

# RTL UVM Regression

Use when the user asks to compile/run a UVM test, run selected seeds, or execute a regression. This is a run-control workflow; it does not create a UVM environment or substitute for test planning, coverage analysis, or testbench review.

When Pi Subagent support is available, delegate execution to `rtl-uvm-regression-runner`; otherwise follow the workflow below.

## Workflow

1. Confirm remote worktree, requested top/module, tests, seeds, and run scope with the user/task context.
2. Read project instructions, existing UVM testbench, Makefile/run scripts/CI config, simulator and UVM versions, output locations, and worktree status through `rtl-remote`.
3. Use only the canonical project run command. Inspect it before execution. Do not infer vendor-specific compile flags or create a new command from memory.
4. Confirm the simulator, UVM libraries, and required license environment are available on VMware. Report availability without exposing license values. If required components are missing, stop with the blocker.
5. Execute only the requested tests/seeds using `rtl-remote exec`. Preserve existing output paths, avoid collisions, and follow project limits on parallel jobs.
6. For each test/seed, tie the verdict to the exact run and current source/testbench revision. Inspect the project's freshness mechanism (for example run manifest, source hash, or build dependency timestamps); mark an existing result stale or unknown if its inputs changed or freshness cannot be established. Never count stale logs as current evidence. Do not delete old outputs or silently rerun; rerun only within the requested scope.
7. Record the exact command, simulator/UVM version, seed, exit code, per-test pass/fail, log paths, and any generated coverage artifacts. Separate compile/elaboration, assertion/test, timeout, and infrastructure/license failures. Where the project has no failure index, report each failure with a stable test/seed reference and the relevant log section; do not impose a new issue-file format without approval.
8. Report coverage as produced/merged only when the project's actual merge step succeeds. For gap analysis, use `rtl-coverage-analysis` after the run.
9. Do not automatically add tests, rerun failing seeds, increase the regression, modify exclusions, or change RTL/UVM. If a failure log includes a waveform, recommend `rtl-waveform-analysis` for diagnosis.

## Guardrails

- Never run a simulator unless the user or project task asks for a run.
- Do not install tools, modify license settings, or assume a particular commercial simulator.
- A passing result applies only to the reported tests, seeds, configuration, and checks.
- Do not call coverage merged if artifacts or the merge command are absent/failed.
- Keep raw logs and report concrete paths; do not paraphrase failures as passes.

## Completion report

Include worktree, requested scope, exact command, tool versions, tests/seeds and results, exit codes, logs/artifacts, coverage generation/merge status, failures and limitations, and follow-up needed.
