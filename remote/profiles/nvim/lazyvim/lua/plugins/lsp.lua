return {
  {
    "neovim/nvim-lspconfig",
    opts = {
      servers = {
        slang_server = {},
      },
    },
  },
  {
    "mason-org/mason.nvim",
    opts = {
      ensure_installed = { "slang-server" },
      -- Prefer user-local tools built for the VMware's older glibc over
      -- Mason's prebuilt binaries when both commands share the same name.
      PATH = "append",
    },
  },
}
