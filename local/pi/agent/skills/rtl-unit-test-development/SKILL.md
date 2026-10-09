---
name: rtl-unit-test-development
description: Create focused per-module tests for microarchitecture behavior using the project's testbench and oracle conventions.
---

# RTL Unit Test Development

Use for targeted module-level verification beyond compile/connectivity smoke checks. This complements broader regression and integration testing.

1. Confirm the target module, approved microarchitecture/requirements, interface and latency, existing testbench, reference model, and project simulator command via `rtl-remote`.
2. Select a small set of high-value behaviors: reset, state transitions, pipeline boundaries, handshake stalls, arithmetic/format edges, and parameter cases applicable to the module.
3. Define observable expected results and transaction/cycle matching. Use an independent approved oracle where available. Do not invent timing or tolerance.
4. Present proposed test files and scope before writing if not specified. Reuse project framework and style; no mandatory SystemVerilog, UVM, or cocotb preference.
5. Run only when requested or required. Report test list, revision, command/tool/version, outcomes, and untested behavior. A unit test does not establish full regression or system integration.

Do not modify production RTL as part of test development unless separately requested.
