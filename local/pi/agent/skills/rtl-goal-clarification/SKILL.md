---
name: rtl-goal-clarification
description: Turn an early RTL project idea into a concise, user-confirmed goal covering behavior, targets, scope, and verification.
---

# RTL Goal Clarification

Use before detailed specification when the project goal is vague. This is an interview and handoff aid, not requirements authority.

1. Briefly inspect project context and existing goal/spec artifacts through `rtl-remote`. Do not disclose or edit unrelated files.
2. Identify uncertainties in four areas: intended function and use cases; measurable PPA/interface targets; included/excluded scope; and expected verification/evidence.
3. Ask one focused question at a time, starting with the uncertainty that most affects architecture or acceptance. Reuse prior answers and avoid asking for values already documented.
4. Record explicit decisions, undecided items, and assumptions separately. Never invent frequencies, area/power budgets, interface behavior, or coverage targets.
5. Summarize the proposed goal for user correction. Write a goal brief only when explicitly requested and to an agreed project path; unresolved items remain marked open.

No numeric ambiguity score or round limit is imposed. Hand off a confirmed brief to `rtl-spec-analyst` for formal requirement extraction.
