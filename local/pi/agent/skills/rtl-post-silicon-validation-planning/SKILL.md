---
name: rtl-post-silicon-validation-planning
description: Convert chip requirements and architecture into a post-silicon validation plan with observable tests, measurements, and dependencies.
---

# Post-Silicon Validation Planning

Use when planning bench or silicon validation. This creates a plan only; it does not control hardware or prescribe unsafe electrical stress procedures.

1. Read product requirements, operating modes, interfaces, observability/debug strategy, safety limits, and existing validation docs through `rtl-remote`.
2. Map each validation objective to a measurable stimulus, observable response/telemetry, setup, expected result, and traceable requirement. Include boot/reset, interface, performance, power, stress, and recovery cases only when in project scope.
3. Identify needed board, firmware, lab equipment, calibration, access, environmental conditions, and dependencies. Use the project's approved limits and procedures; leave unknown limits open for owner/lab confirmation.
4. Define data capture, repeatability, pass/fail criteria, failure triage, and artifact retention. Distinguish simulation/formal evidence from silicon measurements.
5. Present a reviewable plan. Write to the agreed path only when requested. Do not operate hardware, invent voltage/temperature limits, or claim silicon qualification.
