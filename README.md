# RTL Dotfiles

Team-shared configuration for a local Pi + Herdr workstation connected to a remote VMware EDA Linux host. Clone this repository on each workstation and run the local installer. Remote configuration is synchronized over SSH when connecting.

## Layout

```text
local/
  .config/ghostty/     Selectable team and Typecraft Ghostty profiles
  pi/agent/           Shared Pi instructions, subagents, skills, and prompts
  herdr/              Local Herdr pane shortcuts, including remote gwq selection
  ssh/                SSH config example (never replaces a teammate's SSH config)
remote/
  .config/            Remote XDG configs linked into ~/.config on VMware
    nvim/             Typecraft-style Neovim config with RTL and Slang support
    gwq/              Shared remote Git worktree settings
    rtl-dotfiles/     Remote shell environment
  eda/                EDA helper tools and command conventions
  docs/               LSP and remote worktree setup notes
scripts/              Local and remote installers and rtl-* commands
config/setup.hjson.example  Hjson-compatible local/remote setup defaults
```

## Prerequisites

- Local Linux: Git, OpenSSH client, rsync, Herdr, Pi Coding Agent, and a running OpenAI-compatible model endpoint.
- VMware EDA Linux: SSH access, Bash, rsync, Git (with worktree support), Python 3, and Neovim 0.11.2 or newer for the current LazyVim configuration. Install `gwq` on VMware to use remote worktree commands; installation instructions are in `remote/docs/gwq/README.md`. Install `tmux` to use detached long-running jobs with `rtl-job`. Slang Server and commercial EDA tools are detected; commercial tools are not installed by this repository.
- Ghostty setup offers `none`, `team`, or `typecraft` profiles. The Typecraft profile includes Catppuccin Mocha, 14 point font size, titlebar and scroll preferences, and the team's SSH integrations. The VM must allow SSH from the workstation. The remote Neovim configuration follows Typecraft's layout and needs its plugin cache prepared before first use on an offline VM.

## New teammate setup

1. Clone this repository and enter it.
2. Run `./scripts/setup.sh`. The menu separates local workstation checks/install, remote VMware checks/install, combined setup, and check-only mode. You can also run `./scripts/setup.sh local`, `remote`, `all`, or `check` directly. See the [Chinese setup guide](docs/setup-guide.md) or run `./scripts/setup.sh --help` for SSH alias/IP and config details.
3. The wizard creates `~/.config/rtl-dotfiles/setup.hjson` from `config/setup.hjson.example`, asks for the SSH alias and remote paths, and generates the private `team.env` file consumed by existing commands. The file uses the JSON-compatible subset of Hjson so the setup reader needs only Python's standard library. It contains paths and host aliases, never credentials.
4. The local step checks Bash, Git, OpenSSH, rsync, and Python. On macOS/Linux it can offer to install missing base packages through Homebrew or the detected system package manager. It asks which Ghostty profile to use (`none`, `team`, or `typecraft`) and links the selected profile. Pi and Herdr are detected and reported but use the team's approved installation method.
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

For the end-to-end task, skill, phase, and EDA evidence flow, see the [Pi RTL workflow guide](docs/pi-rtl-workflow.md). Its node tests run with `python3 -m unittest discover -s tests -v`.

Pi runs on the workstation, so its model connection, Skills, Subagents, and sessions stay local. `rtl-remote` uses the configured SSH host to read/write files, apply patches, or run commands on VMware. By default it targets `RTL_PROJECT_ROOT`; pass `--worktree NAME` to target a selected remote gwq worktree. File paths are confined to the selected checkout. Use `rtl-remote exec -- bash -lc '...'` only when a flow needs shell syntax; ordinary invocations pass executable and arguments directly. Use `rtl-job start --kind simulation -- PROGRAM [ARGS...]` for detached VMware checks that should count as workflow evidence; the runner registers the job's exit code and source stability on completion. Omit `--kind` for other long-running commands. Manage jobs with `rtl-job status`, `rtl-job log JOB_ID`, `rtl-job attach JOB_ID`, and `rtl-job stop JOB_ID`.

