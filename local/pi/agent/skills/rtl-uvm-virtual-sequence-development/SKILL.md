---
name: rtl-uvm-virtual-sequence-development
description: Coordinate multiple UVM agents to exercise system scenarios and cross-interface ordering.
---

# UVM Virtual Sequence Development

Use when a scenario spans multiple sequencers or interfaces.

1. Map scenario phases, participating agents, synchronization points, and expected cross-interface ordering from the test plan.
2. Use virtual sequencer/configuration patterns already established by the project.
3. Avoid races caused by implicit start order; make dependencies and timeouts explicit using project conventions.
4. Keep checks in monitors/scoreboards and report scenario-level coverage intent.

Do not start unrelated sequences or add unbounded waits to force a passing test.
