# RTL Agent Team migration plan

This repository is evaluating and adapting selected ideas from [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team), an MIT-licensed Claude Code plugin. Its README describes a six-phase design pipeline, 99 specialized agents, and 97 skills. The source targets Claude-specific `Task`, `Skill`, native team APIs, hooks, and project-local `.rat` state. This project runs Pi locally and keeps RTL, specifications, and EDA tools on VMware, so source files need review and adaptation rather than bulk copying.

## Existing capabilities

The current project already has RTL style, anti-pattern, golden-template, review-signoff, workflow, design, remote-access, planner, scout, and reviewer resources. Imported material must fill a named gap or improve a specific existing resource; duplicate versions should not be added.

## Progress and remaining candidates

The upstream README currently lists 99 agents and 97 skills. The repository now contains 83 paired Pi Skill/Subagent workflows: 73 earlier capability mappings plus 10 focused workflows derived from the upstream block-parallel and UVM material. This is a selective adaptation, not a feature-completion claim: runtime-specific orchestration/tool setup is intentionally excluded. The local comparison snapshot is pinned at commit `56c02875d77bd7b6d44fe9c5acd27d7d03f34b12` in `/tmp/rtl-agent-team-upstream-20261009`.

| Priority | Remaining upstream capability | Current project status / next action |
| --- | --- | --- |
| Medium | Pi-native stage gates and requirements compliance tracing | Added project-agnostic, evidence-based traceability and handoff review. Gate approval remains with the project owner; no persistent auto-blocking state machine. |
| Medium | RTL workflow coordination | Added a Pi-native coordinator guide that sequences existing skills and tracks evidence without Claude-specific orchestration or persistent autopilot state. |
| Deferred | Executable equivalence wrappers and tool setup | Review guidance is available; no single vendor/site flow is defined. Add executable wrappers only after VMware/project flow selection. |
| Deferred | IP-XACT generator and schema/consumer integration | Packaging guidance is available; deterministic generator tooling waits for the team's schema revision, authoritative register-map format, and consumer tool. |
| Deferred | Vendor tool profiles, automated EDA setup, Docker image, and licensed run wrappers | VMware image, vendor versions, libraries, and license policy are site-specific and administrator-managed. |
| Excluded unless needed | Video-codec/video-processing domain agents and SystemC/TLM BFM | Outside the current generic RTL/UVM target; revisit only for an applicable project. |

The upstream totals (99 agents and 97 skills) and the project's 83 paired workflow count are different kinds of measures: source roles can be merged into one Pi workflow, one upstream capability can be split into several Pi workflows, and some source items are intentionally excluded. They cannot be subtracted to produce an exact remaining-file count. The migration table and final disposition below are the reliable status; there is no verified list of exactly four agents and two skills.

### Final source audit

The source material not directly represented by a Pi workflow has been reviewed against the Pi + Herdr + remote VMware boundary. It does not justify another generic agent/skill pair:

| Upstream material | Disposition | Reason |
| --- | --- | --- |
| `rat-auto-design` / `autopilot-orchestrator` and phase team orchestrators | Reuse `rtl-flow-coordination` and the phase-specific Pi workflows | Keep sequencing and approval visible to Herdr/user; do not copy Claude team APIs or persistent `.rat` state. |
| `rat-ultraloop`, `rat-ultraloop-ppa`, `ultraloop-reviewer` | Exclude unattended implement-review-retry loops | They apply changes and repeat checks autonomously; this project keeps edits and tool runs explicitly scoped. |
| `cdc-tool-profiles`, `lint-tool-profiles`, `sim-tool-profiles`, `syn-tool-profiles`, and DC orchestration profiles | Defer | Tool versions, licenses, libraries, constraints, and invocation policies belong to the VMware image and project. |
| `systemc`, `codec-conformance-eval`, `codec-rd-eval`, and video codec/processing experts | Exclude unless a matching design requires them | These require SystemC/TLM or codec-specific models, standards, vectors, and reference tools not selected for this generic RTL environment. |
| `rat-init-project` | Partially adapt to remote `/rtl-init` | Safe project scaffolding, Pi `AGENTS.md` guidance, RTL conventions, filelists, Makefiles, EDA runners, PATH-only config generation, explicit config refresh, and a managed `RTL-DOTFILES` section in root `AGENTS.md` are ported; `env_source` is never evaluated and Claude global-rule deduplication is omitted. |
| `rat-setup`, plugin debugging/tutorial assets | Exclude or retain existing project setup docs | They configure Claude plugin state or duplicate this repository's installer and teammate guide. |

## Additional upstream: `phamcuong21478/rtl-skills`

