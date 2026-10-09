---
name: rtl-block-contract-testing
description: Define and run focused block-level contract checks for interfaces, handshake behavior, and timing.
---

# RTL Block Contract Testing

Use when a block needs executable checks against an approved boundary contract.

1. Read the frozen interface definition and its documented handshake, timing, reset, and clock requirements.
2. Select observable checks: port/connectivity, valid/ready stability under stall, transfer ordering, reset response, and only specified latency/throughput bounds.
3. Reuse the project's testbench and assertion conventions. Build a stub only when needed by a consumer test, and label it as verification-only.
4. Run only through the configured project flow when requested. Record the tested contract revision and exact results.

Do not import fixed directory names, latency limits, retry counts, or automatic merge gates from an upstream project.
