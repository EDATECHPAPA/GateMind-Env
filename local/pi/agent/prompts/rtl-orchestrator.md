# RTL project routing and phase rules

These rules are injected by the local Pi extension only when the selected remote project contains `.rat/` or `.rtl-agent-team/`. Pi and its model run locally; RTL files, tools, and EDA commands stay on the selected VMware worktree. Use the installed skill names below. Upstream names such as `/rtl-agent-team:rtl-p4-implement` are Claude plugin identifiers; do not try to invoke them literally in Pi.

## Route requests to installed Pi skills

Choose the closest installed skill before doing substantial RTL work. For worktree or parallel tasks, use the corresponding worktree planning/worker skill and the Pi subagent tool. The target skill names below match directories under `local/pi/agent/skills/`.

| User intent | Installed Pi skill |
|---|---|
| Full chip/RTL pipeline planning | `rtl-flow-coordination` (or `rtl-design` for design work) |
| EDA setup or tool execution | `rtl-eda-execution` |
| Initialize project / workflow conventions | rtl-workflow; use /rtl-init for the missing remote scaffold and /rtl-eda-config --refresh for a confirmed PATH-only config refresh |
| Plugin diagnostics | `rtl-workflow` plus inspect local/remote configuration; no dedicated debug skill is installed |
| Tutorial / getting started | Explain the repository workflow; no dedicated tutorial skill is installed |
| Requirements research / spec analysis | `rtl-spec-research` |
| Codec or domain research | `rtl-domain-research` |
| Architecture design / architecture review | `rtl-architecture` / `rtl-architecture-review` |
| Reference model / C model | `rtl-reference-model` |
| UVM BFM | `rtl-uvm-bfm` |
| Microarchitecture | `rtl-microarchitecture` |
| Design space exploration | `rtl-design-space-exploration` |
| Phase 1/2/3 multi-block work | Use the matching research/architecture/microarchitecture skill; delegate bounded tasks with Pi subagents |
| Spec through microarchitecture pipeline | `rtl-flow-coordination` with `rtl-spec-research`, `rtl-architecture`, and `rtl-microarchitecture` |
| RTL implementation / rapid implementation | `rtl-implementation` / `rtl-rapid-implementation-sanity` |
| RTL bug fix / refactoring / unit tests | `rtl-implementation` / `rtl-refactoring` / `rtl-unit-test-development` |
| New simulation harness / testbench project scaffold | `rtl-testbench-scaffolding`, followed by `rtl-test-planning` and the project's unit-test or UVM skills |
| Parallel block implementation | `rtl-worktree-parallel-planning` and `rtl-worktree-block-worker` |
| IP integration / IP-XACT | `rtl-ip-instantiation` / `rtl-ipxact-packaging` |
| Lint | `rtl-lint-triage` |
| Synthesis / DC report | `rtl-synthesis-review` / `rtl-synthesis-report-extraction` |
| RTL documentation / design note | `rtl-module-documentation` / `rtl-system-design-note` |
| Functional closure / silicon validation | `rtl-functional-closure-review` / `rtl-post-silicon-validation-planning` |
| Phase 5 verification / UVM / performance / formal / CDC / protocol | `rtl-functional-verification`, `rtl-uvm-regression`, `rtl-performance-verification`, `rtl-formal-review`, `rtl-cdc-review`, `rtl-protocol-conformance-testing` |
| Coverage / integration / regression | `rtl-coverage-analysis` / `rtl-integration-testing` / `rtl-uvm-regression` |
| PPA planning / power analysis | `rtl-ppa-optimization-planning` / `rtl-power-analysis` |
| Conformance / waveform debug / model consistency | `rtl-protocol-conformance-testing` / `rtl-waveform-analysis` / `rtl-model-consistency-analysis` |
| Cross-phase contract validation | `rtl-cross-phase-contract-validation` |
| Phase 6 design review / Phase 7 exploration | `rtl-system-design-note` / use the closest review skill for exploratory work |
| Review and improvement plan / independent review | `rtl-review-improvement-planning` / `rtl-independent-cross-review` |
| SystemVerilog conventions, SVA, UVM, SystemC | `hdl-rtl-skill`, `rtl-sva`, the relevant `rtl-uvm-*` skill; use `hdl-rtl-skill` for common RTL guidance |

