---
name: rtl-timing-constraints-review
description: Review project timing constraints and STA evidence for completeness and consistency with RTL clocks and interfaces.
---

# Timing Constraints Review

Use for SDC/XDC and existing STA report review. This is not a substitute for running STA or physical timing closure.

1. Identify the target design, approved clocks and operating modes, project timing requirements, active constraints, and existing STA reports. Read through `rtl-remote`.
2. Check that primary/generated clocks, periods/waveforms, clock relationships/groups, uncertainty/latency, I/O delays, and exceptions align with documented design intent and RTL clock topology.
3. For each false-path or multicycle exception, require a project-backed functional/timing rationale and matching setup/hold treatment. Flag broad or unverified exceptions; never add exceptions to make reports green.
4. Distinguish constraint syntax/coverage observations from measured timing. Report WNS/TNS only from actual reports and identify unconstrained endpoints if the report supplies that data.
5. Do not guess clock periods, I/O budgets, uncertainty, false paths, or timing targets. Do not edit constraints or run STA unless explicitly requested and an approved flow exists.

Output includes inspected files/tool evidence, clock and I/O constraint coverage, exceptions needing review, measured timing (if present), and unresolved design inputs.
