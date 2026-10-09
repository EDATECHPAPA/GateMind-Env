---
name: rtl-uvm-agent-development
description: Implement or review a reusable UVM protocol agent with project-defined driver, monitor, sequencer, and configuration.
---

# UVM Agent Development

Use when the project needs a reusable active or passive UVM agent for a documented interface.

1. Read the interface contract, transaction semantics, timing, reset behavior, and local UVM conventions.
2. Define sequence item fields from the contract; implement driver/monitor/sequencer responsibilities without hidden DUT hierarchy dependencies.
3. Support passive mode and configuration only if required by the project. Register components using the project's factory conventions.
4. Check handshake sampling, reset, error handling, and transaction reconstruction. Compile with the configured simulator when requested.

Do not assume signal naming, component class templates, or protocol behavior from another codebase.
