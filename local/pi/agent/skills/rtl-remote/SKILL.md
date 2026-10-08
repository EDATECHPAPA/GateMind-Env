---
name: rtl-remote
description: Read or modify RTL/UVM files on the configured VMware host, use isolated remote Git worktrees, and run EDA commands there.
---

# Remote RTL workflow

Pi runs locally. RTL repositories, worktrees, Neovim, LSP, simulation, and EDA tools run on the VMware host. `RTL_PROJECT_ROOT` in `~/.config/rtl-dotfiles/team.env` is the main remote checkout.

## Worktree isolation

Use a separate remote Git worktree for each concurrent task or agent so edits do not share one checkout:

- `rtl-remote worktree list` — list remote worktrees for the configured repository.
- `rtl-remote worktree add --new BRANCH` — create a worktree and new branch.
- `rtl-remote worktree add --existing BRANCH` — create a worktree for an existing branch.
- `rtl-remote --worktree BRANCH status` — inspect a selected worktree.
- `rtl-remote --worktree BRANCH read -- path/from/worktree/root` — read within it.
- `rtl-remote --worktree BRANCH write -- path/from/worktree/root` — write within it.
- `rtl-remote --worktree BRANCH patch` — apply a unified diff within it.
- `rtl-remote --worktree BRANCH exec -- PROGRAM [ARGS...]` — run a command within it.
- `rtl-connect --worktree BRANCH` — open an SSH shell at the selected worktree.
- In Herdr, `prefix+Alt+W` opens the remote interactive gwq selector.

Do not let concurrent agents edit the main checkout or the same worktree. The path resolver verifies each selected worktree belongs to the configured RTL Git repository. Relative file paths are confined to the selected project/worktree.

## Standard remote operations

- Check the target with `rtl-remote status` before work.
- Read files with `rtl-remote read -- path/from/project/root`.
- Write a complete file from standard input with `rtl-remote write -- path/from/project/root`. Example: `cat generated.sv | rtl-remote write -- rtl/generated.sv`.
- Apply a unified diff from standard input with `rtl-remote patch`; the patch is applied with `git apply` in the remote project.
- Run remote tools with `rtl-remote exec -- verilator --lint-only ...`, `rtl-remote exec -- make sim`, or `rtl-remote exec -- bash -lc 'module load vcs && vcs ...'`.
- Run `rtl-remote eda-check` to discover installed tools. Do not assume a particular commercial simulator exists or expose license values.
- Report remote command status and log locations. Avoid broad globs, destructive cleanup, or vendor license changes without explicit user direction.
