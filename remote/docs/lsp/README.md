# SystemVerilog LSP

The LazyVim configuration enables `slang_server` through nvim-lspconfig and asks Mason to install `slang-server`. In Neovim, run `:MasonInstall slang-server` if needed, then restart Neovim and inspect `:LspInfo`. The project should provide its normal filelist/include configuration so the language server can resolve packages and macros.

If the VM has no internet access, install a compatible `slang-server` binary through the team's approved package/artifact process and put it on `PATH`; this repository does not download binaries outside Neovim's Mason flow.
