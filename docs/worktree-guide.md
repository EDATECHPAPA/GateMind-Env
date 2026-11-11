# Git worktree 入门：在 Pi 和 VMware 中怎么用

多人和 Pi subagent 如何分工、配置及交接，见 [Pi RTL 团队协作和成员配置](team-collaboration.md)。

你可以先只使用默认项目目录，完成 RTL 工作并不要求先创建或切换 worktree。如果你没有主动选择过，Pi 的 `/rtl-worktree` 默认指向本机配置中 `RTL_PROJECT_ROOT` 对应的 VMware 目录。本机独立的 `rtl-remote` 和 `rtl-job` 命令没有指定目标时也使用该目录。

## 1. worktree 是什么

Git worktree 是同一个 Git 仓库的另一个工作目录。每个目录可以检出不同的分支，拥有各自的文件和未提交修改，同时共享仓库的提交历史和 Git 对象。

例如，下列路径只是示意，实际路径由 VMware 上的 Git 和 gwq 决定：

```text
VMware
├── rcc/                  默认项目目录，分支 main
├── rcc-fix/              同一仓库的 worktree，分支 fix/reset
└── rcc-verification/     同一仓库的 worktree，分支 feature/verify
```

在 `rcc-fix/` 修改文件，不会自动改写 `rcc/` 中的文件。提交仍属于同一个 Git 仓库，可以按团队流程合并。worktree 提供并行工作的隔离，但分支合并时仍可能发生冲突；一般同一分支不能同时检出到多个 worktree。

**普通文件夹不一定是 worktree。** 例如 `titan001` 可能只是一个存放项目的文件夹；只有它本身是 Git 工作目录，并且属于配置的仓库，才能作为该仓库的 worktree 使用。文件夹名称也不一定是 gwq 可识别的 worktree 名称。

## 2. 不切换时会怎样

本机配置 `~/.config/rtl-dotfiles/team.env` 中的 `RTL_PROJECT_ROOT` 定义默认远端项目。若它指向 `/home/RD/ryan/workspace/titan001/TITAN001_RCC_Design_Spec_v1.0`，默认操作就针对该目录；这是示例，请以你自己的配置和命令输出为准。

在**本机终端**查看默认目标：

```sh
rtl-remote status
```

输出中的 `Project:` 是本次命令使用的远端目录。进入该目录查看 Git 情况：

```sh
rtl-remote exec -- git status --short --branch
rtl-remote exec -- git worktree list
```

第二条列出的目录和分支是 Git 已登记的 worktree。执行这些命令只查询，不会切换目录或分支。

在 **Pi 输入框**输入 `/rtl-status` 可查看 Pi 当前目标的项目路径；输入 `/rtl-worktree`（不带名称）会把 Pi 的目标恢复到默认项目，再通过 `/rtl-status` 确认。

## 3. 什么时候需要 worktree

一个人顺序处理一个任务时，默认项目目录通常就足够。以下情况可以考虑额外 worktree：同时修改两个功能、在修复问题时保留另一项未提交工作，或多个 agent 并行修改不同任务。每个任务在自己的目录和分支中工作，减少互相覆盖文件的机会。

worktree 不是备份，也不是自动合并：未提交修改需要在对应目录中管理；完成后仍要检查、提交并通过团队 Git 流程合并。

## 4. 查看或创建 worktree

本项目使用 VMware 上的 `gwq` 管理额外 worktree；需要先安装 gwq，见 [远端 gwq 说明](../remote/docs/gwq/README.md)。在**本机终端**执行：

```sh
rtl-remote worktree list
```

如果需要一个新分支和 worktree，可执行：

```sh
rtl-remote worktree add --new feature/rcc-fix
rtl-remote worktree list
```

创建会改变远端 Git 工作区；先检查分支名和项目是否正确。`--existing` 则用于已有分支：

```sh
rtl-remote worktree add --existing feature/review
```

只有已经存在的分支才适用 `--existing`。如果 gwq 未安装、名称不存在或分支已在其他 worktree 检出，先根据报错处理；不要用普通 `mkdir` 代替 Git worktree 创建。

## 5. 选择 worktree 与确认位置

在 **Pi** 中，使用 gwq 可识别的名称选择：

```text
/rtl-worktree feature/rcc-fix
/rtl-status
```

确认状态显示的项目路径是期望的 worktree。Pi 的选择只影响该 Pi 会话；它不会改变你另开终端的目录，也不会自动改变独立本机终端命令的目标。

在**本机终端**执行一次指定 worktree 的命令：

```sh
rtl-remote --worktree feature/rcc-fix status
rtl-job --worktree feature/rcc-fix start --kind simulation -- make sim
```

上面的 `make sim` 是示例，实际项目要换成自己的仿真命令。查询任务时也应传同一个 `--worktree` 和启动时返回的 job ID。要进入远端交互 shell，可用 `rtl-connect --worktree feature/rcc-fix`；它会先同步远端配置，再连接到该 worktree。输入 `pwd` 和 `git status --short --branch` 确认位置和分支。

Pi 中输入不带参数的 `/rtl-worktree` 可恢复默认目标。独立本机命令去掉 `--worktree` 也使用默认项目。已有的 shell 或运行中的 job 不会因为这项选择而移动。

## 6. 与 workflow 的关系

每个项目目录或 worktree 的 `.rtl-workflow/` 记录该位置的任务和检查状态。切换后看到 `No task selected` 可能是因为这个 worktree 尚未创建或选中 task；先用 `/rtl-status` 确认项目路径，再决定是否创建 task。仿真检查和 job 应在目标目录启动并在同一目标目录查询。

`Completion checks satisfied` 只说明当前列出的门禁问题已满足；任务是否完成仍以 workflow 状态和 `/rtl-finish` 为准。完整流程见 [Pi RTL 工作流](pi-rtl-workflow.md)。
