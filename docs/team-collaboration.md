# Pi RTL 团队协作和成员配置

本文讲两种协作：多位工程师一起工作，以及一位工程师用 Pi 委派多个 subagent。两者都以 VMware 上的项目为工作位置，由负责人明确任务边界、验证要求和交付内容。

阅读顺序：先完成[环境搭建](setup-guide.md)，再了解 [worktree](worktree-guide.md)，然后按本文组织协作；task、skill 和阶段命令的完整说明见 [Pi RTL 工作流](pi-rtl-workflow.md)。

## 1. 团队怎么分工

| 角色 | 要做的事 | 交付给其他人的信息 |
| --- | --- | --- |
| 负责人 | 确定目标、规格版本、接口、任务边界、分支和验收要求；协调集成 | 任务说明、基线提交、负责人、需运行的检查 |
| RTL 成员 | 按分配范围修改 RTL 和相关文件 | 分支、提交、变更文件、设计决定及未解决问题 |
| 验证成员 | 设计测试、运行仿真、分析失败和覆盖率 | 测试命令、源码版本、job ID、日志、结果和缺口 |
| 评审成员 | 依据规格和实际变更做设计、代码或验证评审 | 评审结论、问题位置、阻塞项和建议 |

一个人可以承担多个角色；表中的角色是建议分工，工具不会自动分配人员或保证任务完成。接口、文件边界和验收条件要由团队明确，避免两个人同时修改同一文件却不知道。

## 2. 负责人先准备什么

**目的**：让所有成员基于相同的项目和约定工作。

1. 确定 VMware 主机、每人的登录账号、项目 Git 仓库和团队使用的基线分支或提交。确认每个账号对自己的项目目录有相应访问权限，能够访问所需 EDA 工具和 license。
2. 确定项目规格、文件布局、仿真命令、工具版本和结果保存位置。具体 EDA 环境由 VMware 管理员按站点配置。
3. 确定并行任务的负责人、worktree/分支、修改范围、依赖关系、检查类型和交付时间。若多人使用同一个 Git 仓库的共享目录，还需确认目录权限及谁负责管理它。
4. 在共享任务系统或团队约定的文档中记录分工、分支、提交、日志和评审结果。`.rtl-workflow/` 是各项目目录的本地工作流状态，并非跨 worktree 的团队看板，也不会自动把证据汇总到其他成员的目录。

## 3. 每位工程师如何配置

**目的**：每个人的本机 Pi 能连接到自己的 VMware 用户环境，并知道目标工程在哪里。

下面以成员 `alice` 配置自己的电脑为例。`192.168.1.50`、`alice` 和项目路径都是示例，须替换为管理员提供的实际信息。

### 3.1 确认本机软件和仓库

在**成员自己的本机终端**执行：

```sh
command -v pi git ssh rsync python3
cd /实际的/GateMind-Env
pwd
```

每个已安装命令应显示路径；缺失的软件先按团队方式安装。`cd` 要指向包含 `scripts/setup.sh` 的 GateMind-Env 仓库。Herdr 是可选的，Pi 和 Herdr 程序由团队批准的方式安装，安装向导负责链接配置。

### 3.2 配置 SSH 并确认远端项目

在**本机**用文本编辑器打开 `~/.ssh/config`，按管理员提供的信息增加一段（已有内容请保留）：

