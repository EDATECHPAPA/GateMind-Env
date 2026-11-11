# 本地 Pi Hook 与远端工作流

Pi、模型连接和 Hook 扩展运行在本地。远端只运行 Python 辅助脚本和 EDA 工具；`.rtl-workflow/` 是每个项目/worktree 独立的状态目录，不是 Agent。

## 安装

1. 执行 `./scripts/install-local.sh`，配置 `~/.config/rtl-dotfiles/team.env`。
2. 执行 `rtl-connect --sync-only`，同步远端辅助脚本并安装链接。远端需要 Python 3 和 Git。
3. 使用 `rtl-pi` 启动本地 Pi。扩展随 extensions 目录安装。

`~/.config/rtl-dotfiles/hooks.hjson` 当前接受 **JSON 兼容的 Hjson 子集**，不支持注释和省略引号。字段：`enabled`、`audit`、`context` 是布尔值；`timeoutMs` 是 1000–120000 的整数，默认 10000。关闭 enabled 可禁用 Hook；非法配置会禁用并提示。

项目初始化迁移为显式入口：`/rtl-init`（或 shell 命令 `rtl-init`）默认预览缺失目录和模板；`/rtl-init --apply` 先经 Pi UI 确认，shell 用户需显式运行 `rtl-init --apply --yes`。Apply 创建缺失目录和文件，包括项目根 `AGENTS.md`、Pi 目录指引、RTL 规范、filelist、Makefile、lessons-learned、`.rat/state` 私有状态目录及 EDA runner 模板；若已有根 `AGENTS.md`，只追加或更新 `RTL-DOTFILES` 标记段落，标记外文字保持原样，标记格式异常则拒绝修改。其他已存在路径跳过；`.rat/.gitignore` 忽略 RAT 运行状态。若 `rat_config.json` 和 `config.mk` 均不存在，初始化会仅通过 `PATH` 检测工具并创建这两个文件；只要其中任一已存在，就跳过首次配置生成。新建的项目脚本不会执行。预览和应用报告都会附加 `rtl-eda-check` 的远端工具可用性检测，不加载 `env_source`、不安装工具，也不启动 EDA 作业。需要刷新已有配置时，Pi 使用 `/rtl-eda-config --refresh` 并确认；Shell 使用 `rtl-eda-config --refresh --yes`。刷新会重新检测 PATH，同时保留 `rat_config.json` 中的用户字段和仍可用的可执行路径覆盖，重建 `config.mk`；`env_source` 只保留为文本，不会求值。`.claude/rules` 全局去重逻辑没有迁移到 Pi 环境。skill 激活不会自动写项目文件。

当前初始化缺口：没有迁移上游通过 `env_source` 加载 EDA 环境的行为；`env_source` 不会被自动执行。上游的全局 Claude 规则去重没有迁移。

## Hook 触发时机与脚本迁移

下表按上游 `hooks/hooks.json` 的注册时机映射到 Pi：

