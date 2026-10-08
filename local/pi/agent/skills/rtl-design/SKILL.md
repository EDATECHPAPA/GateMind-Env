---
name: rtl-design
description: Plan and implement SystemVerilog RTL and UVM changes with repository evidence.
---

# RTL and UVM task workflow

1. Inspect the relevant specification, module hierarchy, package/filelist order, interfaces, reset/clock assumptions, and testbench conventions on the remote host.
2. Summarize the proposed behavior and affected files before broad changes. Preserve existing interfaces unless the request requires a change.
3. Implement synthesizable RTL separately from testbench-only code. Make reset, handshake, latency, parameter, and error behavior explicit.
4. Update or add focused UVM sequences, agents, scoreboards, or assertions only when appropriate to the requested change.
5. Run the available syntax/lint/simulation flow on the VMware host. Use discovered tools and existing project scripts; report unavailable dependencies instead of substituting an unapproved flow.
