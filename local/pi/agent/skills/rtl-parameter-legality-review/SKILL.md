---
name: rtl-parameter-legality-review
description: Audit RTL parameter and configuration combinations for defined, legal elaboration and behavior.
---

# RTL Parameter Legality Review

Use when reviewing parameterized modules, elaboration configurations, or a parameter legality matrix.

1. Find documented parameter ranges, defaults, dependencies, supported configurations, and elaboration commands.
2. Inspect width and signedness arithmetic, zero/one/maximum values, derived widths, array bounds, part-selects, generate branches, and mutually dependent options.
3. Check illegal combinations have an explicit diagnostic or are excluded by an authoritative contract. Do not guess supported ranges.
4. Use existing elaboration/lint evidence when available; propose boundary configurations that cover each branch and arithmetic edge.
5. Report concrete parameter values, source locations, consequences, and recommended checks. Keep edits separate unless explicitly requested.
