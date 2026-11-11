# Pi + VMware RTL 环境搭建指南

本项目分成两部分：本地工作站运行 Pi、Herdr 和 Ghostty；远端 VMware EDA Linux 保存 RTL/UVM 源码，并运行 LazyVim、LSP、仿真和 EDA 工具。统一入口是 `scripts/setup.sh`。

## 按顺序搭建：目的、方法和检测

首次搭建按下面七步执行。每一步通过检测后再进入下一步。文中的“本机”是运行 Pi 的电脑；“VMware”是通过 SSH 连接的 EDA Linux。实际主机名和路径按你的环境填写，示例值不需要照搬。

### 第 1 步：确认本机基础软件

**目的**：让本机能够运行安装脚本、Pi 并连接 VMware。

**方法（本机）**：在 GateMind-Env 仓库目录执行：

```sh
pwd
command -v bash git ssh rsync python3 pi herdr
```

**检测**：每个已安装命令应显示路径。`pi` 和 `herdr` 找不到时按团队方法安装；基础命令缺失时可运行 `./scripts/setup.sh local`，向导会报告缺少的组件，并在支持的系统上询问是否安装基础包。

### 第 2 步：确认 VMware 账号和项目路径

**目的**：确定后续命令进入哪个远端用户、哪一个 RTL 工程。

