# Pi RTL 工作流全流程

本文说明 Pi、`rtl-*` 本机命令、VMware workflow 状态和 EDA job 如何配合。它面向日常使用；节点测试见 [`tests/test_rtl_workflow.py`](../tests/test_rtl_workflow.py)。

如果这是新工作站，先完成[环境搭建向导](setup-guide.md)中的本机和 VMware 配置，再按本文创建 task、调用 skill 和运行检查。本文不替代安装与 SSH 配置步骤。

## 先分清两种阶段

workflow 同时记录两种不同的进度：

1. **Task 生命周期**：`spec → design → implementation → verification → review → done`。它表示这项工作当前走到哪一步。每次只能前进一个阶段。
2. **RTL 设计阶段**：Phase 1 规格研究、Phase 2 架构、Phase 3 微架构、Phase 4 RTL 实现、Phase 5 验证、Phase 6 设计评审、可选 Phase 7 探索。它由 `phase-registry.json` 中的产物路径和 skill 映射描述。

Task 阶段是 workflow 状态；设计阶段是产物与 skill 的路线。它们有关联，但不是同一套编号，也不会自动一一推进。

## 运行位置

| 操作 | 在哪里运行 | 用途 |
|---|---|---|
| Pi 对话和 skills | 本机 | 分析任务、选择并执行对应 skill |
| `rtl-task`、`rtl-next`、`rtl-status` 等客户端 | 本机 | 通过 SSH 读写 VMware 上的 workflow 状态 |
| RTL 文件、脚本和 EDA 工具 | VMware 当前项目/worktree | 保持远端 checkout 为源码来源 |
| `rtl-job` 管理器 | 本机发起，VMware 执行 | 在 VMware tmux 中运行长任务并登记证据 |

Pi 的 Bash 默认经过 SSH 指向远端。以 `rtl-job` 开头的命令会由本机客户端接管，再在 VMware tmux 中启动。不要把 `rtl-job` 包进 `bash -lc` 或 `rtl-remote exec`。

Pi 中的 `/rtl-*` 扩展命令会给出明确反馈：结果显示为 UI notification，并保留在编辑器上方，同时更新底部状态栏；成功、提醒、取消和错误都使用同一反馈路径。无 UI 模式下会输出到标准错误。反馈不会作为聊天消息追加。Pi 会保留最近一次 RTL 反馈，后续 RTL 命令会更新它。同一个 task ID 再次执行 `/rtl-task` 是重新选中/更新该 task，不会启动仿真。

首次配置或更新 workflow 工具时，在**本机 GateMind-Env 仓库**执行：

```bash
./scripts/install-local.sh
./scripts/rtl-connect --sync-only
```

修改 Pi extension 后重启 Pi，使它重新载入本机 extension。只更新远端 Python workflow 或 EDA helper 时，使用 `rtl-connect --sync-only` 同步。

## 一次任务的完整路径

```mermaid
flowchart TD
    A[选择 VMware worktree] --> B[创建 task 和检查要求]
    B --> C[rtl-next 检查产物并推荐 skill]
    C --> D[按推荐 skill 分析和实现]
    D --> E[登记 skill criteria 与阶段产物]
    E --> F{需要 EDA 检查?}
    F -- 短检查 --> G[rtl-remote workflow check]
    F -- 长检查 --> H[rtl-job start --kind ...]
    G --> I[检查退出码和源码指纹]
    H --> I
    I --> J[更新 task 阶段]
    J --> C
    I --> K[rtl-finish]
```

### 1. 选择 worktree

如果没有并行任务，可以直接使用默认项目，无需切换。worktree 的概念、如何确认当前目录和切换方式见 [Git worktree 入门](worktree-guide.md)。下方名称仅为示例，必须是 gwq 已识别的 worktree 名称；普通文件夹名不一定适用。

在 Pi 中选择本次要处理的远端目录：

```text
/rtl-worktree titan001
```

不传名称可回到默认项目。检查状态时，Pi 会显示当前选中的远端路径。不同 worktree 有各自的 `.rtl-workflow/` 状态。

### 2. 创建 task

```text
/rtl-task rcc-regs --title "完成 RCC 寄存器仿真验证" --require simulation
```

