---
name: rtl-module-documentation
description: Generate or refresh source-grounded Markdown documentation for remote RTL modules without modifying design files or inventing behavior and PPA data.
---

# RTL Module Documentation

Use this when a module needs documentation, its port/parameter/hierarchy tables are stale, or a documentation pass is requested. Architecture and microarchitecture specification remain separate upstream design artifacts; this skill describes implementation evidence.

When Pi Subagent support is available, delegate the documentation pass to `rtl-module-documenter`; otherwise follow the workflow below.

## Workflow

1. Select the remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Inspect project documentation conventions and existing module docs. Update the established location; if none exists, propose `docs/rtl/<module>.md`.
3. Read the target RTL in full. Read instantiated child modules, relevant approved requirements/architecture/microarchitecture docs, filelists, and synthesis reports where needed.
4. Build source-grounded tables for ports (exact direction, name, declared width/type), parameters (name, type, default), direct instances, and clocks/resets. Check every table entry against declarations.
5. Describe the functional role and behavior from code, and cite relevant source paths/lines. Label implementation observations separately from spec intent. Record mismatches as open issues.
6. Add FSM state/transition information only when identifiable from the implementation; mark inferred interpretation and avoid imposing an encoding or diagram where the evidence is ambiguous.
7. Add synthesis/PPA summary only from matching existing reports. State tool/version, target library/corner, run stage, constraints, units, and report location. Omit metrics when unavailable.
8. Present proposed paths and scope before writing. After authorization, write only agreed Markdown through `rtl-remote`.
9. Re-read the document against source and reports. Report paths, sources, contract/implementation discrepancies, and any unresolved facts.

## Guardrails

- No RTL, testbench, constraint, or synthesis-output edits.
- No guessed widths, timing, behavior, FSM transitions, reset semantics, or PPA numbers.
- Do not duplicate existing module documentation or present intent as implemented behavior.
- If source parsing or required context is incomplete, state the gap rather than filling it by convention.

## Completion report

List the remote worktree, module and source artifacts read, documentation path, extracted tables/behavior sections, report provenance, discrepancies, and missing evidence.
