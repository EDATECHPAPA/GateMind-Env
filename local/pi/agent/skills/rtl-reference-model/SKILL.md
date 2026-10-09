---
name: rtl-reference-model
description: Plan or implement an independent functional reference model for remote RTL/UVM verification, including bit-width semantics, state behavior, testbench integration, and conformance evidence.
---

# RTL Reference Model

This is an optional workflow. Use it when a design needs an independent algorithmic or behavioral oracle for simulation/formal comparison. Do not assume every RTL block needs a separate model.

When Pi Subagent support is available, delegate implementation to `rtl-reference-modeler` after the interface contract is agreed. Otherwise follow the steps below.

## Workflow

1. Confirm the target remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`. Read the spec, approved requirement artifacts, project instructions, existing model and its tests, filelists, and UVM/DPI integration conventions through `rtl-remote`.
2. Determine what the model is intended to validate: algorithm results, transaction-level behavior, cycle-accurate behavior, protocol state, or a combination. The upstream C example is a pure functional model; that is not appropriate for every stateful block.
3. Confirm the implementation language and interface from the project or user. C/DPI-C, C++, SystemVerilog, and other approaches have different ABI and type semantics. If the project does not define a choice, present options and get direction before writing code.
4. Define the model contract before implementation: inputs/outputs, state lifetime, reset behavior, timing abstraction, backpressure/protocol semantics, memory interactions, and how vectors/results are consumed by the testbench.
5. Trace every modeled behavior to specification evidence. Specify exact widths, signedness, arithmetic growth, truncation, saturation, rounding, and error behavior. Leave missing semantics unresolved instead of inventing them.
6. Inspect existing model interfaces before creating anything. Follow project paths and naming. Do not force `refc/`, DPI-C, `ext_mem_read/write`, bandwidth reports, or any upstream template where the project does not use them.
7. Implement independently from RTL. Keep source behavior, expected vectors, and generated vectors distinguishable. Include boundary and corner cases when requested or required by the existing project flow.
8. Use `rtl-remote write` or project-approved edits only for agreed model/test/vector files. Do not modify RTL, constraints, or EDA setup as part of model work.
9. Run only requested/project-required checks. Report compiler, flags, test/vector commands, exit status, and evidence. A successful compile alone does not establish correctness; bit-exact/conformance claims require comparison against an independent specification-derived oracle or approved reference implementation.

## Guardrails

- The specification and approved requirements are the authority; the reference model is not self-validating truth.
- Do not silently copy RTL logic into the model. Shared implementation bugs can hide design defects.
- Do not assume combinational semantics, no clock/reset, a specific C standard, or a particular DPI ABI.
- Avoid C undefined behavior, including signed overflow, invalid shifts, uninitialized reads, and out-of-range memory access.
- Do not invent external memory latency or bandwidth assumptions. Model memory effects only when the project contract requires them.

## Completion report

Summarize the target worktree, model purpose and interface contract, language choice and evidence, remote files changed, arithmetic/state cases covered, checks actually performed, and remaining gaps. Label any unverified behavior plainly.
