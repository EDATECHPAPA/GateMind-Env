# 安装向导帮助

本项目分成两部分：本地工作站运行 Pi、Herdr 和 Ghostty；远端 VMware EDA Linux 保存 RTL/UVM 源码，并运行 LazyVim、LSP、仿真和 EDA 工具。统一入口是 `scripts/setup.sh`。

## 1. 启动向导

在仓库根目录运行：

```sh
./scripts/setup.sh
```

交互菜单提供四个选项：

| 选项 | 用途 |
| --- | --- |
| Local | 检查本地依赖，按需询问是否安装基础包，然后链接 Pi、Herdr 和可选 Ghostty 配置 |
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
  "local": { "ghostty": false },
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

随后运行 `scripts/install-local.sh`，链接 Pi/Herdr 共享配置并安装 `rtl-*` 命令。如果选择启用 Ghostty，会把仓库配置链接到 `~/.config/ghostty/config`。Ghostty 主题、字体和外观仍由个人管理。Pi 和 Herdr 程序本身由团队批准的方式安装。

## 5. Remote 检测与安装

Remote 步骤通过 SSH 检查远端系统、RTL 工程路径及 Bash、Git、rsync、Python 3、Neovim、Slang Server、Verilator、VCS 和 gwq。检查阶段不安装软件。

回答确认后，向导调用 `rtl-connect --sync-only`：它把仓库中的 `remote/` 配置和远端脚本同步到 `RTL_REMOTE_DOTFILES`，保留同步备份，再运行远端 installer 链接 LazyVim、shell、gwq 和 RTL helper。再次运行可以更新这些配置。

EDA 检查只报告工具可用性。商业 EDA 软件、license server 环境和许可证由 VMware/EDA 管理员安装配置；Slang Server 与 gwq 缺失时，请按本仓库的 [LSP 指南](../remote/docs/lsp/README.md) 和 [gwq 指南](../remote/docs/gwq/README.md) 安装。

## 6. 完成后使用

```sh
rtl-connect                     # 同步配置并进入远端 RTL 工程
rtl-remote worktree list        # 查看远端工作区
rtl-connect --worktree NAME     # 进入指定远端工作区
```

Herdr 可在本地打开 Pi pane 或 SSH pane。Pi、Herdr 和模型连接在本地；RTL 源码、LazyVim 和 EDA 工具都在远端。更多项目说明见 [README](../README.md)。