Reviewed the upstream snapshot at commit `1800fd1`. Adapted the reusable ideas from `vtestgen`, `vtestrun`, and `varch`: project-native testbench scaffolding and case inventory, revision/freshness-aware regression evidence, and architecture boundary change impact. These are recorded in `rtl-testbench-scaffolding`, `rtl-test-planning`, `rtl-uvm-regression`, and `rtl-architecture`. The upstream's CPU-bus-only bench, Vivado command assumptions, Verilog-2005/synchronous-reset conventions, fixed directory layout, and Claude agent definitions are not carried over. Attribution and the Apache-2.0 license copy are in the new skill's `UPSTREAM.md` and `LICENSE`.

This audit closes the useful generic RTL port. Reopen the deferred rows when the team selects an EDA image/tool policy or a project needs one of the excluded domains.

## Incremental migration

| Step | Upstream area | Project adaptation | State |
| --- | --- | --- | --- |
| 1 | Phase 1 spec analysis and `spec-analyst` role | Pi Skill + Pi Subagent, all reads/writes routed through `rtl-remote`; source specs remain untouched | Added in this increment |
| 2 | Phase 2 block architecture and `arch-designer` role | Pi Skill + Pi Subagent; use remote requirements and evidence-based interfaces/tradeoffs; separate architecture from task planning and microarchitecture | Added in this increment |
| 3 | Phase 2 C reference model (`ref-model` / `ref-model-dev`) | Optional Pi workflow; select language, state/timing semantics, and testbench integration from each project contract | Added in this increment |
| 4 | Phase 3 microarchitecture and BFM design | Pi microarchitecture docs + optional project-native UVM BFM role; do not assume upstream SystemC/TLM stack | Added in this increment |
| 5 | Phase 4 implementation and Phase 5 verification | Reconcile with current `rtl-design`, `rtl-workflow`, lint/CDC scripts, UVM practices, and available VCS/Verilator toolchains | Evaluated: covered by existing skills; no duplicate phase orchestrator |
| 6 | Specialized review agents (CDC, protocol, SVA, UVM, synthesis) | Add focused roles for demonstrated needs; keep one signoff checklist as the source of truth | CDC, protocol, UVM and synthesis reviewers plus SVA workflow added |
| 7 | Tool profiles and reusable EDA scripts | Import only tools the VMware image supports; preserve licensed tool setup and licenses as administrator-managed | Evaluated: existing detection/helpers are project-specific; upstream profiles deferred |
| 8 | RTL module documentation | Adapt per-module documentation while preserving source/spec boundaries and project doc conventions | Added: `rtl-module-documentation` / `rtl-module-documenter` |
| 9 | Test plan generation | Adapt test-design methods to project requirements, UVM/cocotb conventions, and declared coverage goals | Added: `rtl-test-planning` / `rtl-test-planner` |
| 10 | Coverage gap analysis | Adapt report-driven gap classification and scenario recommendations to project-specific metrics, requirements, and exclusions | Added: `rtl-coverage-analysis` / `rtl-coverage-analyst` |
| 11 | UVM regression execution | Use project-defined simulator command and record reproducible per-test/seed evidence; no assumed vendor flags | Added: `rtl-uvm-regression` / `rtl-uvm-regression-runner` |
| 12 | Waveform failure analysis | Trace existing remote waveforms and logs without assuming a viewer/parser or altering RTL | Added: `rtl-waveform-analysis` / `rtl-waveform-analyst` |
| 13 | Formal result review | Review assumptions, vacuity, proof bounds, and actual engine results without imposing a solver | Added: `rtl-formal-review` / `rtl-formal-reviewer` |
| 14 | RTL bug reproduction | Isolate a reported failure in a separate repro test using existing project infrastructure | Added: `rtl-bug-reproduction` / `rtl-bug-reproducer` |
| 15 | Behavior-preserving RTL refactor | Make scoped structural changes while protecting interfaces/behavior and reporting validation limits | Added: `rtl-refactoring` / `rtl-refactorer` |
| 16 | Requirement traceability | Trace approved requirements bidirectionally through design, RTL, assertions, tests, and existing run evidence; preserve project schema | Added: `rtl-requirement-traceability` / `rtl-requirement-tracer` |
| 17 | Compliance and cross-phase handoff review | Compare actual artifacts with project-defined requirements and boundary contracts; report evidence and gaps for human decision | Added: `rtl-stage-gate-review` / `rtl-stage-gate-reviewer` |
| 18 | End-to-end workflow coordination | Sequence existing Pi skills and remote work using project artifacts; no assumed Claude orchestration or auto-approval | Added: `rtl-flow-coordination` / `rtl-flow-coordinator` |
| 19 | RTL equivalence checking | Assess configured RTL-to-RTL or RTL-to-netlist formal runs with baseline, assumptions, and proof limits | Added: `rtl-equivalence-check` / `rtl-equivalence-reviewer` |
| 20 | IP-XACT packaging | Derive component descriptions from authoritative RTL and project interface/register sources; validate to project schema when available | Added: `rtl-ipxact-packaging` / `rtl-ipxact-packager` |
| 21 | Clock/reset architecture | Review source-to-domain and reset-release behavior against project constraints; keep CDC and physical signoff separate | Added: `rtl-clock-reset-review` / `rtl-clock-reset-reviewer` |
| 22 | Timing constraints and STA evidence | Review SDC/XDC completeness and existing STA reports without guessing constraints or timing targets | Added: `rtl-timing-constraints-review` / `rtl-timing-constraints-reviewer` |
| 23 | Top-level integration | Inspect module-boundary connectivity, width/parameter propagation, buses, and clocks/resets | Added: `rtl-integration-review` / `rtl-integration-reviewer` |
| 24 | RTL performance verification | Analyze measured latency/throughput/stalls against project targets without importing thresholds or baselines | Added: `rtl-performance-verification` / `rtl-performance-verifier` |
| 25 | Hardware security review | Review secrets, access control, debug exposure, reset lifecycle, and applicable side-channel/fault risks against the threat model | Added: `rtl-hardware-security-review` / `rtl-hardware-security-reviewer` |
| 26 | Power analysis | Analyze power reports and RTL switching risks using project conditions; no guessed physical assumptions or savings | Added: `rtl-power-analysis` / `rtl-power-analyst` |
| 27 | Regression triage | Compare existing multi-run logs for deterministic/intermittent failures and seed/configuration patterns | Added: `rtl-regression-triage` / `rtl-regression-triager` |
| 28 | Reference-model quality review | Check spec fidelity, numeric semantics, model/RTL interface correspondence, and evidence before trusting an oracle | Added: `rtl-reference-model-review` / `rtl-reference-model-reviewer` |
| 29 | Functional RTL verification | Use project-native tests and oracle with explicit latency/tolerance and reproducible run evidence | Added: `rtl-functional-verification` / `rtl-functional-verifier` |
| 30 | SDC/XDC constraint drafting | Draft constraints only from approved sources; keep exceptions justified and owner-reviewed | Added: `rtl-constraint-drafting` / `rtl-constraint-drafter` |
| 31 | Design space exploration | Compare candidate architectures against explicit requirements with evidence, uncertainty, and owner decision points | Added: `rtl-design-space-exploration` / `rtl-design-space-explorer` |
| 32 | Review improvement planning | Deduplicate existing findings and produce a traceable, dependency-aware remediation roadmap | Added: `rtl-review-improvement-planning` / `rtl-review-improvement-planner` |
| 33 | DFT planning | Prepare testability decisions from project requirements, distinguish planning from scan/ATPG signoff | Added: `rtl-dft-planning` / `rtl-dft-planner` |
| 34 | Cross-layer design consistency | Trace approved requirements through architecture, microarchitecture, RTL, and verification without generic thresholds | Added: `rtl-cross-layer-design-review` / `rtl-cross-layer-design-reviewer` |
| 35 | cocotb testbench review | Review cocotb coroutine timing, scoreboard, stimulus, and runner only when the project uses cocotb | Added: `rtl-cocotb-review` / `rtl-cocotb-reviewer` |
| 36 | Third-party IP wrapper generation | Map documented vendor ports/parameters to project interfaces; require explicit tie-offs and review unknowns | Added: `rtl-ip-wrapper-generation` / `rtl-ip-wrapper-engineer` |
| 37 | Multi-model consistency analysis | Compare available independent models on shared vectors and report pairwise divergence without assuming a winner | Added: `rtl-model-consistency-analysis` / `rtl-model-consistency-analyst` |
| 38 | PPA optimization planning | Propose bounded experiments from comparable reports; do not auto-patch or assume DC policy | Added: `rtl-ppa-optimization-planning` / `rtl-ppa-optimization-planner` |
| 39 | Synthesis report extraction | Normalize emitted metrics with exact provenance and units; keep extraction distinct from signoff review | Added: `rtl-synthesis-report-extraction` / `rtl-synthesis-report-extractor` |
| 40 | EDA command execution | Run only explicitly requested, project-configured commands on the selected remote worktree | Added: `rtl-eda-execution` / `rtl-eda-runner` |
| 41 | RTL goal clarification | Interview for function, measurable targets, scope, and verification expectations; keep undecided items explicit | Added: `rtl-goal-clarification` / `rtl-goal-clarifier` |
| 42 | System-level design note | Document actual hierarchy, data/control flow, interfaces, and evidence for engineering handoff | Added: `rtl-system-design-note` / `rtl-system-design-note-writer` |
| 43 | Independent cross-review | Use a second reviewer on completed work and retain disagreements for owner resolution | Added: `rtl-independent-cross-review` / `rtl-independent-cross-reviewer` |
| 44 | Focused module unit tests | Create targeted tests for microarchitecture behavior using project-native framework/oracle | Added: `rtl-unit-test-development` / `rtl-unit-test-engineer` |
| 45 | Hierarchical functional closure audit | Map requirements to test/property and execution evidence at module, block, and top scopes | Added: `rtl-functional-closure-review` / `rtl-functional-closure-reviewer` |
| 46 | Silicon readiness evidence review | Aggregate revision-matched existing reports against project-owned signoff criteria | Added: `rtl-silicon-readiness-review` / `rtl-silicon-readiness-reviewer` |
| 47 | Synthesizability assessment | Evaluate project tool evidence and distinguish RTL failure from unsupported-tool limitations | Added: `rtl-synthesizability-gate` / `rtl-synthesizability-reviewer` |
| 48 | Post-silicon validation planning | Map product requirements to measurable bench tests and data capture using approved limits | Added: `rtl-post-silicon-validation-planning` / `rtl-post-silicon-validation-planner` |
| 49 | Requirement-to-RTL implementation audit | Check concrete RTL implementation separately from test/verification traceability | Added: `rtl-requirement-implementation-audit` / `rtl-requirement-implementation-auditor` |
| 50 | Synopsys DC report interpretation | Extract DC-specific results with run/corner/constraint provenance; no synthesis-run assumption | Added: `rtl-dc-report-interpretation` / `rtl-dc-report-interpreter` |
| 51 | RTL coding from approved microarchitecture | Implement only specified behavior in the remote checkout; keep architecture decisions separate | Added: `rtl-implementation` / `rtl-implementer` |
| 52 | Directed SystemVerilog testbench development | Add scoped SV tests using project timing and bench conventions; framework choice remains project-owned | Added: `rtl-directed-testbench-development` / `rtl-systemverilog-testbench-engineer` |
| 53 | Domain and standards research | Ground protocol/algorithm answers in authoritative sources with revision/section citations | Added: `rtl-domain-research` / `rtl-domain-researcher` |
| 54 | Architecture proposal review | Read-only review of boundaries, data/control paths, clocks/resets, and sourced tradeoffs | Added: `rtl-architecture-review` / `rtl-architecture-reviewer` |
| 55 | Parameter legality review | Check documented parameter combinations, width arithmetic, and elaboration branches | Added: `rtl-parameter-legality-review` / `rtl-parameter-legality-reviewer` |
| 56 | RTL design quality review | Focus on maintainability and robustness; avoid duplicating specialized signoff findings | Added: `rtl-design-quality-review` / `rtl-design-quality-reviewer` |
| 57 | Lint diagnostic triage | Classify existing diagnostics by root cause and recommend source-backed actions | Added: `rtl-lint-triage` / `rtl-lint-triager` |
| 58 | Timing optimization advisory | Explain report-backed bottlenecks and propose bounded experiments, without claiming gains | Added: `rtl-timing-advisory` / `rtl-timing-advisor` |
| 59 | Spec-to-microarchitecture review | Trace approved spec behavior into the draft and identify omissions before implementation | Added: `rtl-spec-to-uarch-review` / `rtl-spec-to-uarch-reviewer` |
| 60 | Coding-standard review | Apply only repository-documented style/language rules to the requested source scope | Added: `rtl-coding-standard-review` / `rtl-coding-standard-reviewer` |
| 61 | Block-level executable contract tests | Check only project-defined interface, handshake, reset, and timing behavior | Added: `rtl-block-contract-testing` / `rtl-block-contract-test-engineer` |
| 62 | Cross-block interface contracts | Review both endpoints and capture explicit assumptions without importing fixed naming/timing rules | Added: `rtl-block-interface-contracts` / `rtl-block-interface-contract-reviewer` |
| 63 | Protocol conformance testing | Map a selected standard/profile revision to tests and authoritative expected results | Added: `rtl-protocol-conformance-testing` / `rtl-protocol-conformance-test-engineer` |
| 64 | Cross-phase contract validation | Compare revision-matched requirements, design, RTL, and verification evidence at handoff | Added: `rtl-cross-phase-contract-validation` / `rtl-cross-phase-contract-validator` |
| 65 | Existing IP instantiation | Connect documented IP ports and parameters; keep wrapper generation as a separate capability | Added: `rtl-ip-instantiation` / `rtl-ip-instantiation-engineer` |
| 66 | Verification recheck planning | Choose project-native evidence to refresh based on actual change impact | Added: `rtl-verification-recheck-planning` / `rtl-verification-recheck-planner` |
| 67 | Refactor risk classification | Identify contract/behavior risks and required evidence before a refactor starts | Added: `rtl-refactor-risk-classification` / `rtl-refactor-risk-classifier` |
| 68 | Specification research | Extract source-grounded requirements and open questions without imposing an artifact schema | Added: `rtl-spec-research` / `rtl-spec-researcher` |
| 69 | Rapid implementation sanity | Perform a bounded early implementation review and configured smoke checks | Added: `rtl-rapid-implementation-sanity` / `rtl-rapid-implementation-sanity-reviewer` |
| 70 | Cross-module integration testing | Verify connectivity and dynamic behavior using project benches and an authoritative oracle | Added: `rtl-integration-testing` / `rtl-integration-test-engineer` |
| 71 | Remote worktree task partitioning | Prepare independent remote RTL assignments with explicit ownership, dependencies, and merge checks for Herdr | Added: `rtl-worktree-parallel-planning` / `rtl-worktree-parallel-planner` |
| 72 | Isolated block worker | Keep each delegated implementation within its assigned remote worktree and frozen contract | Added: `rtl-worktree-block-worker` / `rtl-worktree-block-worker` |
| 73 | UVM environment architecture | Plan project-specific agent/env/scoreboard/coverage structure and compile dependencies | Added: `rtl-uvm-environment-planning` / `rtl-uvm-environment-planner` |
| 74 | UVM protocol agent implementation | Implement driver/monitor/sequencer from the documented boundary contract | Added: `rtl-uvm-agent-development` / `rtl-uvm-agent-engineer` |
| 75 | UVM sequence development | Build reproducible scenario and boundary stimulus through sequencer APIs | Added: `rtl-uvm-sequence-development` / `rtl-uvm-sequence-engineer` |
| 76 | UVM scoreboard implementation | Compare observed transactions to an independent oracle with explicit ordering/latency | Added: `rtl-uvm-scoreboard-development` / `rtl-uvm-scoreboard-engineer` |
| 77 | UVM multi-agent scenario coordination | Coordinate cross-interface sequences using project virtual-sequencer patterns | Added: `rtl-uvm-virtual-sequence-development` / `rtl-uvm-virtual-sequence-engineer` |
| 78 | UVM functional coverage planning | Derive meaningful bins/crosses from approved requirements and scenarios | Added: `rtl-uvm-functional-coverage-planning` / `rtl-uvm-functional-coverage-planner` |
| 79 | UVM configuration troubleshooting | Trace config_db, virtual interface propagation, factory overrides, and test selection | Added: `rtl-uvm-configuration-review` / `rtl-uvm-configuration-reviewer` |
| 80 | UVM simulator portability review | Assess testbench portability against the project's declared simulator matrix | Added: `rtl-uvm-portability-review` / `rtl-uvm-portability-reviewer` |
| 81 | Upstream `cdc-checker` + CDC verification skill | Reuse the existing project CDC workflow and helper, with explicit crossing inventory and evidence limits | Reconciled to `rtl-cdc-review` / `rtl-cdc-reviewer` |
| 82 | Upstream `protocol-checker` + protocol verification skill | Reuse revision-specific protocol review and requirement evidence | Reconciled to `rtl-protocol-review` / `rtl-protocol-reviewer` |
| 83 | Upstream `constraint-writer` + constraint policy | Reuse approved-source SDC/XDC drafting and separate read-only constraint review | Reconciled to `rtl-constraint-drafting` / `rtl-constraint-drafter` |
| 84 | Upstream `coverage-analyst` + coverage analysis skill | Reuse report-grounded gap analysis without fixed coverage thresholds | Reconciled to `rtl-coverage-analysis` / `rtl-coverage-analyst` |
| 85 | Upstream `equivalence-checker` + equivalence skill | Reuse configured RTL/netlist equivalence assessment and proof-limit reporting | Reconciled to `rtl-equivalence-check` / `rtl-equivalence-reviewer` |
| 86 | Upstream `formal-reviewer` + formal review skill | Reuse formal assumptions, vacuity, bound, and proof-quality review | Reconciled to `rtl-formal-review` / `rtl-formal-reviewer` |
| 87 | Upstream `synthesis-reviewer` + synthesis review skill | Reuse revision-matched synthesis evidence review without imposing a vendor flow | Reconciled to `rtl-synthesis-review` / `rtl-synthesis-reviewer` |
| 88 | Upstream `waveform-analyzer` + waveform analysis skill | Reuse first-divergence analysis from existing waveforms and logs | Reconciled to `rtl-waveform-analysis` / `rtl-waveform-analyst` |
| 89 | Upstream `perf-verifier` + performance verification skill | Reuse measured latency/throughput checks against project-owned targets | Reconciled to `rtl-performance-verification` / `rtl-performance-verifier` |
| 90 | Upstream `requirement-tracer` + traceability skill | Reuse bidirectional requirement links across design, RTL, properties, tests, and run evidence | Reconciled to `rtl-requirement-traceability` / `rtl-requirement-tracer` |
| 91 | `rtl-explorer` + `rtl-p7-exploration` | Reuse source-grounded repository exploration and evidence-based candidate comparison | Reconciled to `rtl-scout` and `rtl-design-space-explorer` |
| 92 | `rtl-planner` + `rtl-orchestrate` | Reuse task decomposition and Pi workflow sequencing without Claude orchestration state | Reconciled to `rtl-planner` / `rtl-flow-coordination` |
| 93 | `uarch-designer` + `rtl-p3-uarch-design` | Reuse project-specific microarchitecture development and contract definition | Reconciled to `rtl-microarchitect` / `rtl-microarchitecture` |
| 94 | `improvement-analyst` + `rtl-review-refactor` | Reuse evidence-backed review remediation planning and scoped refactor workflow | Reconciled to `rtl-review-improvement-planner` / `rtl-refactoring` |
| 95 | `regression-analyzer` + `rtl-p5s-func-verify` | Reuse regression failure grouping and project-native functional verification | Reconciled to `rtl-regression-triager` / `rtl-functional-verification` |
| 96 | `security-reviewer` + `rtl-p6-design-review-policy` | Reuse threat-model-led hardware security review within the existing signoff structure | Reconciled to `rtl-hardware-security-reviewer` / `rtl-hardware-security-review` |
| 97 | `power-analyzer` + power-analysis workflow | Reuse report- and condition-grounded RTL power analysis | Reconciled to `rtl-power-analyst` / `rtl-power-analysis` |
| 98 | `sva-extractor` + `rtl-p5s-sva-check` | Reuse property derivation from approved temporal requirements and optional proof evidence | Reconciled to `rtl-sva-engineer` / `rtl-sva` |
| 99 | `synthesis-reporter` + `rtl-synth-check` | Reuse synthesis report extraction and tool-evidence-based synthesizability assessment | Reconciled to `rtl-synthesis-report-extractor` / `rtl-synthesizability-gate` |
| 100 | `dft-designer` + `rtl-silicon-validation-policy` | Reuse DFT planning and backend signoff checklist without implementing scan/ATPG flows | Reconciled to `rtl-dft-planner` / `rtl-dft-planning` |

