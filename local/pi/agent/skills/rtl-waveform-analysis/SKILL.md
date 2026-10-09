---
name: rtl-waveform-analysis
description: Analyze existing remote VCD/FST or project waveform artifacts to diagnose a simulation/formal failure using observed values and source-backed causal tracing.
---

# RTL Waveform Failure Analysis

Use this when a simulation/formal failure has an existing waveform or trace artifact. This is read-only diagnosis; it does not reproduce the failure or change RTL/testbench code.

When Pi Subagent support is available, delegate the forensic pass to `rtl-waveform-analyst`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read the failing test/assertion log, exact run configuration, waveform dump settings, approved contract, RTL hierarchy, and relevant testbench/scoreboard.
3. Locate the waveform and determine format, time units, dumped hierarchy/signals, and whether the trace includes enough context before failure. Discover available remote parsers/viewers rather than assuming one.
4. Establish the failure timestamp/cycle and expected/actual values from the log/checker. Preserve raw timestamp and derive cycle only against observed clock edges.
5. Trace backward from the failure through signals that drive the observed result. Record observed values and timestamps, expected behavior and its contract source, and the earliest mismatch supported by the capture.
6. Check reset, handshake/backpressure, transaction ordering, and multi-clock relationships as applicable. Simulation can show sampled digital behavior; it cannot prove analog metastability safety.
7. Map the divergence to RTL only after tracing hierarchy and source drivers. Label conclusions `CONFIRMED`, `LIKELY`, or `UNRESOLVED` according to evidence.
8. If the waveform is absent, truncated, or missing key signals, report exactly what needs to be captured. Do not launch a new run unless the user separately requests it.
9. Return a causal trace and evidence references. This analysis is not authorization to modify RTL.

## Guardrails

- Quote only signal values present in the waveform or log; do not estimate missing cycles.
- Do not infer a root cause from the final symptom alone.
- Distinguish reset-related X values from steady-state unknowns using the actual reset contract.
- Do not claim CDC closure or metastability proof from digital waveform inspection.
- Do not modify source, test, constraints, or waveform files.

## Completion report

Include worktree/run identity, waveform and log paths, format/time unit/scope, failure point, observed causal trace, earliest supported divergence, source location if verified, confidence and assumptions, and capture gaps.