```sshconfig
Host eda-vmware-alice
    HostName 192.168.1.50
    User alice
    Port 22
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

`Host` 是自己起的别名；`HostName`、`User`、端口和密钥路径填实际值。如果团队使用其他认证方式，按管理员要求配置。保存后从**本机**连接：

```sh
ssh eda-vmware-alice
```

连接后在 **VMware** 执行下面的命令。第一条 `cd` 改成负责人分配的、已经存在的项目路径：

```sh
whoami
cd /home/alice/work/rcc
pwd
git rev-parse --show-toplevel
exit
```

记录 `pwd` 输出的绝对路径，后续填入向导。`whoami` 应是分配给自己的 VMware 账号；`git rev-parse` 应显示预期的 Git 项目。`exit` 返回本机。若 SSH 连接失败，先检查主机地址、账号、端口及认证；若 `cd` 失败，请负责人确认项目是否已准备好以及访问权限。

### 3.3 逐项填写安装向导

回到**本机 GateMind-Env 仓库目录**运行：

```sh
./scripts/setup.sh local
```

例如 alice 在第 3.2 步确认项目是 `/home/alice/work/rcc`，向导可以这样填写：

```text
SSH host alias [...]: eda-vmware-alice
Remote RTL project path [...]: /home/alice/work/rcc
Remote dotfiles sync path [...]: /home/alice/.local/share/rtl-dotfiles
Ghostty profile [none/team/typecraft] [...]: none
```

方括号中是已有默认值，直接按 Enter 会保留它；第一次配置时请检查并替换含 `CHANGE_ME` 的示例路径。dotfiles 路径是 VMware 上存放工具配置的目录，项目路径是 RTL 源码目录。多人使用各自 VMware 账号时，通常每人使用自己 home 下的 dotfiles 路径。

向导会生成本机的 `~/.config/rtl-dotfiles/setup.hjson` 和 `team.env`。它们保存该成员的连接设置；`team.env` 不是成员名单。下次要修改账号或路径，重新运行 `./scripts/setup.sh local` 并重新填写。检查本机命令是否可见：

```sh
command -v rtl-connect rtl-remote rtl-status rtl-job
```

若找不到，确认本机 `~/.local/bin` 已加入 `PATH`，再重新打开终端。

### 3.4 同步远端并检查 EDA

在**本机仓库目录**执行：

```sh
./scripts/setup.sh remote
```

查看检查报告，在 `Sync remote dotfiles ... [y/N]` 提示输入 `y` 并回车。完成后仍在**本机终端**执行：

```sh
rtl-remote status
rtl-remote eda-check
```

第一条的 `Project:` 应与第 3.2 步确认的目录一致；第二条检查远端 EDA 工具和 license 变量状态。工具路径存在只表明可执行文件可见，license 和仿真能力还需要项目最小检查。缺少 VCS、Verdi 或 tmux 等项目所需工具时，按[环境搭建指南的 EDA 部分](setup-guide.md#6-eda-工具与环境变量)与管理员确认。

### 3.5 检查 Pi

重启本机 Pi，在 **Pi 输入框**输入：

```text
/rtl-status
```

状态应显示刚才确认的远端项目；`No task selected` 表示当前目录还没有选中的任务。如果命令不识别，检查 `~/.pi/agent/extensions` 的安装链接并重启 Pi；如果远端 helper 缺失或版本过旧，在本机仓库运行 `./scripts/rtl-connect --sync-only`。后续如何创建 task 和使用 skill，见 [Pi RTL 工作流](pi-rtl-workflow.md)。

## 4. 两位工程师并行：一个示例

假设负责人安排 A 修改 RCC RTL，B 编写验证。以下名称、路径和命令均为示例。

1. **约定基线和边界**。负责人记录同一基线提交，例如 `BASE_COMMIT`，并约定 A 修改 RTL、B 修改 testbench；共同接口或规格变化先沟通。两人各有任务 ID、验收标准和分支。
2. **准备独立工作目录**。若两人对同一个远端 Git 仓库具有适当权限，按团队约定创建各自 worktree；例如在本机终端执行：

   ```sh
   rtl-remote worktree add --new feature/rcc-rtl
   rtl-remote worktree add --new feature/rcc-test
   rtl-remote worktree list
   ```

   创建前先确认当前仓库、基线和分支。worktree 从当前仓库状态创建；需要从指定基线开始时，先按团队 Git 流程确认基线。若每个人使用各自独立的远端 clone，则各自配置自己的 `RTL_PROJECT_ROOT`，并用 Git 分支/远程仓库共享提交；不能假设一个 clone 中的 gwq 名称会出现在另一个 clone 中。
3. **各自选择目录**。A 在 Pi 输入 `/rtl-worktree feature/rcc-rtl`，B 输入 `/rtl-worktree feature/rcc-test`，随后各自执行 `/rtl-status`，确认项目路径。使用独立 clone 时可直接使用各自默认项目，不必切换到示例名称。
4. **各自登记任务**。例如 A 输入 `/rtl-task rcc-rtl --title "修改 RCC RTL" --require simulation`，B 输入 `/rtl-task rcc-test --title "验证 RCC 寄存器" --require simulation`。再输入 `/rtl-next` 查看建议。任务状态按工作目录记录，不会自动在双方目录同步。
5. **实现和验证**。成员在自己的目标目录完成工作。长任务在本机终端指定目标，例如 `rtl-job --worktree feature/rcc-test start --kind simulation -- bash coverage/run_rcc_vcs.sh`。脚本必须在所选目录存在；记录返回的 job ID，并用同样的 `--worktree` 查询日志和状态。Pi 中选择的 worktree 不会自动传给独立终端。
6. **交接和集成**。各成员提交或按团队约定提供变更，报告分支与提交、检查命令、退出码、日志和未解决项。负责人按团队 Git 流程评审、合并，并在集成后的源码版本上运行需要的检查。单个 worktree 的成功记录不自动证明合并后的版本通过。

## 5. Pi subagent 如何协作

Pi 主会话负责给 subagent 说明目标、范围、项目/worktree、输入、可修改文件和验收方式。适合并行的例子是一个 subagent 分析规格，另一个只读评审验证计划；如果多个 subagent 要改文件，先分清文件范围，并按需要为并行修改准备独立工作目录。

当前扩展会给识别到的 `subagent` 调用附加远端项目、worktree 和任务上下文，并登记委派开始/结束。**默认继承父会话选择的 worktree，不会自动为每个 subagent 创建独立 worktree**。自动登记的是调用层面的记录，不能代替检查 subagent 的实际产出。子任务报告应包含修改文件、运行过的命令、结果和剩余问题；主会话负责核对和集成。

如果 `/rtl-status` 显示 `Delegated task still running`，先确认相关子任务已结束；会话中断可能留下未关闭记录。处理遗留记录的方法见 [workflow 委派与常见警告](pi-rtl-workflow.md#委派与常见警告)。不要把仍在执行的任务提前登记为结束。

## 6. 每次交接至少写什么

可复制以下模板到团队已有的任务或评审记录中：

```text
任务 / 负责人：
项目路径 / worktree / 分支：
基线提交 / 本次提交：
修改文件与内容：
检查命令 / job ID / 退出码：
日志和波形路径：
结果、未覆盖范围和已知问题：
需要接收方做的事：
```

交接中的检查结果应对应具体源码版本；日志或 job ID 不能单独证明新合并后的代码已通过验证。每个成员完成任务后，负责人还需要检查接口一致性和集成结果。
