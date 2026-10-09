---
name: rtl-functional-verification
description: Plan and execute requested functional RTL verification using project-native tests, scoreboards, and reference models.
---

# RTL Functional Verification

Use when a user requests functional testing or implementation of a testbench for existing RTL. Reuse the project's simulator, testbench framework, scoreboard, and reference model; do not default to cocotb or a specific simulator.

1. Identify target RTL, interface/reset/latency contract, approved requirements, existing tests, reference model, simulator command, and project run policy via `rtl-remote`.
2. Define checks for observable outputs, transaction ordering, reset, boundary values, and relevant protocol behavior. Match latency and tolerance only to the specification. A test plan alone is not a run result.
3. Before writing new test files, state scope and intended paths if the user did not specify them. Preserve existing test conventions and user changes.
4. Run only when requested or required by the task, using the documented project command. Capture exact command, tool/version, seed/configuration, logs, and result.
5. Report pass/fail/skip, mismatches with cycle/transaction context, requirements covered, and limitations. Do not equate one passing test or a smoke test with full functional correctness.

Do not modify production RTL as part of verification unless requested separately. Functional tests do not prove CDC, timing closure, synthesis, or formal properties.
