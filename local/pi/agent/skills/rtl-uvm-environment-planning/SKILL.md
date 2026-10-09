---
name: rtl-uvm-environment-planning
description: Plan a reusable UVM testbench hierarchy from project interfaces, verification goals, and simulator constraints.
---

# UVM Environment Planning

Use when UVM is selected by the project and an environment structure is needed.

1. Inspect project UVM version, simulator/build flow, DUT interface, existing packages, and verification plan.
2. Propose agent boundaries, transaction/item model, virtual interfaces, environment/configuration, scoreboard, coverage subscribers, and test hierarchy.
3. Map each component to a verification responsibility; keep expected behavior independent from DUT implementation.
4. Follow local naming and factory/configuration conventions. State assumptions and compile dependencies explicitly.

This plans structure; it does not assume commercial tools, a particular bus protocol, or generate a full environment without an implementation request.
