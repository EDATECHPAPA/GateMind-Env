---
name: rtl-protocol-review
description: Review RTL protocol behavior against an approved standard or project interface contract, including handshake, ordering, backpressure, reset, error, and recovery behavior.
---

# RTL Protocol Review

Use this for a focused review of a standard or project-specific RTL protocol. It complements protocol checks in `rtl-review-signoff`; it does not replace full RTL signoff, simulation, or formal proof.

When Pi Subagent support is available, delegate the read-only review to `rtl-protocol-reviewer`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read the RTL hierarchy, approved protocol/interface contract and revision, microarchitecture, current SVA/UVM agents, relevant filelists, and existing verification results through `rtl-remote`.
3. Establish the source of truth. For AXI/AHB/APB or another standard, use the exact project-approved specification/version or checker rules and cite clause numbers when available. For a custom protocol, derive checks only from the approved project contract. If the contract or revision is missing, identify that gap.
4. Trace a transaction from request through acceptance and completion. Check payload stability, ordering, concurrency, backpressure, response matching, reset interruption, retries, errors, timeouts, and progress/fairness according to the actual contract.
5. Check both sides of the interface and interactions across channels. Consider sustained stalls and legal reorderings, not only the happy path. For AXI, assess independent channel behavior and matching IDs/bursts using the relevant approved specification; do not apply a rule to a variant without verifying applicability.
6. Review current assertions and UVM monitors/sequences for the behaviors above. If the user asks to add assertions, use `rtl-sva`; if they ask to update UVM stimulus/monitoring, use `rtl-uvm-bfm`.
7. Report each finding with the contract clause or requirement, file/line, concrete violating sequence, impact, and evidence tier. Separate static reasoning from simulation/formal results.

## Guardrails

- Do not invent protocol timing, signal ownership, reset semantics, allowed reordering, or timeout behavior.
- Do not treat generic examples in the signoff checklist as normative requirements for a different protocol or variant.
- Do not claim full compliance from compilation, lint, or limited simulation.
- This skill is review-only. Do not edit RTL, assertions, UVM, constraints, or specifications.

## Completion report

Include protocol/version or project contract, worktree, files reviewed, lifecycle coverage, findings and clauses, existing assertion/test coverage, evidence actually available, and open contract questions.
