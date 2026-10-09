---
name: rtl-uvm-bfm
description: Design or update remote project-native UVM drivers, monitors, transaction items, and bus functional models using the approved RTL interface and protocol contract.
---

# UVM Bus Functional Model

Use this only when the task requires a UVM-side driver, monitor, or protocol BFM. This is separate from the upstream SystemC/TLM BFM flow and follows the project's existing UVM environment.

When Pi Subagent support is available, delegate implementation to `rtl-uvm-bfm-designer`; otherwise follow the workflow below.

## Workflow

1. Confirm the remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read the approved interface/microarchitecture docs and inspect the current UVM agent, driver, monitor, sequencer, sequence item, virtual interface, clocking blocks, configuration, package order, filelists, and simulator/UVM versions.
3. Agree on protocol ownership: which side drives each signal, which interface edge samples it, how reset is handled, and how ready/valid or request/response backpressure behaves.
4. Reuse the project's active/passive agent, config_db, transaction, reporting, and factory conventions. Avoid creating a parallel agent architecture.
5. Keep stimulus in the sequence/driver path. Keep observation and transaction reconstruction in the monitor. Sample only protocol-complete transfers; preserve error responses, reset interruptions, retries, and legal backpressure behavior defined by the protocol.
6. Modify only the explicitly agreed UVM/testbench files. Do not add implementation details to RTL or assume that a SystemC/TLM BFM is required.
7. Run only user-requested or project-required checks. Report compile/simulation commands, simulator and UVM versions, exit status, relevant log paths, and protocol cases not exercised.

## Guardrails

- Do not invent protocol timing, signal ownership, clocking edges, reset behavior, or transaction semantics.
- Do not infer DUT internal state from the BFM or drive signals owned by the DUT.
- Compilation does not prove correct handshaking or coverage. State what evidence was actually collected.

## Completion report

List remote files changed, agent responsibilities and interface contract, reset/backpressure/error behavior, checks performed, logs, and remaining coverage gaps.