## Defer or exclude unless required

- Claude plugin manifests, slash-command routing, native `Task`/`TeamCreate` orchestration, and Claude lifecycle hooks. Pi requires a different runtime contract.
- The upstream plugin's global machine setup and project scaffold scripts. The existing local/remote installer and remote-project boundary should remain the integration point.
- Video codec/video-processing domain packs until a project requires those standards.
- SystemC/TLM-2.0 BFM stack and Docker images until a project explicitly needs them and the team agrees on VMware policy, supported OS, and tool versions.

## Migration rules

1. Preserve the upstream MIT notice for any substantial copied source; record the upstream path and revision in a nearby `UPSTREAM.md`.
2. Prefer concise Pi-native instructions and agents over copying Claude-specific orchestration text.
3. All project paths and artifacts stay on VMware and are accessed through `rtl-remote`; no local RTL mirror becomes a source of truth.
4. Keep each increment small enough to review independently. Do not enable new automatic hooks or install tools as a side effect of importing prompt content.

The first increments add `rtl-spec-analysis`/`rtl-spec-analyst`, `rtl-architecture`/`rtl-architect`, the optional `rtl-reference-model`/`rtl-reference-modeler` workflow, and `rtl-microarchitecture` plus `rtl-uvm-bfm`. They adapt requirements traceability, block partitioning, model conformance, and cycle-level/UVM contracts without copying Claude plugin control flow or imposing the upstream JSON schema. Reference-model and BFM use remain opt-in, and language/timing behavior must come from each project contract.

