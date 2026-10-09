---
name: rtl-worktree-block-worker
description: Execute one assigned RTL block task inside its dedicated remote worktree while preserving shared contracts.
---

# Remote Worktree Block Worker

Use when an agent has an explicit block scope and remote worktree assigned by Herdr.

1. Confirm worktree path, base revision, block requirements/microarchitecture, allowed files, and frozen interfaces.
2. Work only in the assigned remote worktree. Do not edit another block's files or shared contracts outside the task scope.
3. Implement the assigned work, inspect the diff, and run only agreed project checks.
4. Report commit/revision, changed paths, check evidence, unresolved issues, and any required shared-interface change request.

Do not merge branches or claim integration success; report back to the coordinator for review.
