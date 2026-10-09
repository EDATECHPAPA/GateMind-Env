---
name: rtl-worktree-parallel-planning
description: Partition independent RTL block work into remote Git worktrees with explicit interface and merge contracts.
---

# RTL Worktree Parallel Planning

Use when Herdr will coordinate multiple Pi tasks on a multi-block RTL change.

1. Confirm approved requirements, block dependency graph, shared interfaces, base revision, and the remote project/worktree location.
2. Separate work only where files and contracts can be owned independently. Give each task a bounded scope, inputs, outputs, acceptance checks, and owner.
3. Keep shared packages/interfaces read-only unless a separately approved contract-change task exists. Avoid assigning overlapping files.
4. Propose a dependency-aware integration order and project-native checks after each merge.
5. Present the plan for the user/Herdr to dispatch. Do not create worktrees or launch agents unless explicitly requested.

All RTL and worktrees remain on VMware. The workstation is the control plane only.
