---
name: rtl-performance-verification
description: Plan or analyze cycle-based RTL latency, throughput, and stall measurements against approved project targets.
---

# RTL Performance Verification

Use when the project has explicit performance targets and a runnable verification setup. Functional correctness and STA/timing closure are separate concerns.

1. Locate the approved latency/throughput/stall requirements, measurement definitions, testbench or BFM baseline, and existing run command. Do not invent an acceptance threshold or baseline.
2. Confirm transaction correlation, reset/warm-up exclusion, workload, backpressure conditions, and sample count are defined well enough for reproducible comparison.
3. If asked to implement measurement, propose the exact harness/report files first. Use project conventions and existing simulator flow; run only when requested or required.
4. Analyze actual per-run values. Separate first-transaction latency from steady state, offered load from achieved throughput, and backpressure stalls from DUT bubbles. Explain aggregation and sample count.
5. Compare only against the approved target/baseline. Report PASS/FAIL only if the project defines the criterion; otherwise report measured values and deviation without inventing a verdict.

Do not claim performance from RTL inspection alone or confuse cycle throughput with STA frequency. Do not modify design RTL as part of measurement unless separately requested.
