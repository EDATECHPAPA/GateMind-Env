---
name: rtl-directed-testbench-development
description: Design or implement portable SystemVerilog directed tests using the project's simulator and interface contract.
---

# Directed SystemVerilog Testbench Development

Use when a task specifically calls for a SystemVerilog testbench or directed test, rather than a framework-neutral test plan.

1. Inspect the DUT, approved behavior/latency, existing bench, simulator invocation, and project SV version.
2. Define transaction-level checks and cycle alignment from the contract. Cover agreed reset, boundary, handshake, state, and parameter cases.
3. Reuse project clock/reset, drivers, monitors, assertions, and scoreboard conventions. Keep expected behavior independent of DUT implementation where practical.
4. Avoid fixed delays, guessed sampling regions, unsupported language features, and duplicate infrastructure.
5. Run only as requested/required and record command, simulator version, seed, and remaining gaps.

Do not introduce UVM or cocotb unless the project uses it or the task requests it. Do not modify production RTL as a testbench task.
