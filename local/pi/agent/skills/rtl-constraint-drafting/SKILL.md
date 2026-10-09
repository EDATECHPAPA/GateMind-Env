---
name: rtl-constraint-drafting
description: Draft SDC/XDC timing constraints only from approved clock, interface, and timing requirements, with every exception justified.
---

# Timing Constraint Drafting

Use when asked to create or update SDC/XDC. Constraints affect implementation and must not be inferred from RTL names alone.

1. Read approved timing/clock requirements, top-level RTL, clock/reset architecture, interface budgets, existing constraints, and project naming conventions through `rtl-remote`.
2. Inventory primary/generated clocks and documented relationships. Draft clock definitions only from sourced periods and generation ratios.
3. Add I/O delays only when source/capture clocks and external timing budgets are specified. Add false or multicycle exceptions only with explicit functional evidence and owner approval; cover setup and hold as the project flow requires.
4. Mark every unresolved value as TBD in a review draft rather than substituting a typical value. Do not use false paths or asynchronous groups to silence violations or infer CDC policy.
5. Before writing, present scope and destination for approval. Validate syntax only with the project-approved tool/script when requested. Report unvalidated constraints and required owner decisions.

No constraint file is signoff until reviewed in the configured STA flow. Never claim completeness based solely on enumerating RTL clocks.
