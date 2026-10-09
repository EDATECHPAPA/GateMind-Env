---
name: rtl-uvm-portability-review
description: Review UVM testbench code for simulator portability, race-prone timing, and hidden DUT dependencies.
---

# UVM Portability Review

Use when a UVM environment must work across the project's supported simulators or remain reusable.

1. Confirm supported simulator/version matrix and compile options from project configuration.
2. Inspect nonstandard APIs, unsupported constructs, race-prone sampling, arbitrary delays, hierarchical DUT access, and build-order assumptions.
3. Separate standards portability concerns from known vendor limitations; cite observed compile evidence where available.
4. Recommend minimal changes and checks on each supported simulator where available.

Do not claim cross-vendor portability from a single simulator run.
