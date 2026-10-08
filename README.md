# RTL Dotfiles

Team-shared configuration for a local Pi + Herdr workstation connected to a remote VMware EDA Linux host. Clone this repository on each workstation and run the local installer. Remote configuration is synchronized over SSH when connecting.

## Layout

```text
local/
  .config/ghostty/     Optional Ghostty config for macOS Alt keys and SSH terminfo
  pi/agent/           Shared Pi instructions, subagents, skills, and prompts
  herdr/              Local Herdr pane shortcuts, including remote gwq selection
  ssh/                SSH config example (never replaces a teammate's SSH config)
remote/
  .config/            Remote XDG configs linked into ~/.config on VMware
    nvim/             Modular LazyVim config and RTL Telescope pickers
    gwq/              Shared remote Git worktree settings
    rtl-dotfiles/     Remote shell environment
  eda/                EDA helper tools and command conventions
  docs/               LSP and remote worktree setup notes
scripts/              Local and remote installers and rtl-* commands
config/setup.hjson.example  Hjson-compatible local/remote setup defaults
```

## Prerequisites

- Local Linux: Git, OpenSSH client, rsync, Herdr, Pi Coding Agent, and a running OpenAI-compatible model endpoint.
- VMware EDA Linux: SSH access, Bash, rsync, Git (with worktree support), Python 3, and Neovim 0.10 or newer. Install `gwq` on VMware to use remote worktree commands; installation instructions are in `remote/docs/gwq/README.md`. Slang Server and commercial EDA tools are detected; commercial tools are not installed by this repository.
- On macOS, the optional Ghostty config maps the left Option key to Alt so Herdr shortcuts work and enables Ghostty's SSH environment/terminfo integration. It does not set a theme, font, or appearance preferences. The VM must allow SSH from the workstation. Neovim's first LazyVim plugin bootstrap requires access to the configured Git remotes unless those plugins are already installed.

## New teammate setup

1. Clone this repository and enter it.
2. Run `./scripts/setup.sh`. The menu separates local workstation checks/install, remote VMware checks/install, combined setup, and check-only mode. You can also run `./scripts/setup.sh local`, `remote`, `all`, or `check` directly. See the [Chinese setup guide](docs/setup-guide.md) or run `./scripts/setup.sh --help` for SSH alias/IP and config details.
3. The wizard creates `~/.config/rtl-dotfiles/setup.hjson` from `config/setup.hjson.example`, asks for the SSH alias and remote paths, and generates the private `team.env` file consumed by existing commands. The file uses the JSON-compatible subset of Hjson so the setup reader needs only Python's standard library. It contains paths and host aliases, never credentials.
4. The local step checks Bash, Git, OpenSSH, rsync, and Python. On macOS/Linux it can offer to install missing base packages through Homebrew or the detected system package manager. It then runs the existing local installer; Ghostty remains optional. Pi and Herdr are detected and reported but use the team's approved installation method.
5. Add a host entry based on `local/ssh/config.example` to `~/.ssh/config`, then verify SSH access. The wizard never edits SSH config or stores passwords/keys. Configure the local model endpoint in `~/.pi/agent/models.json`; keep credentials in local secret storage.
6. The remote step checks SSH reachability, the RTL project path, Neovim, Slang Server, gwq, Verilator, and VCS. With confirmation, it calls `rtl-connect --sync-only` to sync and configure remote dotfiles. It does not install licensed EDA tools; use the VM administrator's approved setup for commercial tools and licensed environments.
7. Run `rtl-connect` to sync and open the remote project shell. Run `rtl-remote worktree list` to inspect remote worktrees. Create a branch with `rtl-remote worktree add --new feature/name`, then open it using `rtl-connect --worktree feature/name`. Herdr shortcut `prefix+Alt+W` opens the remote gwq selector.
8. In the project/worktree shell, run `nvim` and `rtl-eda-check`. Pi runs locally and uses the `rtl-remote` skill/commands for remote source and EDA work. Give each concurrent task or agent a separate remote worktree.

## Per-user settings

`~/.config/rtl-dotfiles/team.env` is shell syntax and is sourced by the scripts. Example:

```sh
RTL_SSH_HOST=eda-vmware
RTL_PROJECT_ROOT=/home/alice/work/rtl
# Optional remote repository/config installation location:
RTL_REMOTE_DOTFILES=/home/alice/.local/share/rtl-dotfiles
```

Do not put passwords, API tokens, license secrets, or private keys in this file. Use SSH keys and local secret storage.

## Pi workflow

Pi runs on the workstation, so its model connection, Skills, Subagents, and sessions stay local. `rtl-remote` uses the configured SSH host to read/write files, apply patches, or run commands on VMware. By default it targets `RTL_PROJECT_ROOT`; pass `--worktree NAME` to target a selected remote gwq worktree. File paths are confined to the selected checkout. Use `rtl-remote exec -- bash -lc '...'` only when a flow needs shell syntax; ordinary invocations pass executable and arguments directly.

Pi is a powerful local process and its extensions run with the user's permissions. Review shared extension code before enabling it. The included remote workflow uses the Pi built-in shell tool and a documented CLI rather than loading an opaque third-party extension. Pi's built-in session storage remains local and is not symlinked into this repository.

## Remote editor and EDA tools

The remote Neovim config in `remote/.config/nvim` bootstraps LazyVim and enables `slang_server` through nvim-lspconfig/Mason. It adds Telescope shortcuts `<leader>rF` for RTL sources and `<leader>rL` for EDA filelists (requires `ripgrep` on the VM). Use `:MasonInstall slang-server` if it is not installed, then check `:LspInfo`. The repository's EDA checker reports available tools and license-related environment variables without exposing their values. It does not install or activate licensed vendor software.

For team-specific RTL rules, add Skills under `local/pi/agent/skills/`; keep machine-specific settings outside the repository. The repository includes five MIT-licensed skills from [hdl-tools/hdl-rtl-skill](https://github.com/hdl-tools/hdl-rtl-skill): style guide, review signoff, golden templates, anti-patterns, and workflow. Their deterministic helper scripts are synchronized to the VMware host and are available remotely as `rtl-lint` and `rtl-cdc`; use them through `rtl-remote exec -- rtl-lint <relative-file>`. The upstream Claude Code hook is intentionally not installed: Pi uses these as shared instructions and a manual review flow, with no automatic blocking hook. See `local/pi/agent/skills/hdl-rtl-skill/UPSTREAM.md` for the pinned revision and license.
