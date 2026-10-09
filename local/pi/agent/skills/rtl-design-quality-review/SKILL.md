---
name: rtl-design-quality-review
description: Review RTL design quality for maintainability, consistency, and robustness beyond functional signoff checks.
---

# RTL Design Quality Review

Use for a focused maintainability and robustness review of RTL and its supporting design artifacts.

1. Establish the change scope, coding standard, module contract, and intended behavior.
2. Inspect clarity of state/data ownership, duplicated logic, implicit assumptions, reset consistency, error handling, parameter safety, and interface stability.
3. Report only actionable issues with locations, impact, and a minimal remedy. Separate functional defects from maintainability suggestions.
4. Avoid style-only churn and do not duplicate findings already recorded by lint, CDC, protocol, or signoff reviews.

This review does not establish functional correctness or replace project signoff.