Task 保存 ID、标题、负责人、状态、当前 Task 阶段和必需检查类型。没有指定 `--require` 时默认要求 `simulation`。创建 task 不会启动仿真。

从本机 shell 执行时也可运行：

```bash
rtl-task rcc-regs --title '完成 RCC 寄存器仿真验证' --require simulation
```

### 3. 查询下一步

```text
/rtl-next
```

`rtl-next` 是只读建议器，会返回当前 task、Task 阶段、建议动作、对应 skill，以及缺少的必需产物或检查。它不会自动改 RTL、推进 task 阶段或启动 EDA。

推荐逻辑依次检查当前 Task 阶段所覆盖的设计产物，再检查需要的新鲜检查证据。主要 skill 对应关系如下：

| 设计阶段 | 建议的 Pi skill | 典型工作 |
|---|---|---|
| Phase 1 | `rtl-spec-research` | 阅读规格、分类约束、梳理未决需求 |
| Phase 2 | `rtl-architecture` | 建立模块边界、接口和架构方案 |
| Phase 3 | `rtl-microarchitecture` | 定义状态机、时序、复位和微架构细节 |
| Phase 4 | `rtl-implementation` | 编写或修改 RTL、做单元级实现检查 |
| Phase 5 | `rtl-functional-verification` | 规划和分析功能验证；实际工具调用使用 `rtl-eda-execution` |
| Phase 6 | `rtl-system-design-note` | 汇总设计评审和系统级说明 |
| Phase 7（可选） | `rtl-design-space-exploration` | 比较替代设计并记录权衡 |

实际 skill 名称和所需产物以 `local/pi/agent/skills/` 和 `remote/workflow/phase-registry.json` 为准。`rtl-next` 根据登记的路径判断文件是否存在，不会判断文档内容是否充分。

若没有 active task，建议先创建 task，并用 `rtl-flow-coordination` 做范围与步骤规划。若报告缺少 `specs/` 等必需路径，应先确认项目规格实际放在哪里，并补齐或调整项目产物；不要只为了让状态变绿而创建空文件。

### 4. 调用并登记 skill

让 Pi 使用建议的 skill 完成该节点工作。例如：“请按 `rtl-spec-research` skill 检查本项目规格，并按要求产出 Phase 1 文件。”

工作流登记命令是：

```text
/rtl-skill rtl-spec-research
```

`/rtl-skill NAME` 负责在远端 workflow 中记录 skill 激活、phase 和 completion criteria；它本身**不加载 skill 指令，也不代表工作已经完成**。不要省略 `NAME`。

skill 工作完成后，逐项登记真实完成的条件：

```text
/rtl-criterion spec-analysis-complete
/rtl-criterion artifacts-written
/rtl-skill-done
```

具体 criterion 由该 skill 的 registry 配置决定。它们是显式完成声明，脚本不对语义真实性做自动证明。

### 5. 推进 Task 阶段

阶段命令：

```text
/rtl-phase design
/rtl-phase implementation
/rtl-phase verification
/rtl-phase review
/rtl-phase done
```

每次只能推进一级。进入 `review` 或 `done` 前，当前 task 的所有必需检查必须有新鲜、稳定且退出码为 0 的证据，并且 task 状态必须先设为 `done`：

```text
/rtl-task rcc-regs --status done
```

阶段转换检查的是 workflow 明确实现的规则；`rtl-next` 提到的阶段产物主要用于建议，并非所有产物都由 `rtl-phase` 强制阻挡。

### 6. 运行短检查或长 EDA job

短检查直接登记退出码和源码指纹：

```bash
rtl-remote workflow check --kind lint -- verilator --lint-only rtl/rcc_top.sv
```

可能运行较久的仿真或综合使用 `rtl-job`：

```bash
rtl-job start --kind simulation -- bash coverage/run_rcc_vcs.sh
```

命令会立即返回 `job_id`。随后查询：

```bash
rtl-job status JOB_ID
rtl-job log JOB_ID --follow
```

job 结束后，workflow 记录真实退出码、开始时的 task 和源码指纹。证据只有在任务成功、运行期间受跟踪的源码未变化、且仍对应当前 task 时才算 fresh。生成目录（例如 `coverage/runs/`、VCS `csrc/`）不算源文件变化。若在运行期间修改 RTL，检查会被标为不稳定，需修正后重跑。