| 上游 Hook | 原触发时机 | Pi/远端实现时机 | 迁移的脚本动作 |
|---|---|---|---|
| `rtl-orchestrator-inject` | `SessionStart` | 每次用户 prompt 的 `before_agent_start`；路由规则仅首次注入 | RAT 标记项目注入阶段路由和流水线规则；每轮注入远端 worktree、当前 task、phase 与检查状态 |
| `rtl-audit-init` | `SessionStart` | Pi `session_start` 保存启动原因；首次 `before_agent_start` 确认远端 RAT 标记后初始化审计 | 在本地 JSONL 留故障备份，并将生命周期、skill、工具和委派元数据写入远端 `.rtl-workflow/audit/`；两端均不保存 prompt、Shell 命令或模型凭据 |
| `rtl-edit-tracker` | `PostToolUse: Edit/Write/Bash` | Pi `tool_call` 将 Bash 改送 SSH；Pi `tool_result` 记返回；远端 `write/patch/exec` 前后扫描文件指纹 | 跟踪远端文件变化；本地内置文件工具对 RTL/spec 路径阻止；手动 LazyVim 改动在下次扫描识别。RAT PPA loop 激活时，对扫描到的 RTL 变更按 `allowed_edit_scope` 匹配，越界路径加入状态问题和 `rtl-finish` 阻塞项 |
| `rtl-team-progress` | `PostToolUse: TaskUpdate` | `/rtl-task`、Shell `rtl-task`；subagent `tool_call/tool_result` | 更新任务状态和委派开始/结束记录；状态输出汇总 running/complete/failed 数，finish 检查仍运行的委派任务。Pi 没有上游 TaskUpdate/team-config 生命周期，因此不生成 Claude team-progress 文件 |
| `rtl-audit-spawn-complete` | `PostToolUse: TaskCreate` | `subagent` 工具调用前后 | 记录委派 Agent 名称、tool call ID 和成功/失败，不记录任务 prompt |
| `rtl-phase-state-bootstrap` | `PreToolUse: Skill` | Pi 扩展后展开的 skill 在 `before_agent_start` 被识别后 | 按 phase registry 写 `.rtl-workflow/phase_state`；加载 upstream iron/open 路径；P4 rapid/P5A/P5B 模板状态初始化和 P5A→P5B 新鲜度检查 |
| `rtl-skill-activation` | `PreToolUse: Skill` | 同一 `before_agent_start` skill 识别点 | 自动加载 registry 中 completion criteria、记录激活、报告 setup/上游 artifact 提醒 |
| `rtl-spawn-context` | `PreToolUse: TaskCreate` | Pi `tool_call` 匹配固定的 `subagent` 工具名 | 在 single/tasks/chain 的子任务 prompt 追加远端项目、worktree、task contract 和回报格式；`pi-agent-mappings.json` 将本地 profile 映射到上游 Agent→Skill→phase，并注入 phase artifact/iron/open 路径 |
| `rtl-audit-subagent` | `SubagentStart` / `SubagentStop` | `subagent` 的 `tool_call/tool_result` | 记聚合委派调用开始和结束；Pi 未暴露每个 child 的独立生命周期事件 |
| `rtl-verify-stop-gate` | `Stop` | 每次 `agent_end` 显示状态；显式 `/rtl-finish` 检查 | RTL 变化使旧检查指纹失效；无当前检查时 finish 返回缺项和非零码 |
| `rtl-p6-cascade-gate` | `Stop` | 远端扫描发现 RTL 变化后、`agent_end` 状态注入及 finish | Phase 6 review 变旧时要求更新 review 文档并重新登记 |
| `rtl-skill-completion-gate` | `Stop` | `before_agent_start` 自动激活 criteria；`agent_end` 与 `/rtl-finish` 提醒 | 逐项记录 skill criteria；完成前报告未满足项，不循环重试 |
| `rtl-coverage-exclusion-gate` | `Stop` | 覆盖率报告扫描于状态/finish；`/rtl-exclude` 发 Pi UI 确认 | 识别非标准排除，按 bin 记录人工确认及源码指纹 |
| `stop-gate` | `Stop` | 未启用自动恢复循环 | 原脚本会在 Autopilot/ultraloop/PPA loop 中阻止退出并要求继续/重试；按团队确定的交互策略不迁移这类无人值守循环 |

Pi 的 skill 识别使用 `before_agent_start` 收到的已展开 prompt 中 `<skill name=...>` 元数据；如果 Pi 改变该序列化形式，自动识别需随 Pi API 更新。orchestrator 提示现在包含上游的主要路由分类、phase policy、iron/open requirements 协议及 RTL coding conventions，并映射到当前实际安装的 Pi skill 名称。未移植的专用 skill 会明确提示使用近似 skill，不会调用不存在的上游 `/rtl-agent-team:...` 命令。路由和设计规则属于提示策略；Pi 扩展不会把它们变成强制阶段门禁。Pi Bash 工具现在默认经 `rtl-remote exec` 在远端运行；`rtl-*` 管理命令在本地执行；`/rtl-shell local` 是显式切回本地 shell。`!command` 同样默认远端。

## 入口

```bash
rtl-task alu --title 'ALU implementation' --owner fred --status running --require lint --require simulation
rtl-status
rtl-remote write -- rtl/alu.sv < /path/to/input
rtl-remote patch < /path/to/change.patch
rtl-remote workflow check --kind lint -- verilator --lint-only rtl/alu.sv
rtl-remote workflow check --kind simulation -- make sim
rtl-job start --kind simulation -- make sim
rtl-job --cwd /remote/project/path start --kind simulation -- bash coverage/run_rcc_vcs.sh
rtl-job status
rtl-job log JOB_ID --follow
rtl-job attach JOB_ID
rtl-job stop JOB_ID
rtl-remote workflow document docs/alu.md
rtl-skill rtl-p4-implement --require lint-pass
rtl-criterion lint-pass
rtl-skill-done
rtl-review p6
rtl-task alu --status done
rtl-phase review
rtl-phase done
rtl-finish alu
```

