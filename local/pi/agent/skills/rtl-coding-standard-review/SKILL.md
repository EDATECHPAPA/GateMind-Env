---
name: rtl-coding-standard-review
description: Check RTL changes against the repository's documented SystemVerilog style and language conventions.
---

# RTL Coding Standard Review

Use for a narrow, source-grounded coding convention review.

1. Locate the repository's documented RTL style and language-version rules.
2. Review changed code for violations that affect consistency, portability, or tool interpretation (declarations, sizing, signedness, always blocks, reset idioms, latches, and naming where specified).
3. Report exact locations and the applicable rule. Separate objective violations from optional preferences.
4. Do not invent a house style, reformat unrelated code, or duplicate tool diagnostics without adding context.

This review does not establish functional correctness or replace lint/signoff.
