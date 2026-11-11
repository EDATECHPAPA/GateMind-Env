---
name: rtl-architecture
description: Convert approved remote RTL requirements into a block-level architecture with traceable responsibilities, interfaces, data flow, clock domains, memory assumptions, and design tradeoffs.
---

# RTL Block Architecture

Use this after requirements/spec analysis when a design needs block partitioning or architecture documentation. This skill complements `rtl-planner`: the planner maps a task into implementation steps, while this skill defines candidate hardware blocks and how data moves between them.

When Pi Subagent support is available, delegate the architecture proposal to `rtl-architect`; otherwise follow this workflow directly.

## Workflow

1. Confirm the configured remote project/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`. Do not make a local copy of the RTL project.
2. Read approved requirements and interface artifacts, especially `docs/phase-1-research/requirements.md`, `open-questions.md`, `coverage-matrix.md`, and `io-definition.md` when available. Existing project documents take precedence over these suggested names.
3. Read the project README/rules, current architecture docs, relevant top-level RTL, package order, and filelists using `rtl-remote`.
4. Carry unresolved questions and conflicts forward. Identify which architecture decisions depend on answers; do not close them by assumption.
5. Propose block boundaries based on function and requirements. For each block, define responsibility, inputs/outputs, clock and reset domain, memory role, and requirement IDs covered.
6. Describe external and inter-block interfaces with direction, width, protocol, and known latency/throughput constraints. Mark unavailable values `unspecified` or `TBD` with the missing source noted.
7. Identify CDC crossings and state the boundary that needs synchronization. Do not prescribe a detailed synchronizer implementation unless asked for microarchitecture.
8. Compare feasible partition options and recommend one with explicit tradeoffs. Use qualitative tradeoffs if project technology, PPA, or memory data is missing; do not invent gate counts, clock rates, or memory latency defaults.
9. Include a Mermaid block/data-flow diagram, an interface/path table, and a requirement-to-block coverage table.
   Treat the reviewed architecture/interface document as the structural source of truth for downstream module contracts. For each boundary, record both endpoint ports, direction, width, protocol, and known timing; track parameter propagation where it affects multiple blocks. A change to a shared boundary must trigger review of both endpoint contracts and affected integration artifacts, not just the edited table row.
10. Follow the remote project's existing docs convention. If none exists and the user accepts the phase layout, propose:
    - `docs/phase-2-architecture/architecture.md`
    - `docs/phase-2-architecture/requirement-traceability.md`
11. State the proposed output paths before writing. After authorization, create/update only those remote architecture documents through `rtl-remote write -- RELPATH`.
12. On an architecture revision, compare the affected block and interface set against downstream requirements and integration skeletons. Preserve hand-authored functional sections and integration edits; identify stale artifacts and propose targeted updates instead of regenerating or overwriting them wholesale.

## Guardrails

- Do not edit RTL, UVM, filelists, constraints, or the original specification.
- Do not invent PPA numbers, memory latencies, bandwidth limits, clock frequencies, or resolved requirements.
- Do not make cycle-level decisions such as exact FSM states, arbitration timing, or pipeline register placement; those belong to microarchitecture.
- Treat every proposed partition and tradeoff as a reviewable design proposal, not signoff.

## Completion report

List the worktree and source artifacts reviewed, the recommended partition, alternative considered, requirements covered, unresolved dependencies, and proposed/written artifact paths. State what needs human architecture review before microarchitecture or RTL implementation.