上述检查命令只在明确调用时执行。命令输出仍通过 SSH 返回；证据记录类型、任务、退出码和源码指纹，不保存命令参数或日志。请使用项目既有日志路径保存 EDA 输出。

扩展会拦截 Pi 内置 edit/write 工具对 RTL/spec 路径的本地写入，并提示使用 SSH 命令；这是路径规则提醒，无法拦截任意 Bash 自定义写文件命令。

本地 Pi 提供 `/rtl-task`、`/rtl-status`、`/rtl-finish`、`/rtl-init`、`/rtl-phase`、`/rtl-skill`、`/rtl-criterion`、`/rtl-skill-done`、`/rtl-review p6`、`/rtl-cascade-pass`、`/rtl-exclude`、`/rtl-worktree NAME`。`pi-skill-aliases.json` 将本地已安装的 Pi skill 名映射到上游 phase registry 名；激活时从上游 registry 加载 phase 和 completion criteria。RAT 标记项目会初始化 `.rtl-workflow/compliance-state.json`，记录对应 phase 的 upstream iron/open requirements 路径，并使旧 compliance 状态失效。激活 P4/P5/P6 skill 时，如果缺少对应上游 uArch/RTL/final-compliance 文档会发软提醒；未初始化项目也会发提醒，不阻止继续。上游带 completion criteria 的 Skill 会自动加载其所需条件，逐项用 `/rtl-criterion NAME` 记录后 `/rtl-skill-done` 结束；普通条件仍是 agent/用户显式声明，脚本不验证其语义真实性；compliance-pass 例外，只有当前 phase 的 compliance-state 之后生成的 compliance-report.json 且 verdict=PASS 才会自动满足。上游的自动重试/升级循环不迁移。阶段依次为 spec → design → implementation → verification → review → done；每次前进一个阶段。进入 review/done 前必须任务标记 done 且必需检查证据有效；`rtl-finish` 只在 done 阶段且所有检查通过时返回成功。回退阶段可重新规划。`/rtl-skill NAME` 记录当前源码版本上的 skill 激活。覆盖率报告表格中标为 `Unimplemented features` 或 `Ambiguous spec applicability` 的 bin 会被扫描；用 `/rtl-exclude BIN --reason '原因'` 逐项触发 Pi 确认，确认记录关联当前源码版本；源码改变后必须重新确认。切换后该扩展的 SSH Bash 路由、委派上下文、任务状态请求都使用所选 worktree；独立本地 shell 命令仍可明确传 `rtl-remote --worktree NAME ...`。

EDA 配置刷新命令：Pi 使用 `/rtl-eda-config` 查看当前检测结果，使用 `/rtl-eda-config --refresh` 预览并确认刷新；Shell 使用 `rtl-eda-config` 查看，或 `rtl-eda-config --refresh --yes` 刷新。

## VMware 异步任务

`rtl-job start [--kind KIND] -- PROGRAM [ARGS...]` 通过直接 SSH 在远端 VMware 的 tmux 会话中启动长任务，并立即返回 `job_id`，不会等待 EDA 命令结束或扫描整个仓库。随后可用 `rtl-job status [JOB_ID]` 查看状态、`rtl-job log JOB_ID [--follow]` 查看输出、`rtl-job attach JOB_ID` 重新接入交互终端，或 `rtl-job stop JOB_ID` 向任务发送 Ctrl-C。命令默认在 `RTL_PROJECT_ROOT` 执行；使用 `rtl-job --worktree NAME ...` 可选远端 worktree，或用 `rtl-job --cwd ABSOLUTE_PATH ...` 指定另一个远端 Git 工作目录。对这类独立项目，后续 workflow 查询也传相同路径，例如 `rtl-remote --cwd ABSOLUTE_PATH workflow status`。对需要进入 workflow 门禁的检查，启动时传入 `--kind simulation`、`--kind lint` 等类型；管理器会在启动时保存 task 与源码指纹，在结束时用真实退出码和新指纹登记 evidence。非零退出仍会登记为失败；运行期间源码改变则标记为不稳定，不满足 fresh check 门禁。不传 `--kind` 的普通长任务不会登记检查证据。