**方法（本机）**：按[第 2 节](#2-ssh-主机该怎么填)配置 SSH 别名后执行：

```sh
ssh eda-vmware
```

连接后在 **VMware** 执行：

```sh
whoami
pwd
cd /实际的远端项目路径
pwd
git rev-parse --show-toplevel
exit
```

**检测**：`whoami` 是运行 EDA 的账号；项目目录存在，`git rev-parse` 输出期望的 Git 项目根目录。`cd` 失败时先确认路径，SSH 失败时检查主机、账号、端口和认证。`exit` 返回本机。

### 第 3 步：运行本机设置向导

**目的**：安装本机 `rtl-*` 客户端、关联 Pi 配置，并记录远端连接信息。

**方法（本机，仓库目录）**：

```sh
./scripts/setup.sh local
```

向导提示时填写：SSH 别名如 `eda-vmware`；Remote RTL project path 填第 2 步确认的远端工程绝对路径；Remote dotfiles sync path 填该远端账号下用于存放同步配置的绝对路径；Ghostty profile 按需要选 `none`、`team` 或 `typecraft`。按 Enter 会接受方括号中的当前值，请确认不是 `CHANGE_ME`。

**检测（本机）**：

```sh
command -v rtl-connect rtl-remote rtl-status rtl-job
ls -l ~/.pi/agent/extensions ~/.pi/agent/skills
```

应看到命令路径和 Pi 配置链接；找不到命令时确认 `~/.local/bin` 在本机 `PATH` 中并重新打开终端。向导写入 `~/.config/rtl-dotfiles/setup.hjson` 和 `team.env`；修改连接信息后重新运行 `./scripts/setup.sh local`，让两者保持一致。

### 第 4 步：检查并同步 VMware 配置

**目的**：检查远端依赖，并部署 workflow、编辑器配置和远端 helper。

**方法（本机，仓库目录）**：

```sh
./scripts/setup.sh remote
```

检查报告显示后，确认同步提示。已有配置需要更新时，可在本机仓库执行 `./scripts/rtl-connect --sync-only`。

**检测（本机）**：

```sh
rtl-remote status
rtl-remote eda-check
```

第一条应显示正确的远端 `Project` 路径；第二条应显示远端工具报告。如果提示 SSH 失败，回到第 2 步；如果提示项目目录不存在，修正第 3 步填写的路径；如果提示 helper 不存在，检查同步输出后重新同步。

### 第 5 步：配置和检测远端 EDA

**目的**：让远端实际任务能找到项目要求的 EDA 软件，并取得 license。

**方法**：先阅读项目的 Makefile、filelist 和仿真脚本，确定需要 VCS、Verdi 或其他工具及版本。按照 VMware 管理员提供的方法配置远端登录环境、module 或项目环境脚本；具体操作及 RCC 示例见[第 6 节](#6-eda-工具与环境变量)。

**检测（本机）**：

```sh
rtl-remote eda-check
rtl-remote exec -- bash -lc 'command -v vcs'
```

项目不使用 VCS 时，把 `vcs` 换成项目实际工具。应看到所需工具路径；license 变量状态仅供检查，真正可用性以项目最小编译或仿真结果为准。使用 `rtl-job` 时还应确认 VMware 有 `tmux`。若终端能找到工具而任务找不到，检查登录 shell 和任务脚本是否加载相同环境。

### 第 6 步：检查 Pi 和 workflow 连接

**目的**：确认本机 Pi 扩展已加载，且能读取远端项目状态。

**方法（本机）**：修改扩展或完成本机安装后重启 Pi，在 Pi 输入：

```text
/rtl-status
/rtl-next
```

**检测**：应看到任务状态或下一步提示；没有 task 时出现 `No task selected` 属于正常状态。若 Pi 不识别命令，检查第 3 步的扩展链接并重启 Pi；若报告远端 helper 缺失或版本旧，回到第 4 步同步。命令结果显示在 Pi 的提示和编辑器附近，详细工作流见 [Pi RTL 工作流](pi-rtl-workflow.md)。

### 第 7 步：执行项目的最小检查

**目的**：验证 EDA 工具、license 和项目脚本能够一起工作。

**方法**：选择项目已有、运行时间短的 lint、编译或仿真命令；需要后台长时间运行时，从本机使用 `rtl-job`，示例见 [Pi RTL 工作流的 EDA job 部分](pi-rtl-workflow.md#6-运行短检查或长-eda-job)。

**检测**：检查实际退出码和日志；项目要求 FSDB 时检查波形文件。确认该检查成功后，再创建正式 task 并按 workflow 开展工作。尚未运行检查时，应将 EDA 可用性记录为待验证。

以下各节是上述步骤所需的配置细节和问题排查。

## 1. 启动向导

在仓库根目录运行：

```sh
./scripts/setup.sh
```

交互菜单提供四个选项：

| 选项 | 用途 |
| --- | --- |
| Local | 检查本地依赖，按需询问是否安装基础包，然后选择 Ghostty 配置档并链接 Pi、Herdr |
| Remote | 检查 SSH 和 VMware 环境；确认后同步并配置远端 dotfiles |
| All | 先完成 Local，再检查 Remote 并询问是否同步 |
| Check only | 检测本地和远端环境，不执行配置同步 |

也可以直接指定流程：

```sh
./scripts/setup.sh local
./scripts/setup.sh remote
./scripts/setup.sh all
./scripts/setup.sh check
./scripts/setup.sh --help
```

## 2. SSH 主机该怎么填

`remote.sshHost` 是 OpenSSH 的连接目标。最推荐使用 SSH 别名：

```sshconfig
# ~/.ssh/config
Host eda-vmware
    HostName 192.168.1.50
    User alice
    Port 22
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

然后在向导中填 `eda-vmware`。别名对应的 IP、用户名、端口和密钥由 `~/.ssh/config` 管理。仓库提供 [SSH 配置示例](../local/ssh/config.example)，向导不会覆盖或修改个人 SSH 配置。

也可填 DNS 主机名、IP 地址，或 `alice@192.168.1.50`。如果直接填 IP，SSH 会使用默认用户名和默认端口；需要指定端口或密钥时，请为其配置 `~/.ssh/config` 项。向导只接受无空格的 SSH 目标。

设置好 SSH 后先手动确认连接：

```sh
ssh eda-vmware
```

首次连接时，先按团队流程核对并接受服务器主机密钥。请使用 SSH key 或团队批准的认证方式；不要把密码、私钥或模型 API key 写进本仓库。

## 3. Hjson 与环境变量文件

第一次启动会从 `config/setup.hjson.example` 创建本机配置：

```text
~/.config/rtl-dotfiles/setup.hjson
```

配置项示例：

```json
{
  "schemaVersion": 1,
  "local": { "ghostty": false, "ghosttyProfile": "none" },
  "remote": {
    "sshHost": "eda-vmware",
    "projectRoot": "/home/alice/work/rtl",
    "dotfilesRoot": "/home/alice/.local/share/rtl-dotfiles"
  }
}
```

文件是 Hjson 支持的 JSON 格式子集，因此可直接用文本编辑器修改，也不需要额外安装 Hjson 解析器。向导把其中的 remote 值转换为本地私有配置：

```text
~/.config/rtl-dotfiles/team.env
```

该文件包含三个 shell 变量：

| Hjson 配置 | 生成的环境变量 | 含义 |
| --- | --- | --- |
| `remote.sshHost` | `RTL_SSH_HOST` | SSH alias、DNS、IP 或 `user@IP` |
| `remote.projectRoot` | `RTL_PROJECT_ROOT` | VMware 上已有的 RTL 工程绝对路径 |
| `remote.dotfilesRoot` | `RTL_REMOTE_DOTFILES` | 远端 dotfiles 同步目录 |

生成器是 `scripts/setup-config.py`。`team.env` 权限设为仅当前用户可读写，不应提交到 Git。Hjson 中只放主机名和路径，不放凭据。

## 4. Local 检测与安装

Local 步骤检测 Bash、Git、OpenSSH、rsync 和 Python 3，并报告 Herdr、Pi、Ghostty 是否存在。缺少基础命令时，会根据 macOS/Linux 上检测到的 Homebrew、apt、dnf、pacman 或 zypper，询问是否安装基础包；它不会在未确认时调用包管理器。

随后运行 `scripts/install-local.sh`，链接 Pi/Herdr 共享配置并安装 `rtl-*` 命令。向导会让你选择 `none`、`team` 或 `typecraft` Ghostty 配置档，并链接到 `~/.config/ghostty/config`；切换时会先备份现有配置。Typecraft 配置档包含 Catppuccin Mocha、14 号字体、标题栏和滚轮设置，并保留团队的 SSH 集成。Pi 和 Herdr 程序本身由团队批准的方式安装。

## 5. Remote VMware 安装

Remote 安装会在**远端 VMware 登录用户**下配置工具和 dotfiles。先确认 SSH 登录使用的账号就是以后运行仿真和编辑 RTL 的账号；工具、license 环境变量和 `~/.config` 都属于该账号。目标 RTL 工程目录必须已存在。

向导通过 SSH 检查远端系统、项目路径及这些命令：

| 工具 | 用途 | 必需程度 |
| --- | --- | --- |
| Bash、Git、rsync、Python 3 | 远端脚本、同步和 workflow 状态 | 必需 |
| Neovim | 远端 RTL 编辑器 | 推荐；Remote dotfiles 会配置它 |
| tmux | 在断开 SSH 后继续运行 `rtl-job` 长任务 | 使用 `rtl-job` 时必需；否则可选 |
| `slang-server` | Neovim 的 SystemVerilog LSP | 推荐；可由 Mason 安装，见 [LSP 指南](../remote/docs/lsp/README.md) |
| `gwq` | 管理 Git worktree | 需要多 worktree 时使用，见 [gwq 指南](../remote/docs/gwq/README.md) |
| Verilator、Icarus、Slang | 开源 lint/仿真等 | 按项目流程选用 |
| VCS、Xcelium、Questa、SpyGlass、Design Compiler 等 | 商业仿真、验证、综合等 | 仅当项目流程要求时配置 |

检查时出现 `[missing/optional]` 只是报告，不会安装软件，也不会阻止 dotfiles 同步。同步时 `rtl-connect --sync-only` 会把仓库的 `remote/` 配置和脚本复制到 `RTL_REMOTE_DOTFILES`，保留同步备份，再运行 installer 链接 Neovim、shell、gwq 和 RTL helper。重复同步用于更新配置，不会替你安装 EDA 软件。

从本机仓库执行：

```sh
./scripts/setup.sh remote
# 或者在已经确认 SSH 与 team.env 后：
./scripts/rtl-connect --sync-only
```

安装完成后，在**本机另一个终端**检查远端环境：

```sh
rtl-remote eda-check
rtl-remote exec -- bash -lc 'command -v nvim; command -v tmux; command -v vcs; command -v verdi; command -v xrun; command -v vsim'
```

不存在的可选命令会显示为空或不可用。也可以 SSH 登录 VMware，直接运行 `rtl-eda-check`；它会列出常见开源和商业工具、环境模块是否可用，以及常见 license 变量是否设置。检查器**不会输出 license 值**。

上面第二条命令中，最后一个 `command -v` 不存在时整个命令可能返回非零；根据每行输出判断各工具即可。`rtl-remote` 是本机客户端；如果已经执行 `rtl-connect` 进入 VMware，应使用远端的 `rtl-eda-check` 和 `command -v`，或者先退出 SSH 回到本机。

## 6. EDA 工具与环境变量

这里需要配置 EDA 环境，但要分清**通用连接设置**和**站点/项目专属设置**：本机 `setup.hjson` 只保存 SSH 目标及远端路径；EDA 可执行文件、license server 和版本由 VMware EDA 管理员或项目既有环境负责。GateMind-Env 不会下载商业 EDA、不配置许可证，也不会猜测各项目的启动脚本。

### 6.1 先确认项目需要什么

根据项目已有的 `Makefile`、仿真脚本、filelist、README 和团队验证流程，确定要用的工具及版本。例如 `coverage/run_rcc_vcs.sh` 若调用 VCS，就需要 VMware 上 VCS 可执行文件可用、license 有效，并且脚本依赖的 Verdi/PLI/FSDB 环境按站点方法配置。若项目使用 Verilator，则不需要为了它额外配置 VCS。打开 FSDB 通常还需要 Verdi，但仿真产生 FSDB 与 GUI 查看 FSDB 是两件事。

不要因为检查报告列出了某个工具就安装它；先以该项目实际脚本和 EDA 管理员提供的支持版本为准。

### 6.2 在 VMware 上配置工具可见性

EDA 管理员通常通过 Environment Modules、登录初始化脚本或统一工具安装，配置 `PATH`、工具版本和许可证变量。请按本机房/公司的 EDA 环境说明执行，例如管理员若要求加载 module：

```sh
module avail
module load vcs
module load verdi
command -v vcs
command -v verdi
```

`vcs` 和 `verdi` 是示例名称，实际 module 名称/版本以 `module avail` 和管理员说明为准。手动 `module load` 只影响当前 shell；长任务由独立的远端 tmux 会话运行，因此请让管理员配置登录环境自动加载，或让项目仿真脚本按团队批准方式加载所需 module。不要只在交互 SSH 窗口里手动加载后就假设 `rtl-job` 也能继承。若工具由登录脚本自动加入 `PATH`，无需再手动添加第二套配置。远程命令使用登录 Bash；交互式 SSH 与 `rtl-remote exec` 都应能找到所需工具。若交互式 SSH 能找到而 `rtl-remote exec` 找不到，说明非交互登录初始化行为不一致，应请管理员修复远端登录环境或使用项目批准的环境加载脚本。

常见 license 环境变量包括 `SNPSLMD_LICENSE_FILE`（Synopsys）、`MGLS_LICENSE_FILE`（Siemens EDA）、`CDS_LIC_FILE`（Cadence）和 `LM_LICENSE_FILE`（通用/其他工具）；实际变量名以管理员配置为准。变量值可能包含 license server 地址或敏感信息，不要提交到 Git、写进共享模板或发到聊天记录。由管理员在远端登录环境中安全设置，`rtl-eda-check` 只报告已设置/未设置，不显示值。

在 VMware 端验证：

```sh
rtl-eda-check
command -v vcs       # 依项目需要替换或增加工具
```

`command -v` 找到程序只证明它在 `PATH`，不代表 license 可用或仿真能成功。最终应运行项目已有的最小 lint/编译/仿真命令，并检查退出码和日志。不要在通用安装阶段启动完整回归或综合作业。

例如，RCC 工程需要 VCS 和 FSDB 时，逐项确认：

1. **VMware 工程账号**：运行 `whoami` 和 `pwd`，确认登录用户和工程目录。若目录不正确，先修正本机的 `remote.projectRoot` 并重新运行设置向导。
2. **VCS**：运行 `command -v vcs`。有路径表示登录 shell 能找到程序；没有输出时，按管理员提供的方法加载环境，并检查项目实际使用的 VCS 版本。
3. **Verdi 和 FSDB**：运行 `command -v verdi`；再检查项目脚本是否需要 `VERDI_HOME`。可用 `test -n "${VERDI_HOME:-}" && echo 'VERDI_HOME 已设置' || echo 'VERDI_HOME 未设置'` 检查是否设置。该结果不能证明目录有效或 FSDB 功能可用；仍需查看脚本日志与实际生成的波形。
4. **License**：运行 `rtl-eda-check`，查看与工具有关的 license 变量是否为 `set`。即使显示 `set`，许可证仍可能不可达、过期或没有可用席位；以实际工具日志为准。
5. **本机远程执行环境**：回到本机运行 `rtl-remote exec -- bash -lc 'command -v vcs'`。如果 VMware 交互终端能找到 VCS，而这条命令找不到，需要检查非交互登录环境或项目加载脚本。
6. **项目验证**：确认项目脚本和工作目录后，按照项目说明运行最小检查。检查退出码、日志中的 license/编译错误，以及所需波形是否生成；路径存在和 license 变量已设置都不能代替这一步。

`VERDI_HOME` 的具体值、工具初始化脚本和 license 配置应以站点环境为准。VCS 与 Verdi 的参数也应采用项目当前验证过的脚本，不要照搬其他版本的 PLI 加载参数。

### 6.3 生成/刷新项目 EDA 配置

远端 `/rtl-init` 可以在**项目本身没有配置文件时**，基于当前 `PATH` 检测生成 RAT 风格的 `rat_config.json` 和 `config.mk`。它只检测可执行文件，不安装软件、不设置 license，也不执行 `env_source`。如果已有其中任一个文件，初始化就会跳过首次生成，以免覆盖项目配置。

若管理员刚调整 `PATH`，或要更新首次检测结果，可先查看预览：

```sh
rtl-eda-config
```

确认检测到的工具和将要刷新的内容后，再显式刷新：

```text
/rtl-eda-config --refresh
```

Pi 会在应用前要求确认。Shell 用户可在本机执行 `rtl-eda-config --refresh --yes`。刷新会保留现有用户字段和仍有效的可执行路径覆盖，并更新检测结果；`env_source` 仍作为文本保存，不会被求值。刷新不是 EDA 安装器，也不能代替项目 Makefile、filelist、VCS/Verdi 参数或 license 配置。

初次初始化时，在 Pi 中先输入 `/rtl-init` 查看将创建的内容，再输入 `/rtl-init --apply` 并阅读确认提示。对于已有工程，先检查预览，确认目录和模板适用后再应用。Shell 用户在本机分别运行 `rtl-init` 和 `rtl-init --apply --yes`。若仅需检查或刷新 EDA 检测结果，使用上面的 `rtl-eda-config` 命令即可。

使用独立 worktree 时，在本机运行 `rtl-eda-config --worktree NAME` 查看对应项目的配置；Pi 中先用 `/rtl-worktree NAME` 选择目标，再使用 `/rtl-eda-config`。请确认命令输出的项目路径与实际项目一致。

### 6.4 常见问题

| 现象 | 检查与处理 |
| --- | --- |
| `vcs` 找不到 | 确认登录账号、软件安装位置、module 或项目环境脚本；在本机再次用 `rtl-remote exec` 验证。 |
| 有 `vcs` 路径但 license 报错 | 根据日志确认 license server 和所需 feature；联系管理员检查连接、有效期和可用席位。 |
| 交互 SSH 可运行，`rtl-job` 不可运行 | 检查 tmux 任务启动时是否加载了相同环境；在项目脚本或远端登录配置中按管理员要求加载。 |
| FSDB 未生成 | 查看项目仿真日志、波形开关、输出目录及 Verdi 环境；以实际脚本要求核对版本和参数。 |
| `rtl-workflow` 找不到或版本旧 | 在本机 GateMind-Env 仓库执行 `./scripts/rtl-connect --sync-only`，再重试。 |
| EDA 配置预览没有列出工具 | 先让工具在远端命令的 PATH 中可见，再预览并按需刷新。 |

## 7. 完成后使用

```sh
rtl-connect                     # 同步配置并进入远端 RTL 工程
rtl-remote worktree list        # 查看远端工作区
rtl-connect --worktree NAME     # 进入指定远端工作区
```

Herdr 可在本地打开 Pi pane 或 SSH pane。Pi、Herdr 和模型连接在本地；RTL 源码、LazyVim 和 EDA 工具都在远端。更多项目说明见 [README](../README.md)。

新环境配置完成的标准是：本机 `rtl-status` 等命令可运行；`rtl-connect` 能连接到正确 VMware 工程；远端 `rtl-eda-check` 报告与项目实际要求一致；项目规定的最小 EDA 命令能找到工具并通过 license/编译启动检查。具体 RTL task 的 workflow 操作见 [Pi RTL 工作流](pi-rtl-workflow.md)。
