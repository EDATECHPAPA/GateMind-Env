# Remote LazyVim

This configuration keeps the upstream LazyVim base and adds Slang LSP plus RTL-oriented navigation. Plugin settings are split into small files under `lua/plugins/`, following the modular organization used by [craftzdog/dotfiles](https://github.com/craftzdog/dotfiles/tree/master/.config/nvim).

## RTL navigation

- `<leader>rF`: find `.sv`, `.svh`, `.v`, and `.vh` source files.
- `<leader>rL`: find `.f`, `.vf`, `.vc`, and `.list` EDA filelists.
- `<leader>xx`: open LazyVim's diagnostics list; use it with Slang LSP diagnostics.

The custom Telescope pickers use `rg --files`; install `ripgrep` on the EDA host. The `r` prefix groups RTL-specific navigation without replacing LazyVim's standard file-search shortcuts. LazyVim provides Telescope, so this config does not add another plugin dependency. The project remains remote: Neovim, LSP, sources, and EDA tools run on the VMware Linux host.

## Markdown 阅读

Markdown 和 Quarto 文件会由 `render-markdown.nvim` 在 Neovim 窗口中渲染标题、列表、表格和代码块。首次打开时，Lazy.nvim 会按配置安装插件；需要联网访问 GitHub。

- 打开文档：`nvim README.md`
- 打开或关闭渲染：`:RenderMarkdown`
- 插入模式显示原始 Markdown，普通模式显示渲染效果。