Pi is a powerful local process and its extensions run with the user's permissions. Review shared extension code before enabling it. The reviewed, team-owned RTL Hook extension runs locally and calls the documented remote workflow CLI over SSH. Pi's built-in session storage remains local and is not symlinked into this repository.

For upstream agent/skill evaluation and the incremental Pi adaptation, see [RTL Agent Team migration plan](docs/rtl-agent-team-migration.md). The imported workflows now include [RTL specification analysis](local/pi/agent/skills/rtl-spec-analysis/SKILL.md), [RTL block architecture](local/pi/agent/skills/rtl-architecture/SKILL.md), optional [reference-model](local/pi/agent/skills/rtl-reference-model/SKILL.md) and [UVM BFM](local/pi/agent/skills/rtl-uvm-bfm/SKILL.md) workflows, [UVM regression](local/pi/agent/skills/rtl-uvm-regression/SKILL.md), [verification planning](local/pi/agent/skills/rtl-test-planning/SKILL.md), [coverage analysis](local/pi/agent/skills/rtl-coverage-analysis/SKILL.md), [waveform failure analysis](local/pi/agent/skills/rtl-waveform-analysis/SKILL.md), [formal result review](local/pi/agent/skills/rtl-formal-review/SKILL.md), [equivalence check review](local/pi/agent/skills/rtl-equivalence-check/SKILL.md), [IP-XACT packaging](local/pi/agent/skills/rtl-ipxact-packaging/SKILL.md), [bug reproduction](local/pi/agent/skills/rtl-bug-reproduction/SKILL.md), [behavior-preserving refactoring](local/pi/agent/skills/rtl-refactoring/SKILL.md), [requirement traceability](local/pi/agent/skills/rtl-requirement-traceability/SKILL.md), [stage handoff review](local/pi/agent/skills/rtl-stage-gate-review/SKILL.md), [RTL flow coordination](local/pi/agent/skills/rtl-flow-coordination/SKILL.md), [microarchitecture specification](local/pi/agent/skills/rtl-microarchitecture/SKILL.md), [module documentation](local/pi/agent/skills/rtl-module-documentation/SKILL.md), focused [CDC/RDC review](local/pi/agent/skills/rtl-cdc-review/SKILL.md), [protocol review](local/pi/agent/skills/rtl-protocol-review/SKILL.md), [UVM testbench review](local/pi/agent/skills/rtl-uvm-review/SKILL.md), [SVA property development](local/pi/agent/skills/rtl-sva/SKILL.md), and [synthesis report review](local/pi/agent/skills/rtl-synthesis-review/SKILL.md).

## Remote editor and EDA tools

The remote Neovim config in `remote/.config/nvim` follows Typecraft's layout, enables `slang_server` through nvim-lspconfig, and adds Telescope shortcuts `<leader>rF` for RTL sources and `<leader>rL` for EDA filelists (requires `ripgrep` on the VM). Check `:LspInfo` for the Slang client. The repository's EDA checker reports available tools and license-related environment variables without exposing their values. It does not install or activate licensed vendor software.

