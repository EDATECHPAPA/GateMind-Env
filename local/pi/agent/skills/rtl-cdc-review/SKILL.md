---
name: rtl-cdc-review
description: Perform a scoped clock-domain and reset-domain crossing review of remote RTL, with explicit crossing inventory, constraint checks, and evidence tiers.
---

# RTL CDC/RDC Review

Use this for a focused clock-domain or reset-domain review. It complements the full `rtl-review-signoff` checklist; it does not replace full RTL signoff.

When Pi Subagent support is available, delegate the scoped review to `rtl-cdc-reviewer`; otherwise follow this workflow directly.

## Workflow

1. Select the remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read the target RTL, related hierarchy, clock/reset definitions, microarchitecture and interface contracts, timing constraints, existing CDC/RDC waivers, and `rtl-review-signoff/references/checklist-reset-cdc.md` through `rtl-remote`.
3. Inventory all in-scope clocks and resets. For every crossing, report the source and destination domains, signal/bus, mechanism, and any associated constraint or waiver.
4. Review single-bit synchronization, pulse capture, multi-bit transfer methods, reconvergence, synchronizer attributes, reset assertion/release, reset-domain crossings, and exception constraints against the project contract.
5. If requested or project-required, call `rtl-remote exec -- rtl-cdc <relative-file>`. Report its exact availability/result and tool/version. Tool discovery alone is not a CDC analysis.
6. Label source inspection findings `[reasoning] UNVERIFIED`; only label findings with a tool name when that tool actually produced the evidence. Lint and simulation do not establish CDC closure.
7. Return `MANUAL_REVIEW_REQUIRED` if clock relationships, reset architecture, hierarchy, constraints, or tool setup are insufficient to support a conclusion.

## Guardrails

- Review only; do not modify RTL, constraints, or waivers.
- Do not invent clock relationships, reset behavior, synchronizer intent, or false paths.
- Do not claim CDC signoff from a clean syntax/lint result or from `rtl-cdc` reporting that a tool exists.
- Keep this scoped result separate from the overall RTL signoff decision.

## Completion report

Include the worktree, files examined, crossing inventory, reset-domain review, constraints/waivers, tool evidence and versions, unverified findings, missing inputs, and scoped decision.