Phase 4/5 was evaluated against upstream [`rtl-p4-implement`](https://github.com/babyworm/rtl-agent-team/tree/main/skills/rtl-p4-implement) and [`rtl-p5-verify`](https://github.com/babyworm/rtl-agent-team/tree/main/skills/rtl-p5-verify). Their implementation, lint, review, bug-fix, unit-test, and verification guidance overlaps with the existing `rtl-design`, `rtl-workflow`, and `rtl-review-signoff` skills, as well as `rtl-lint`/`rtl-cdc` helpers and the separate UVM BFM skill. The upstream multi-wave parallel orchestration and combined verification gate rely on Claude-specific agents/state and project tool profiles; keep those out until this repository defines project-specific stage gates and supported formal, CDC, coverage, and synthesis tools. Run EDA checks only when requested or required by the project task, and report which tools were actually available.

Phase 6 review added `rtl-cdc-review`/`rtl-cdc-reviewer`, reusing the existing CDC checklist and helper while requiring a crossing inventory and explicit evidence tiers. A separate `rtl-sva`/`rtl-sva-engineer` workflow covers property extraction and optional proof while preserving project-specific assertion semantics and tool choices. `rtl-protocol-review`/`rtl-protocol-reviewer` adds a read-only check against the exact standard revision or project contract, avoiding treating generic AXI/AHB/APB examples as universal requirements. `rtl-uvm-review`/`rtl-uvm-reviewer` traces stimulus through the driver/DUT/monitor/scoreboard path and checks reset, objections, comparisons, and meaningful coverage using the target repository's conventions. `rtl-synthesis-review`/`rtl-synthesis-reviewer` evaluates existing reports and configuration consistency without imposing the upstream Yosys/NanGate45 process proxy or generating constraints. Upstream cross-agent delegation and vendor-specific run scripts are not imported.

Phase 7 was evaluated against the current setup wizard, `rtl-eda-check`, `rtl-lint`, `rtl-cdc`, and `remote/eda/README.md`. These detect tools and provide generic helper behavior without selecting versions, license settings, vendor run goals, or project filelists. Keep upstream tool profiles and setup scripts deferred until a VMware image and a project supply approved tool/version and invocation policy; commercial EDA environment and licenses remain administrator-managed.

Step 8 adds `rtl-module-documentation`/`rtl-module-documenter` for source-grounded implementation documents. It follows the project's existing documentation layout, avoids guessed port/FSM details, separates RTL implementation from design intent, and includes synthesis metrics only when a matching report exists. The upstream Verible extractor and renderer are not imported as dependencies.

Step 9 adds `rtl-test-planning`/`rtl-test-planner`, adapted from the pinned local snapshot. It maps approved requirements to concrete scenarios and selectively uses equivalence classes, boundary values, transition coverage, and decision tables. It does not assume the upstream's requirement schema, fixed coverage percentages, testbench framework, or simulator flow.

Step 10 adds `rtl-coverage-analysis`/`rtl-coverage-analyst`, adapted from the pinned local snapshot. It analyzes existing reports, separates metrics and runs, maps gaps to requirements/test plans, and recommends scenarios. It does not introduce coverage thresholds, auto-generated parsers, automatic exclusions, or regression execution.

Step 11 adds `rtl-uvm-regression`/`rtl-uvm-regression-runner` for requested simulator runs through a project's existing command. It records per-test/seed evidence and coverage merge status, without imposing commercial simulator flags, bootstrapping UVM, or automatically widening/rerunning the test set.

Step 12 adds `rtl-waveform-analysis`/`rtl-waveform-analyst`, adapted from the pinned snapshot. It traces an existing failure waveform and logs back to the earliest evidence-supported divergence. It does not assume GTKWave, VCD/FST parsing libraries, or claim CDC/metastability proof from simulation.

Steps 13–15 adapt three more paired capabilities from the same snapshot: `rtl-formal-review`/`rtl-formal-reviewer` assesses proof quality without equating BMC with an unbounded proof; `rtl-bug-reproduction`/`rtl-bug-reproducer` isolates a failure without fixing production RTL; and `rtl-refactoring`/`rtl-refactorer` constrains refactors to behavior-preserving scope and reports which validation actually ran.

Steps 16–18 adapt requirement tracing, compliance review, and full-flow coordination from the same pinned snapshot. Traceability separates design links, verification intent, and executed evidence while retaining each project's IDs and schema. Stage review checks actual handoff artifacts but leaves approval with the project owner. The coordinator orders existing Pi capabilities and reports handoffs; it does not implement Claude's team APIs, fixed six-phase state machine, automatic retries, or persisted autopilot.

Steps 19–20 add configured-flow equivalence review and source-grounded IP-XACT packaging. They do not bundle vendor-specific Tcl, choose an equivalence engine, impose an IP-XACT revision, or generate register semantics without an authoritative project source. Executable wrappers and schema/consumer integration remain deferred to a project with those decisions made.

Steps 21–24 add clock/reset review, timing-constraint review, top-level connectivity review, and performance measurement analysis. These are evidence-driven Pi workflows; they do not claim CDC/CTS/STA signoff, invent target thresholds, run unrequested tools, or carry over upstream fixed test harnesses and schemas.

Steps 25–27 add threat-model-led hardware security review, power evidence analysis, and multi-run regression triage. Security findings remain tied to concrete evidence and validation scope; power estimates require project operating conditions; regression correlations are not treated as root-cause proof. DFT review is already covered by `rtl-review-signoff`'s backend checklist, so no duplicate DFT agent was added.

Steps 28–30 add reference-model audit, functional verification, and timing-constraint drafting. Functional verification reuses the project's framework rather than imposing cocotb. Constraint drafting leaves missing values unresolved and requires review for exceptions; the existing timing-constraint review remains the read-only audit path.

Steps 31–32 add design-space comparison and post-review improvement planning. Both preserve evidence and owner decisions; they exclude automatic DSE orchestration, persistent trial state, ungrounded PPA estimates, and automatic remediation.

Steps 33–35 add DFT planning, holistic cross-layer consistency review, and opt-in cocotb testbench review. DFT planning complements the existing signoff checklist but does not implement scan/BIST. Cross-layer review complements single-boundary gates without fixed completeness thresholds. cocotb review is limited to projects using that framework; UVM remains covered separately.

Steps 36–40 add third-party IP wrapper generation, pairwise model consistency, report-grounded PPA optimization planning, synthesis metric extraction, and scoped EDA execution. Each reuses project descriptors and commands, keeps RTL on VMware, and reports only observed evidence; no upstream scripts, vendor flags, thresholds, or auto-loops were imported.

Steps 41–50 add goal clarification, system-level design notes, independent cross-review, focused unit-test development, hierarchical functional closure audit, silicon-readiness evidence review, synthesizability assessment, post-silicon validation planning, requirement-to-RTL implementation audit, and DC-specific report interpretation. The cross-review does not require Codex CLI; readiness workflows aggregate evidence without auto-gating; post-silicon work remains planning-only unless an approved lab task is separately requested.

Steps 51–60 add scoped RTL implementation, directed SystemVerilog testbench development, source-cited domain research, architecture proposal review, parameter legality checks, RTL design-quality review, lint triage, timing advisory, spec-to-microarchitecture trace review, and repository-standard review. These adapt the pinned upstream roles `rtl-coder`, `testbench-dev`, `domain-expert`, `arch-designer`, `rtl-critic`, `design-quality-reviewer`, `lint-checker`, `timing-advisor`, `spec-to-uarch-orchestrator`, and `code-quality-reviewer`. The Pi instructions preserve the remote VMware source boundary, project-defined behavior/tooling, and evidence-based reporting; Claude-specific delegation loops and fixed vendor assumptions are not carried over.

Steps 61–70 add reusable block contract testing, block interface contract review, protocol conformance testing, cross-phase contract validation, existing IP instantiation, verification recheck planning, refactor risk classification, source-grounded specification research, rapid implementation sanity, and cross-module integration testing. They adapt upstream `rtl-block-contract-test-policy`, `rtl-block-interface-policy`, `rtl-conformance-test`, `cross-phase-contract-validator`, `rtl-ip-instantiate`, `verification-recheck-policy`, `refactor-classification-policy`, `p1-spec-research`, `rtl-p4-rapid-impl`, and `rtl-p5s-integration-test`. Fixed codec/JM/HM assumptions, phase schemas, universal thresholds, retry loops, and Claude orchestration are omitted.

Steps 71–80 extend the upstream block-parallel strategy into a Herdr-ready remote worktree plan and an isolated block-worker contract, then decompose the upstream UVM conventions/orchestration into environment planning, protocol agent, sequence, scoreboard, virtual sequence, coverage, configuration, and portability workflows. Herdr remains the control plane; each task keeps RTL on VMware. The adaptation does not import Claude team APIs, fixed worktree layouts, simulator commands, or vendor assumptions.

Steps 81–90 reconcile ten additional upstream Agent/Skill pairs to existing project workflows. These were already functionally implemented in earlier increments, so the ledger now records their exact source mapping instead of duplicating their Pi instructions. The count of distinct Pi workflow pairs remains 83; the raw unmapped source inventory is reduced by ten Agent and ten Skill entries.

Steps 91–100 reconcile ten more upstream roles and skills to existing project resources: exploration/planning, microarchitecture, review improvement, regression, security, power, SVA, synthesis reporting, and DFT planning. No duplicate Pi agents or skills were added; the upstream names and source mappings are now explicit for future audits.

The final source audit found no additional generic RTL workflow to port without duplication. Remaining material is recorded as deferred, excluded, or covered by the existing Pi/Herdr setup; revisit those categories only when project/tool requirements make them applicable.
