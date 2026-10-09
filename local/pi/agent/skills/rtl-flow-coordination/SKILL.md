---
name: rtl-flow-coordination
description: Turn an RTL project request into an evidence-based sequence of existing Pi skills, remote tasks, and human review points.
---

# RTL Flow Coordination

Use this to plan or track a multi-step RTL task across the existing project capabilities. This is a workflow guide, not a persistent autopilot runtime.

## Workflow

1. Clarify the requested outcome and identify project instructions, current remote worktree state, available artifacts, and applicable project-defined phase boundaries using `rtl-remote`.
2. Map the work to existing Pi skills and agents (for example spec analysis, architecture, microarchitecture, design, test planning, regression, review, and requirement traceability). Reuse existing capabilities; do not create duplicate plans or artifacts.
3. Present a dependency-ordered task plan with inputs, expected outputs, and review points. Mark unavailable inputs and tool dependencies. Keep formal/simulation/lint execution subject to the task request and project policy.
4. Carry out only authorized steps using the selected remote worktree. For parallel tasks, require separate remote Git worktrees and Pi-supported subagents; if runtime support is unavailable, execute sequentially or return the plan.
5. At each handoff, inspect produced artifacts and report evidence and unresolved issues. A stage-gate review informs the owner; it does not automatically approve continuation.
6. Track progress in the conversation. Write a project ledger only when explicitly requested, using the project's existing location and format.

## Guardrails

Do not assume a six-phase pipeline, Claude Task/Team APIs, plugin hooks, `.rat` state, retries, or cross-session resumability. Do not spawn agents, run checks, or change files beyond the user's authorization and available Pi runtime. Keep all RTL and project data on VMware through `rtl-remote`.
