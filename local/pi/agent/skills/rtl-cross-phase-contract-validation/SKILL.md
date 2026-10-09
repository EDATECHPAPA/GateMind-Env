---
name: rtl-cross-phase-contract-validation
description: Validate that approved requirements, architecture, microarchitecture, RTL, and verification artifacts agree at handoffs.
---

# RTL Cross-Phase Contract Validation

Use at design handoffs or after changes that may affect downstream artifacts.

1. Identify current authoritative revisions for requirements, architecture, microarchitecture, RTL, and verification plan/results.
2. Trace interface widths/types, reset/clock assumptions, latency/throughput, memory implementation constraints, and requirement coverage only where documented.
3. Compare claims to actual artifacts. Label missing evidence separately from concrete mismatch; do not infer intent from file naming or heuristic thresholds.
4. Produce a discrepancy table with source locations, affected handoff, severity rationale, and owner decision/action.

This is a cross-artifact consistency audit, not an automatic gate or substitute for phase-specific technical reviews.
