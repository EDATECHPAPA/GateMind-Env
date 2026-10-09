---
name: rtl-spec-analysis
description: Turn remote RTL/UVM specifications into traceable requirements, interface and timing inventories, coverage maps, and explicit open questions before architecture or implementation.
---

# RTL Specification Analysis

Use this workflow before architecture or RTL work when a task depends on a written specification. Pi runs on the workstation, while specs and project files remain on VMware. Use `rtl-remote` for project access and keep generated analysis artifacts in the remote checkout.

When Pi Subagent support is available, delegate the extraction pass to `rtl-spec-analyst`; otherwise perform the same steps directly.

## Workflow

1. Confirm the target checkout with `rtl-remote status`, or `rtl-remote --worktree NAME status` for an isolated branch. Read the project README, local agent rules, existing documentation conventions, and relevant filelists before deciding where outputs belong.
2. Locate and read the complete specification. Read source files with `rtl-remote read -- PATH`. For PDF/Office inputs, use an installed remote text extractor and retain page references. If the remote host cannot extract the document, ask for an accessible text version or report the limitation.
3. Extract requirements and link each to a source location:
   - `REQ-F-NNN`: functional behavior
   - `REQ-I-NNN`: interface, signal, width, protocol, or reset behavior
   - `REQ-P-NNN`: performance, latency, throughput, or resource targets
   - `OPEN-NNN`: unresolved requirement or design choice
4. For each requirement, record the source path and section/page/line, a clear statement, and measurable acceptance criteria if the specification provides enough information. Separate explicit facts from assumptions. Mark missing numbers as unspecified; never invent them.
5. Inventory ports, widths, protocol roles, clock domains, reset polarity/behavior, CDC crossings, latency, throughput, and error/recovery behavior that are present in the source.
6. Record ambiguous statements, contradictions, and choices requiring user approval. Give each issue an ID, cite its evidence, explain its impact, and list plausible interpretations without selecting one on the user's behalf.
7. Build a coverage map from source sections to requirement IDs. Re-read the source and flag features that do not map to a requirement.
8. Follow the project's existing docs structure. If the user/project accepts the phase layout, put outputs under `docs/phase-1-research/`, for example:
   - `requirements.md` — traceable functional/interface/performance requirements
   - `open-questions.md` — ambiguities, conflicts, and decisions needed
   - `coverage-matrix.md` — source section to requirement mapping
   - `io-definition.md` — interface inventory when the design has interfaces
9. Tell the user the proposed remote artifact paths before creating new documents. Write approved artifacts with `rtl-remote write -- RELPATH`; use a selected worktree for concurrent work.

## Guardrails

- Never edit the original specification, RTL, testbench, filelists, or constraints during this analysis.
- Do not claim a requirement is settled unless the source or user makes it explicit.
- Do not produce machine-readable JSON against an unagreed schema. If downstream tools require JSON, agree on the schema first and validate it on the remote host.
- Do not run simulation, lint, synthesis, or other EDA checks as part of requirements extraction.

## Completion report

Summarize the spec and worktree reviewed, remote documents created, requirement totals by category, open questions, conflicts, and any coverage/extraction limits. State clearly that the output is requirements analysis, not design approval or verification signoff.
