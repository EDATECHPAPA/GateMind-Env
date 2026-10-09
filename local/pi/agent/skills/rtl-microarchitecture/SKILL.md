---
name: rtl-microarchitecture
description: Translate approved RTL block architecture into cycle-accurate microarchitecture specifications for remote RTL implementation, including FSMs, pipelines, interfaces, widths, reset, hazards, and traceability.
---

# RTL Microarchitecture

Use this after the block architecture has been reviewed and accepted, before writing RTL. It complements `rtl-architecture`: architecture sets block boundaries and data flow; microarchitecture defines cycle-level behavior that RTL can implement.

When Pi Subagent support is available, delegate the specification pass to `rtl-microarchitect`; otherwise follow this workflow directly.

## Workflow

1. Confirm the configured remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read approved architecture, requirements and open questions, interface/timing documents, relevant project instructions, existing RTL, UVM assumptions, and filelists through `rtl-remote`.
3. Resolve no unresolved requirement by assumption. Identify which open items block externally visible behavior, interface, timing, or reset decisions and ask the user for direction.
4. For each architecture block, decide whether submodule decomposition is needed. State each module's purpose, dependencies, clocks/resets, inputs/outputs, and requirement IDs.
5. Specify external and internal signal interfaces exactly: names, widths, signedness, protocol, direction, sampling/driving edge, reset values, and ownership. Preserve any established project convention.
6. Specify cycle behavior:
   - FSM state and transition tables, outputs, reset state, and Mermaid state diagrams.
   - Pipeline stages, register cut points, valid/ready behavior, stalls, flushes, forwarding, and cycle latency.
   - Datapath operator widths, signedness, overflow, truncation, rounding, and saturation.
   - Storage/register maps only when required by the architecture/spec and supported by project evidence.
7. Tie every latency and throughput claim to a stated requirement, clock, or architecture constraint. Do not assume a default memory delay, storage macro, or FSM encoding.
8. Identify structural and data hazards (RAW/WAR/WAW where relevant) and specify resolution or mark the choice open. Explain any latency/throughput impact.
9. Produce requirement-to-module/section traceability and list uncovered requirements. Check consistency with the accepted block architecture and interface documents.
10. Follow the remote project documentation layout. If no layout exists and the user accepts the phase convention, propose one markdown file per architecture block under `docs/phase-3-uarch/`, plus `req-uarch-traceability.md`.
11. Present proposed paths before writing. After authorization, write only microarchitecture documents through `rtl-remote write -- RELPATH`.

## Optional UVM BFM work

For a separate request to build or update a UVM driver/monitor, use `rtl-uvm-bfm` and the `rtl-uvm-bfm-designer` agent. Do not generate a BFM automatically as a side effect of microarchitecture documentation.

## Guardrails

- Do not edit RTL, UVM source, constraints, or filelists during microarchitecture specification.
- Do not silently select one-hot FSMs, SRAM/register thresholds, fixed DDR latency, or other generic technology assumptions.
- Do not use the microarchitecture spec to change accepted block architecture. Escalate a contradiction back to architecture review.
- Treat the output as an implementation contract requiring design review, not verification signoff.

## Completion report

List the worktree and source documents reviewed, block documents and traceability paths, specified cycle/width/interface behavior, open decisions, uncovered requirements, and what needs review before implementation.
