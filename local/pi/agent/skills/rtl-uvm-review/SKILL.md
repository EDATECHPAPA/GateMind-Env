---
name: rtl-uvm-review
description: Review remote UVM testbench code for correct stimulus and observation, scoreboard behavior, reset/backpressure handling, and meaningful coverage.
---

# RTL UVM Testbench Review

Use this for a focused review of UVM testbench changes. It complements `rtl-review-signoff` and the focused `rtl-protocol-review`; it does not replace RTL signoff or protocol compliance review.

When Pi Subagent support is available, delegate the read-only review to `rtl-uvm-reviewer`; otherwise follow this workflow directly.

## Workflow

1. Select the remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read the changed files and full context: test, virtual sequence, sequence item, sequencer, driver, monitor, scoreboard/reference model, coverage collector, interface/clocking blocks, filelists, project conventions, simulator/UVM version, and relevant logs.
3. Trace stimulus from sequence to DUT and observations from DUT through monitor to scoreboard and coverage. Check single ownership of driven signals, protocol-complete sampling, and consistency of transaction fields.
4. Check reset, stalls/backpressure, error/retry, concurrency, response ordering, test completion, objections, watchdogs, and failure reporting against the project contract.
5. Review comparison completeness and coverage intent. Identify vacuous tests, unobserved errors, missing corner cases, ignored objections, and coverage that can be hit without satisfying the intended behavior.
6. Run no simulation by default. If the task explicitly requests verification, use the project's existing command and report simulator/UVM versions, test and seed, exit status, logs, and actual coverage results.
7. Report findings with file/line, a concrete failure or false-pass scenario, severity, and evidence. Keep UVM testbench findings distinct from DUT RTL findings.

## Guardrails

- Follow the repository's actual UVM and simulator conventions; do not impose upstream naming or vendor behavior.
- Do not change UVM code, RTL, protocol contracts, or tests during a review.
- Do not treat compilation as evidence of functional checking or coverage closure.
- Use `rtl-protocol-review` for protocol contract compliance and `rtl-sva` for assertion authoring/formal properties.

## Completion report

List the selected worktree, files reviewed, transaction trace, checks/logs actually examined, findings, coverage gaps, and unresolved assumptions.
