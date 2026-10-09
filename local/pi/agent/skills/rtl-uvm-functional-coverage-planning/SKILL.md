---
name: rtl-uvm-functional-coverage-planning
description: Translate verification goals into meaningful UVM covergroups and closure evidence.
---

# UVM Functional Coverage Planning

Use when functional coverage is part of the project's verification goals.

1. Start from requirements, test plan, and protocol state space; identify meaningful transaction, transition, boundary, and cross scenarios.
2. Place sampling at stable monitor/transaction boundaries and document exclusions or illegal bins with rationale.
3. Avoid redundant crosses and bins that cannot occur. Do not set closure percentages without project approval.
4. Relate uncovered bins to missing scenarios and distinguish unhit bins from excluded/unreachable bins.

Coverage measures exercised scenarios; it does not prove correctness by itself.
