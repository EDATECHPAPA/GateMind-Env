---
name: rtl-uvm-scoreboard-development
description: Design UVM scoreboards and predictors that compare observed transactions against an independent project-approved oracle.
---

# UVM Scoreboard Development

Use when a project requires transaction-level checking in UVM.

1. Confirm the reference model/oracle, transaction identity, ordering, latency, reset cancellation, and tolerance rules.
2. Choose in-order or out-of-order matching from the interface contract. Track outstanding transactions and flush/reset behavior explicitly.
3. Feed the scoreboard from monitor analysis transactions; avoid peeking into DUT internals.
4. Report mismatches with transaction ID, expected/actual values, timing context, and reproducible seed.

Do not copy DUT logic into the predictor or invent latency/tolerance.
