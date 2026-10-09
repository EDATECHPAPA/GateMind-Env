---
name: rtl-eda-execution
description: Execute an explicitly requested project-configured EDA command remotely and produce a traceable run summary.
---

# Project EDA Execution

Use when the user explicitly asks to run an EDA task and the project documents the command. All EDA tools and RTL are on VMware; use `rtl-remote`.

1. Confirm task type, target/worktree, project run instructions, tool/version, source list, output location, and authorization. Prefer existing project scripts over hand-built commands.
2. Check the selected worktree status and output scope. Do not overwrite existing logs/results without authorization. Discover tool availability without exposing license secrets.
3. Show the exact command and run only the requested task. Do not chain unrelated lint, simulation, synthesis, formal, or coverage stages.
4. Preserve full logs and exit status. Classify compile/elaboration/runtime/assertion/formal/synthesis errors separately; quote actual messages and cite paths/lines. Distinguish warnings from errors and tool-specific nonzero status semantics.
5. Report tool/version, command, worktree/revision, exit status, log/output paths, metrics actually emitted, and evidence limitations. Do not change RTL to make a run pass unless separately requested.

Never install tools, load guessed environment scripts, select a vendor flow, or infer success from partial logs. No tool run occurs from a tool-detection result alone.
