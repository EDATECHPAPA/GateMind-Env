---
name: rtl-uvm-sequence-development
description: Create reusable UVM sequences that target specified RTL behaviors, boundaries, and legal/illegal transactions.
---

# UVM Sequence Development

Use when implementing stimulus for an established UVM agent and approved verification plan.

1. Identify required scenarios, transaction constraints, legal/illegal cases, reset and backpressure behavior.
2. Build reusable base and focused sequences through sequencer/sequence-item interfaces; do not drive DUT signals directly.
3. Make boundary values reachable and illegal values intentional. Use deterministic seeds or constraints that can reproduce a failure.
4. Keep scenario intent visible in names/reports and link sequences to requirement or coverage goals.

Do not invent protocol legality or use arbitrary delays to model cycle behavior.
