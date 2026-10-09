---
name: rtl-clock-reset-review
description: Review clock and reset architecture against project-defined domains, sequencing, and implementation evidence.
---

# Clock and Reset Architecture Review

Use for clock/reset architecture or implementation reviews. This complements CDC review; it does not prove CDC safety or physical clock-tree closure.

1. Read project clock/reset requirements, interface and architecture docs, RTL, constraints, and existing reports using `rtl-remote`.
2. Inventory clock sources, generated clocks, dividers, muxes/gates, reset sources, synchronizers, and reset-release sequencing. Build source-to-domain maps only where evidence permits.
3. Compare declared frequencies/relationships and reset behavior against project documentation and SDC/XDC. Check generated-clock constraints, gating/mux assumptions, asynchronous reset deassertion, and per-domain reset release.
4. Separate direct observations from estimates. Do not invent PLL limits, skew budgets, jitter, gate-cell behavior, or timing margin. Refer CDC crossings to `rtl-cdc-review`.
5. Report evidence-backed issues, missing assumptions/constraints, and questions. Do not modify RTL, constraints, or reports unless separately requested; run tools only when requested.

Output: clock/reset inventory, domain/reset-release map, evidence and findings, missing specifications, and limitations. No PASS claim implies CTS/timing signoff.