For team-specific RTL rules, add Skills under `local/pi/agent/skills/`; keep machine-specific settings outside the repository. The repository includes five MIT-licensed skills from [hdl-tools/hdl-rtl-skill](https://github.com/hdl-tools/hdl-rtl-skill): style guide, review signoff, golden templates, anti-patterns, and workflow. Their deterministic helper scripts are synchronized to the VMware host and are available remotely as `rtl-lint` and `rtl-cdc`; use them through `rtl-remote exec -- rtl-lint <relative-file>`. The upstream Claude Code hook is intentionally not installed: Pi uses these as shared instructions and a manual review flow, with no automatic blocking hook. See `local/pi/agent/skills/hdl-rtl-skill/UPSTREAM.md` for the pinned revision and license.

Additional RTL workflows now include [clock/reset architecture review](local/pi/agent/skills/rtl-clock-reset-review/SKILL.md), [timing-constraint review](local/pi/agent/skills/rtl-timing-constraints-review/SKILL.md), [top-level integration review](local/pi/agent/skills/rtl-integration-review/SKILL.md), and [performance verification](local/pi/agent/skills/rtl-performance-verification/SKILL.md). Matching read-only Pi Subagents are in `local/pi/agent/agents/`.

The upstream [`rtl-skills`](https://github.com/phamcuong21478/rtl-skills) review added project-neutral [testbench scaffolding](local/pi/agent/skills/rtl-testbench-scaffolding/SKILL.md), testcase catalog guidance, regression evidence freshness checks, and architecture change-impact guidance. These adapt the useful `vtestgen`/`vtestrun`/`varch` patterns without assuming Vivado, a CPU bus, or the upstream Verilog/reset conventions. See the skill's `UPSTREAM.md` for source revision and license.

The latest review batch adds [hardware security review](local/pi/agent/skills/rtl-hardware-security-review/SKILL.md), [power analysis](local/pi/agent/skills/rtl-power-analysis/SKILL.md), and [regression triage](local/pi/agent/skills/rtl-regression-triage/SKILL.md). DFT checks remain in the existing [backend signoff checklist](local/pi/agent/skills/rtl-review-signoff/references/checklist-backend.md).

Verification and implementation support also includes [reference-model review](local/pi/agent/skills/rtl-reference-model-review/SKILL.md), [functional RTL verification](local/pi/agent/skills/rtl-functional-verification/SKILL.md), and [SDC/XDC constraint drafting](local/pi/agent/skills/rtl-constraint-drafting/SKILL.md), with matching Pi Subagents under `local/pi/agent/agents/`.

For early architecture decisions and follow-up planning, use [RTL design space exploration](local/pi/agent/skills/rtl-design-space-exploration/SKILL.md) and [review improvement planning](local/pi/agent/skills/rtl-review-improvement-planning/SKILL.md).

Additional specialist workflows cover [DFT planning](local/pi/agent/skills/rtl-dft-planning/SKILL.md), [cross-layer design review](local/pi/agent/skills/rtl-cross-layer-design-review/SKILL.md), and optional [cocotb testbench review](local/pi/agent/skills/rtl-cocotb-review/SKILL.md). Their matching Pi Subagents are available in `local/pi/agent/agents/`.

The latest batch adds [third-party IP wrapper generation](local/pi/agent/skills/rtl-ip-wrapper-generation/SKILL.md), [multi-model consistency analysis](local/pi/agent/skills/rtl-model-consistency-analysis/SKILL.md), [PPA optimization planning](local/pi/agent/skills/rtl-ppa-optimization-planning/SKILL.md), [synthesis report extraction](local/pi/agent/skills/rtl-synthesis-report-extraction/SKILL.md), and [scoped EDA execution](local/pi/agent/skills/rtl-eda-execution/SKILL.md). Matching Pi Subagents are in `local/pi/agent/agents/`.

This 10-agent batch adds [goal clarification](local/pi/agent/skills/rtl-goal-clarification/SKILL.md), [system-level design notes](local/pi/agent/skills/rtl-system-design-note/SKILL.md), [independent cross-review](local/pi/agent/skills/rtl-independent-cross-review/SKILL.md), [module unit-test development](local/pi/agent/skills/rtl-unit-test-development/SKILL.md), [functional closure review](local/pi/agent/skills/rtl-functional-closure-review/SKILL.md), [silicon readiness review](local/pi/agent/skills/rtl-silicon-readiness-review/SKILL.md), [synthesizability assessment](local/pi/agent/skills/rtl-synthesizability-gate/SKILL.md), [post-silicon validation planning](local/pi/agent/skills/rtl-post-silicon-validation-planning/SKILL.md), [requirement-to-RTL implementation audit](local/pi/agent/skills/rtl-requirement-implementation-audit/SKILL.md), and [DC report interpretation](local/pi/agent/skills/rtl-dc-report-interpretation/SKILL.md).

The next 10-role batch adds paired Skills/Subagents for [RTL implementation](local/pi/agent/skills/rtl-implementation/SKILL.md), [directed SystemVerilog testbenches](local/pi/agent/skills/rtl-directed-testbench-development/SKILL.md), [domain research](local/pi/agent/skills/rtl-domain-research/SKILL.md), [architecture review](local/pi/agent/skills/rtl-architecture-review/SKILL.md), [parameter legality](local/pi/agent/skills/rtl-parameter-legality-review/SKILL.md), [design quality](local/pi/agent/skills/rtl-design-quality-review/SKILL.md), [lint triage](local/pi/agent/skills/rtl-lint-triage/SKILL.md), [timing advisory](local/pi/agent/skills/rtl-timing-advisory/SKILL.md), [spec-to-microarchitecture review](local/pi/agent/skills/rtl-spec-to-uarch-review/SKILL.md), and [coding-standard review](local/pi/agent/skills/rtl-coding-standard-review/SKILL.md). Matching Pi Subagents are in `local/pi/agent/agents/`.

This batch adds another 10 paired workflows for [block contract tests](local/pi/agent/skills/rtl-block-contract-testing/SKILL.md), [block interface contracts](local/pi/agent/skills/rtl-block-interface-contracts/SKILL.md), [protocol conformance testing](local/pi/agent/skills/rtl-protocol-conformance-testing/SKILL.md), [cross-phase contract validation](local/pi/agent/skills/rtl-cross-phase-contract-validation/SKILL.md), [IP instantiation](local/pi/agent/skills/rtl-ip-instantiation/SKILL.md), [verification recheck planning](local/pi/agent/skills/rtl-verification-recheck-planning/SKILL.md), [refactor risk classification](local/pi/agent/skills/rtl-refactor-risk-classification/SKILL.md), [specification research](local/pi/agent/skills/rtl-spec-research/SKILL.md), [rapid implementation sanity](local/pi/agent/skills/rtl-rapid-implementation-sanity/SKILL.md), and [cross-module integration testing](local/pi/agent/skills/rtl-integration-testing/SKILL.md). Each has a matching Pi Subagent under `local/pi/agent/agents/`.

This batch adds remote [Herdr worktree planning](local/pi/agent/skills/rtl-worktree-parallel-planning/SKILL.md) and [isolated block-worker guidance](local/pi/agent/skills/rtl-worktree-block-worker/SKILL.md), plus UVM workflows for [environment planning](local/pi/agent/skills/rtl-uvm-environment-planning/SKILL.md), [agent development](local/pi/agent/skills/rtl-uvm-agent-development/SKILL.md), [sequence development](local/pi/agent/skills/rtl-uvm-sequence-development/SKILL.md), [scoreboards](local/pi/agent/skills/rtl-uvm-scoreboard-development/SKILL.md), [virtual sequences](local/pi/agent/skills/rtl-uvm-virtual-sequence-development/SKILL.md), [functional coverage planning](local/pi/agent/skills/rtl-uvm-functional-coverage-planning/SKILL.md), [configuration review](local/pi/agent/skills/rtl-uvm-configuration-review/SKILL.md), and [simulator portability review](local/pi/agent/skills/rtl-uvm-portability-review/SKILL.md). Matching Pi Subagents are in `local/pi/agent/agents/`.

The migration ledger also reconciles ten upstream CDC, protocol, constraint, coverage, equivalence, formal, synthesis, waveform, performance, and traceability roles to existing Pi workflows, so those are not duplicated.

It now also maps another ten upstream roles/skills for exploration, planning, microarchitecture, refactoring, regression, security, power, SVA, synthesis reporting, and DFT to their existing Pi implementations.

The [migration plan](docs/rtl-agent-team-migration.md) records the final source audit: Claude-only autonomous loops, site-specific EDA profiles, and codec/SystemC domain packs remain excluded or deferred until a team project needs them.

### 本地 Hook / 远端工作流

安装和命令说明见 [RTL Hook 帮助](docs/rtl-hooks.md)：Pi 扩展在本地运行，通过 SSH 维护远端 `.rtl-workflow/` 的任务、源码指纹和检查证据。
