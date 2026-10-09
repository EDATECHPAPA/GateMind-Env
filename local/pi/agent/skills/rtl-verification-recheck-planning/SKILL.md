---
name: rtl-verification-recheck-planning
description: Select the appropriate project checks after an RTL, interface, constraint, or verification change.
---

# RTL Verification Recheck Planning

Use after a change to determine what evidence needs refreshing.

1. Classify the actual change: style-only, logic, interface/clock-reset, constraint/configuration, or test-only.
2. Map affected risks to checks available in the project (lint, elaboration, simulation/regression, CDC, formal/equivalence, synthesis/STA).
3. Use the project's documented policy and tool commands. Do not prescribe checks that are unavailable or claim completion before they run.
4. Record required versus optional checks, dependencies, stale artifacts, and the evidence needed for closure.

Do not import fixed simulator seeds, vendor flags, retry limits, or universal pass thresholds.
