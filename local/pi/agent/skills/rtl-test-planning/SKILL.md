---
name: rtl-test-planning
description: Build a test plan for remote RTL from approved requirements and microarchitecture, with traceable scenarios and project-defined coverage goals.
---

# RTL Verification Planning

Use this before implementing focused RTL tests or a UVM/cocotb regression, or when a module's verification scope needs review. This produces a plan only; it does not create tests or claim coverage.

When Pi Subagent support is available, delegate the planning pass to `rtl-test-planner`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read project rules, requirements and acceptance criteria, approved block/microarchitecture/interface documents, RTL if present, current testbench, project coverage goals, and simulator/tool conventions.
3. Find the existing test-plan location and format. Reuse it; if none exists, propose a per-module Markdown plan in the project's verification docs area.
   If the project maintains a testcase catalog, keep each runnable case linked to its requirement and expected checker; reuse the catalog's format rather than imposing a new `tc_list.md` convention.
4. Map each applicable requirement/acceptance criterion to scenarios. Keep original IDs and descriptions. Explicitly list open questions, untestable criteria, and uncovered requirements.
5. Apply relevant test-design methods: equivalence classes, boundary values, FSM transitions, decision tables, protocol stress, directed error/recovery tests, constrained-random, reference-model comparisons, assertions, or formal properties. State why each is applicable.
6. For each scenario record: ID, requirement link, preconditions, stimulus, expected result, observation/checker, and planned coverage point. Include reset, stalls/backpressure, parameter boundaries, concurrency, and error cases only when supported by the contract.
7. Set coverage goals only from project requirements. If none are stated, mark targets as TBD rather than importing generic percentages.
8. Present proposed document path and scenario scope before writing. After authorization, write only the plan through `rtl-remote write`.
9. Summarize what the plan covers and what remains for testbench implementation. Do not run simulation as part of planning.

When planning a new bench from scratch, use `rtl-testbench-scaffolding` to inspect and reuse the project's harness before creating build files or testcase catalogues.

## Guardrails

- Do not invent requirements, IDs, latency, protocol behavior, legal parameter ranges, or coverage targets.
- Do not assume UVM, cocotb, a particular simulator, or a coverage format; follow the project flow.
- Do not generate test code or treat planned scenarios as executed tests.
- Do not silently drop a requirement that has no practical checker; flag it for design/verification review.

## Completion report

List worktree, source artifacts, plan path, requirement coverage, scenario IDs/methods, project-defined coverage goals, open questions, and remaining testbench work.