`rtl-job status` 的 `evidence=registered` 表示登记流程执行了；随后仍应使用 `/rtl-status` 确认 `fresh checks` 中出现对应检查类型。

### 7. 查看状态和完成任务

```text
/rtl-status
/rtl-finish rcc-regs
```

`/rtl-status` 显示当前 task、阶段、fresh checks、委派数量和未满足项。`Completion checks satisfied` 表示当前列出的门禁问题为空，不一定表示 task 状态已经设为 `done`。最终以 `/rtl-finish` 为准；它要求 task 阶段为 `done`、task 状态为 `done`，并且必需检查仍是当前且成功。

## 委派与常见警告

Pi subagent 开始和结束时会把委派记录到远端 workflow。关闭 Pi 或中断会话后，如果结束回调没有运行，状态中可能留下 `Delegated task still running`。先确认子任务确实已结束，再将遗留记录关闭：

```bash
rtl-remote workflow delegate-end 'CALL_ID' --failed
```

`failed` 记录会留在历史里，但不再计入运行中委派。不要在子任务还运行时关闭记录。

常见提示解释：

| 提示 | 含义 | 处理方式 |
|---|---|---|
| `No task selected` | 当前 worktree 没有 active task | 用 `/rtl-task ID --title ...` 创建或选择 task |
| `Missing current check: simulation` | task 要求仿真，但当前源码版本没有 fresh 仿真证据 | 用 `rtl-job start --kind simulation -- ...` 实际运行并检查日志 |
| `Delegated task still running` | workflow 没收到该委派的结束记录 | 核实子任务已结束后登记完成或失败 |
| `rtl-workflow ... invalid choice: 'next'` | VMware helper 版本旧 | 本机 GateMind-Env 仓库运行 `./scripts/rtl-connect --sync-only` |
| `rtl-workflow is not installed`（从 `rtl-job` 启动时） | VMware 上的 workflow 链接不可执行或没有同步 | 同步 `rtl-connect --sync-only`；安装脚本会设置执行权限 |
| UTF-8 surrogate 编码错误 | Git 文件名含非 UTF-8 字节，JSON 输出未转义 | 更新到使用 ASCII 转义的 workflow helper |
| `rtl-workflow skill` 缺少 name | 调用了不带参数的 skill 登记命令 | 使用 `/rtl-skill <skill-name>` |

## RCC 示例：从 task 到 fresh 仿真证据

```text
/rtl-worktree titan001
/rtl-task rcc-regs --title "完成 RCC 寄存器仿真验证" --require simulation
/rtl-next
```

按建议的 skill 和项目输入开展工作后，在本机 Pi 中启动远端仿真：

```bash
rtl-job start --kind simulation -- bash coverage/run_rcc_vcs.sh
```

等待 job 退出并检查日志，再确认：

```text
/rtl-status
```

成功时应看到 `simulation` 出现在 fresh checks 中。仿真通过不会自动把 task 标记为 done，也不会替代后续 review。

## 自动化节点测试

测试通过真实 `rtl-workflow.py` 命令行接口运行。每个测试创建隔离的临时 Git 项目，不连接 VMware，也不运行 VCS/其他 EDA 工具。

| 流程节点 | 自动化覆盖 |
|---|---|
| Task 创建/选择 | ID、标题、状态和 required check |
| `rtl-next` | 缺少 Phase 1 产物时的推荐；产物齐备后的下一 skill |
| Skill 与 criterion | 激活、逐项完成、未完成时阻止 `skill-done` |
| Phase 转换 | 拒绝跳阶段；没有 fresh 检查时拒绝进入 review |
| 异步检查 | 成功 job 产生 fresh evidence；源码变化时证据失效 |
| EDA 输出与编码 | 覆盖率/VCS 生成物不会让证据变 stale；非 UTF-8 Git 文件名可安全写入状态和 JSON |
| Delegation | running 计数以及 failed 后解除运行中门禁 |
| Phase 6 review | 必需评审文档缺失时拒绝登记，文档齐备时成功 |
| Finish | 缺条件时返回失败；条件齐备后通过 |

运行命令：

```bash
python3 -m unittest discover -s tests -v
```

以上测试覆盖 workflow 后端的状态接口；Pi UI、SSH 连接和真实 EDA 工具不在这组本机隔离测试范围内。