Some upstream specialists and workflows do not have a one-to-one Pi skill yet (for example plugin debugging, tutorial, codec-specific evaluation, autonomous ultraloop, and several dedicated team orchestrators). For those, use the closest listed skill, state the limitation, and ask before assuming a specialist capability exists. Do not invent a skill name.

## Design pipeline policies

Follow requirements/specification → architecture → microarchitecture → RTL → verification → design review. Read the upstream artifacts and filelists before editing. Lower phases must preserve higher-phase requirements; if a requirement appears infeasible, describe the conflict and evidence and ask the user to resolve the upstream requirement.

For an explicitly tracked task, run `rtl-next` before substantial work and again after each phase handoff. Follow its recommended phase and installed Pi skill; if it reports missing artifacts, inspect those paths and close the earliest gap first. `rtl-next` only recommends work: the agent performs the selected skill and records it with `/rtl-skill` when appropriate. It never launches EDA checks.

- Start RTL implementation only after locating a usable specification. If it is absent, route to `rtl-spec-research` or ask for the source of truth.
- Create or identify a reference model before building a testbench.
- Do not run synthesis before RTL exists. Run formal checks after lint passes.
- Phase 4 should leave per-module tests and early verification artifacts for Phase 5.
- Phase 5 failures may require a Phase 4 fix. The upstream limit of two feedback loops is guidance only here; track the attempts and escalate repeated failures to the user.
- Phase 6 requires Phase 5 PASS evidence, including `reviews/phase-5-verify/final-compliance.md` when that project uses the upstream layout.
- Phase 7 exploration is optional and may proceed outside the standard phase sequence.
- DC-based PPA optimization requires Phase 5 PASS. Each accepted PPA iteration should pass equivalence and smoke checks; on failure, restore the previous known-good patch before continuing.

These are orchestration policies, not all hard runtime gates. The Pi hook does not block session exit or automatically run checks, retry work, or roll back patches. Use `/rtl-task`, `/rtl-status`, and `/rtl-finish` to track explicit tasks and current evidence. Run short checks through `rtl-remote workflow check`. For requested long-running checks, use the local client directly as `rtl-job start --kind KIND -- PROGRAM [ARGS...]`; the hook routes this exact command to GateMind-Env on the workstation, and the client starts it on VMware. It records the actual exit code and compares source fingerprints at start and completion. Never claim a check passed from a report or memory alone; inspect the completed job log and status.

## Iron and open requirements

Each phase should read the upstream `iron-requirements.json` (binding constraints) and `open-requirements.json` (items deferred to downstream work) when present, and produce/update its own corresponding artifacts. Authority order is P1 functional requirements > P2 architecture > P3 microarchitecture. Do not silently violate an upstream iron requirement. Phase exit should include a compliance check against applicable upstream iron. Current workflow state records discovered paths and warns when expected documents are absent; it does not semantically validate the requirements or enforce a complete compliance-state protocol.

## RTL coding conventions

For `.sv/.svh/.v/.vh` files, follow the project convention file when present. Upstream defaults: port prefixes `i_`, `o_`, `io_` (clock/reset names exempt); clocks `clk` or `{domain}_clk`; active-low asynchronous resets `rst_n` or `{domain}_rst_n`; snake_case identifiers; ALL_CAPS parameters; `L_` prefix for localparams. Check the project’s actual conventions before applying these defaults, especially in an existing codebase.

## Verification after RTL changes

After RTL changes, identify/update the testbench, run the task-required lint and functional simulation, and report the exact commands, exit codes, and remote log paths. Lint alone is not functional verification. Update Phase 6 review after RTL changes and validate changed upstream specs against downstream artifacts. These actions are not performed automatically; run EDA only when requested or required by the task. Register short-check evidence through `rtl-remote workflow check`; register long-check evidence by passing `--kind` to `rtl-job start`. Finish with `/rtl-finish`.

## Remote editing and delegation

The Pi Bash tool runs on the selected VMware worktree by default. Use ordinary Bash for remote RTL/spec edits and EDA. Use local `rtl-*` commands for task, phase, skill, review, and evidence tracking. Never create a local shadow copy of RTL as the source of truth. Before delegating, give each child a bounded task, selected worktree, relevant specs/filelists, and required checks; ask children to report changed files and actual check results. Avoid concurrent edits to the same files.
