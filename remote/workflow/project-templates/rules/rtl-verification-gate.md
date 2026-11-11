---
paths:
  - "rtl/**/*.sv"
  - "rtl/**/*.svh"
  - "rtl/**/*.v"
  - "rtl/**/*.vh"
---

# Mandatory Verification After RTL Changes

**Passing lint does NOT equal functional correctness. Lint is necessary but not sufficient.**

## Required Steps (all 4 mandatory)

| Step | Description | Command |
|------|-------------|---------|
| 1. Modify | Change RTL code | — |
| 2. Lint | Pass lint | `verilator --lint-only -Wall` |
| 3. TB | Create/update testbench | `sim/{module}/tb_{module}.sv` |
| 4. Sim | Run simulation and PASS | cocotb or verilator |

**Anti-pattern**: `RTL modify → lint pass → "done"` — This is NOT done.
**Correct flow**: `RTL modify → lint pass → TB create/update → simulation PASS → "done"`

## Project Workflow Gate

Record checks through the project's configured workflow helper and finish with `/rtl-finish` (Pi) or `rtl-finish` (shell). Do not create marker files by hand to claim verification. The workflow tracks the source fingerprint and treats earlier evidence as stale after source changes.

This document is guidance. It does not block arbitrary shell commands or Pi session exit; verify the status report before handing off work.

<!-- rat-version: 0.7.7 -->
