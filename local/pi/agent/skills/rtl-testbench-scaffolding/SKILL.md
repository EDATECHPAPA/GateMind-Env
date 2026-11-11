---
name: rtl-testbench-scaffolding
description: Plan and scaffold a project-native RTL simulation testbench and testcase inventory without assuming a simulator, bus, or verification framework.
---

# RTL Testbench Scaffolding

Adapted from the testbench setup and testcase organization ideas in [`phamcuong21478/rtl-skills`](https://github.com/phamcuong21478/rtl-skills), especially `vtestgen` and `vtestrun`. This version is rewritten for the local Pi / remote VMware workflow and does not assume Vivado, a CPU bus, or a fixed directory layout.

Use this when a project needs a new module/IP simulation harness or a deliberate refresh of its existing testbench structure. For individual tests, use `rtl-unit-test-development`, `rtl-directed-testbench-development`, or the applicable UVM skill instead.

## Workflow

1. Confirm the remote project and worktree with `rtl-remote status`. Read project instructions, the approved interface/behavior documents, top-level RTL, source filelists, existing testbenches, build scripts, simulator configuration, and output conventions.
2. Identify what already exists: testbench framework, clock/reset setup, driver/monitor/scoreboard or reference model, canonical run targets, testcase discovery rules, and report locations. Reuse working project infrastructure; do not create a parallel harness.
3. Classify DUT ports from source and contracts. Record clocks/resets, control interfaces, data inputs/outputs, handshakes, parameters, and observable status. Do not infer a CPU/register bus from signal names. Flag ambiguous interfaces and missing expected behavior.
4. Propose a small harness layout and testcase inventory before writing. For each case, include a stable name, requirement link, intent, stimulus, expected result/checker, applicable parameters or seed, and status. Include a testcase only when behavior is supported by the contract; mark unresolved expectations as open.
5. Reuse the project's simulator, Makefile/build system, filelist format, and result convention. Keep each testcase discoverable and independently runnable where the existing framework permits. Put repeated setup or transaction sequences in the existing shared bench layer, and keep testcase bodies focused on intent.
6. Make checks self-checking against an approved independent expectation where possible. Cover applicable reset, legal boundaries, handshake stalls, state transitions, error/recovery, parameter cases, and concurrency. Use a mirrored stream checker only when the contract guarantees one-to-one in-order transfer; otherwise use a reference model or explicit expected transactions.
7. Before writing, present the exact remote paths to create or change. Preserve existing files and user-authored testcase notes. If a target exists, compare and propose a scoped update; never replace a testbench, build file, or testcase index silently.
8. After authorization, write only the agreed files using `rtl-remote write` or the project's approved remote editing flow. Keep generated simulation output under the project's ignored build/output directory.
9. Re-read the resulting files and check that the testcase inventory agrees with discovered test modules, filelists include required sources, build targets match project conventions, and checks have explicit pass/fail behavior. Do not run simulation unless requested or required by the task; report any static checks separately from simulation evidence.

## Guardrails

- Keep RTL, tests, specifications, and generated EDA data on VMware; do not create a local project mirror.
- Do not impose a CPU-bus control plane, Verilog-2005, synchronous reset, a named `tb/<ip>/` layout, or a specific simulator.
- Do not invent register addresses, latency, reset polarity, protocol rules, expected values, or generic coverage thresholds.
- Do not use DUT internals as the expected-value oracle. If white-box observation is needed, make it an explicit project-approved checker and label it.
- Do not clean output directories or delete existing reports as part of scaffolding.
- A scaffolded testcase is not a passing testcase; report actual run evidence only.

## Completion report

List the remote worktree, source contracts and existing harness reviewed, proposed or changed files, testcase inventory, build/filelist consistency checks, simulation status, and open assumptions.
