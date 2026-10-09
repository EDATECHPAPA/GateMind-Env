# EDA tool policy

Use the tools already installed and licensed on the VMware host. `rtl-eda-check` reports common open-source and commercial executable names, environment module availability, and whether common license variables are set; it never prints their values.

Run existing project scripts/filelists for VCS, Xcelium, Questa, Verilator, or other available tools. This repository does not install proprietary tools, modify license settings, or assume a vendor/version.


## Shared RTL checks

The dotfiles installer places upstream `rtl-lint` and `rtl-cdc` in `~/.local/bin`.
From the local Pi workstation, run them against a file relative to
`RTL_PROJECT_ROOT`:

```sh
rtl-remote exec -- rtl-lint rtl/top.sv
rtl-remote exec -- rtl-cdc rtl/top.sv
```

`rtl-lint` runs `slang` when available. If only VCS is found, it reports that
VCS is present but does not run it because this repository has no verified VCS
lint command or severity mapping. If neither is available, it reports
`TOOL=none`. `rtl-cdc` only discovers an installed CDC tool and describes the
evidence limits; it does not guess a vendor-specific run script. The upstream
Claude Code hook is not installed by this Pi environment.

The remote user configurations live under `remote/.config/`; `install-remote.sh` links them into the EDA user's `~/.config` directory. LSP setup notes are in `remote/docs/lsp/`.


`gwq` runs on this VMware host because the RTL repositories and Git worktrees live here. Install it using the team's approved software source; see `remote/docs/gwq/README.md`. The dotfiles provide its shared settings and a local SSH selector, but do not download or install the gwq executable.