任务日志和状态保存在 VMware 用户私有目录 `~/.local/state/rtl-dotfiles/jobs/`，不会写入项目仓库或 Git。任务进程和 tmux 会话均在 VMware 上运行，因此关闭本地 Herdr、Pi 或 SSH 连接不会结束任务。VMware 需要安装 tmux；`rtl-connect --sync-only` 会同步并安装 `rtl-job`。tmux 不负责跨 VMware 重启恢复任务；长时间无人值守且需要重启恢复或资源排队时应使用团队 EDA 调度器。

## 状态和限制

- `rtl-remote write/patch/exec` 之后扫描内容；失败但部分修改的 exec 也会记录变化。直接 SSH/LazyVim 编辑在下次状态查询中识别。
- RAT `state/ppa-loop-state.json` 为 `mode: ppa-loop` 时，扫描到的 `.sv/.svh/.v/.vh` 文件会按 `allowed_edit_scope`（含递归 `**` glob）检查；范围外路径会保留在 workflow 状态中，直至 PPA loop 结束，并使 `rtl-finish` 不通过。此项只能在发现文件变化后告警/门禁，不能撤销或预先阻止任意远端 Bash 写入。
- 指纹覆盖 Git 跟踪文件和未忽略的未跟踪文件、以及 HEAD。忽略的仿真产物不参与；项目应将 build/log/output 加入忽略规则。被忽略的源码需纳入 Git 跟踪。扫描大型项目可能需要增大 timeoutMs。
- 检查必须成功、执行过程中内容不变、与当前指纹及任务一致才有效。改变源码或 HEAD 会使旧证据失效。已登记的文档同样需要重新登记。
- 默认任务要求 simulation，可通过重复 `--require` 设置所需类型。任务状态 done 不等于已验证；finish 独立检查并在缺项时返回 3。
- `.rtl-workflow/` 应加入远端项目 `.gitignore`，不要提交给团队。该目录含私有项目状态。状态文件原子更新，锁串行化辅助脚本操作；编辑器不使用锁，因此执行检查时应避免并发编辑。
- 审计仅在远端 RAT 项目记录随机会话 ID、时间、Agent 生命周期、skill 名称、工具类型和委派 Agent 名称；远端私有日志位于 `.rtl-workflow/audit/`，本地 JSONL 是 SSH 故障时的备份。两端均不保存 prompt、Shell 命令、模型凭据或 EDA 日志。远端按最近 10 个会话及 50 MiB 上限清理旧会话；本地保留策略由 `RTL_AUDIT_MAX_SESSIONS` / `RTL_AUDIT_MAX_SIZE_MB` 控制。
- RTL 修改后若已有 Phase 6 review 文件，会提示复审；使用 `rtl-review p6` 完成登记，且要求 review 文档在修改后更新。`docs/phase-1-*/phase-2-*/phase-3-*` 规格改变且项目已有 RTL 时会标记级联影响；验证报告必须晚于规格文件并含独立 `Verdict: PASS` 行，使用 `rtl-cascade-pass PHASE --report PATH` 登记。两者都只提醒并影响 `rtl-finish`，不会直接阻止 Pi 退出。
- 不阻止 Pi 退出、不自动重试、不自动执行 EDA。阶段转换和 `rtl-finish` 会拒绝不完整状态，但不会锁住 Pi 会话。Pi 的通用 API 没有子 Agent 的独立生命周期事件；本地审计只记录名称像 subagent/delegate 的工具调用与结果，不能证明子进程内部是否完成。文档登记只是记录，不代表文档内容已人工审阅。

## 上游 Hook 对应关系

| 功能 | 本次实现 |
|---|---|
| orchestrator-inject / spawn-context | 本地 before_agent_start 注入远端项目、任务、证据状态 |
| audit-init / spawn-complete | 本地备份与远端 RAT 项目私有审计；不冒充子 Agent 事件 |
| edit-tracker | SSH write/patch/exec 后扫描；status 识别手动修改；PPA loop 对照 allowed_edit_scope 报告越界 RTL 文件 |
| team-progress / phase-state-bootstrap / skill-activation | 显式 task/status/phase/skill 命令，每 worktree 独立状态 |
| verify-stop-gate / skill-completion-gate | 检查证据和 skill completion criteria 进入 finish 提醒及退出码，不阻止 Pi 会话退出 |
| p6-cascade-gate / spec-cascade | RTL 修改后提醒 P6 复审；上游规格修改后等待新鲜 PASS 报告 |
| coverage-exclusion-gate / stop-gate | Pi UI 明确确认、按源码版本记录审批；无自动审批或恢复循环 |
