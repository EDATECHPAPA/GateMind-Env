---
name: rtl-refactoring
description: Perform a narrow, behavior-preserving RTL refactor with project-specific scope, interface checks, and honestly reported validation evidence.
---

# RTL Behavior-Preserving Refactor

Use this when the request explicitly asks to refactor or restructure existing RTL without changing behavior. For functional changes use `rtl-design`; for code review only use `rtl-review-signoff`.

When Pi Subagent support is available, delegate implementation to `rtl-refactorer`; otherwise follow this workflow.

## Workflow

1. Confirm the remote checkout/worktree and exact refactor goal. Read project instructions, full target files, callers/instances/filelists, relevant requirements/interfaces, style guide, and applicable golden templates.
2. Record pre-existing worktree changes and establish available baseline behavior evidence. Preserve unrelated changes.
3. List the intended structural edits and files. Treat changes to outputs, cycle latency, reset semantics, handshake, parameter legality, hierarchy connections, or protocol as functional changes and stop for re-scope.
4. Present the plan before editing. After authorization, make the smallest coherent refactor, one structural change at a time.
5. Reinspect all affected instantiations, package/filelist order, parameters, generate branches, and reset/clock usage.
6. Run no tests by default. If requested or required by the task, use existing project lint/simulation/equivalence commands and record exact command, tool/version, configuration, result, and logs.
7. Review the final diff and distinguish evidence: lint proves only its reported checks; simulation covers executed tests; formal equivalence applies only when the configured proof completed successfully.

## Guardrails

- Do not introduce behavior changes as incidental cleanup.
- Do not do unrelated renaming/reformatting or modify constraints and testbench code unless included in the approved scope.
- Do not claim equivalence without a completed applicable equivalence check.
- If the contract or baseline is too weak to define preservation, report the ambiguity before editing.

## Completion report

List worktree, scope, files changed, preserved contracts/interfaces, checks actually run and evidence limits, and any behavioral difference or open question.
