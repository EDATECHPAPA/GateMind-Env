---
name: rtl-review-improvement-planning
description: Synthesize existing RTL review findings into a traceable, prioritized improvement plan.
---

# RTL Review Improvement Planning

Use after one or more code, design, verification, or synthesis reviews have produced findings. This skill prioritizes evidence already gathered; it does not repeat signoff or change source files.

1. Identify the requested scope and read the relevant review reports and referenced evidence through `rtl-remote`.
2. Deduplicate findings only when they refer to the same underlying issue; preserve separate evidence and source reviewers. Do not convert recommendations or open questions into confirmed defects.
3. For each item, record source finding, affected module/artifact, impact, effort drivers, dependencies, and confidence. Use project severity and risk policy when available; otherwise state qualitative rationale rather than forcing numeric scores.
4. Group into actionable next steps (for example, immediate defect fixes, targeted verification, architecture decisions, documentation, deferred investigation). Do not prioritize a low-confidence assumption over a confirmed blocker without explaining why.
5. Present an ordered plan with owner decisions, expected evidence of closure, and dependencies. Save a roadmap only when requested, preserving the project's existing report format.

Do not modify RTL, tests, constraints, or review reports. Do not claim all reviews were read if files were missing, and do not declare signoff based on prioritization.
