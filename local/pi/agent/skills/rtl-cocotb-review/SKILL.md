---
name: rtl-cocotb-review
description: Review cocotb test code and runner configuration when the project uses cocotb.
---

# cocotb Testbench Review

Use only for projects that actually use cocotb. For UVM, use `rtl-uvm-review`; for other frameworks, follow their project conventions.

1. Inspect cocotb version, simulator, tests, shared helpers, runner/Makefile, interface contract, and relevant logs via `rtl-remote`.
2. Review test isolation/reset, async coroutine use, trigger and simulator phase ordering, signal read/write timing, scoreboard latency, transaction correlation, self-checking assertions, deterministic seeds, and meaningful boundary/stress stimuli.
3. Check DUT signal handles, parameter/configuration coverage, BFM protocol assumptions, and runner configuration against the actual RTL and project docs. Apply the project's cocotb version, not an assumed latest API.
4. Cite test file and line. Distinguish demonstrated failure from race risk or maintainability concern. Do not claim a race solely from a pattern without checking simulator phases and project context.
5. Do not edit tests or run simulations unless requested. Report unreviewed helpers/configuration and what evidence would resolve uncertainty.
