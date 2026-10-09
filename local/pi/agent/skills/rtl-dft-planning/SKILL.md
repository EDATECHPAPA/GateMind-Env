---
name: rtl-dft-planning
description: Develop a project-specific DFT readiness and planning note for scan, memory test, test modes, and production test requirements.
---

# RTL DFT Planning

Use when a project requires DFT architecture or a readiness plan. This complements the DFT review checklist; it does not replace ATPG, scan insertion, MBIST implementation, or manufacturing test signoff.

1. Establish the product test strategy, applicable standards, process/vendor flow, fault coverage goals, memory inventory, and existing DFT requirements. Do not assume JTAG, scan, BIST, area overhead, or target coverage.
2. Inventory state, memories, clocks/resets, gated/generated clocks, test-mode controls, and relevant existing DFT reports through `rtl-remote`.
3. Identify design risks and decisions for scan access/controllability, reset and clock behavior in test mode, memory test, boundary scan/JTAG (if required), test points, and test access. Separate observations from proposed architecture.
4. Estimate chain counts/test time or coverage only when the required synthesized counts, pattern assumptions, and project targets exist. Label calculations and unknowns; otherwise identify what the DFT/physical team must provide.
5. Produce a requirements and decision checklist for the responsible DFT owner. Do not modify RTL, insert scan/BIST logic, select vendor commands, or claim manufacturability.

Output: authoritative inputs, DFT readiness findings, project decisions, owner actions, and evidence needed for signoff.
