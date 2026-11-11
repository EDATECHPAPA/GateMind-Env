vim.g.mapleader = " "
vim.g.maplocalleader = "\\"

local lazypath = vim.fn.stdpath("data") .. "/lazy/lazy.nvim"
if not vim.uv.fs_stat(lazypath) then
  local result = vim.system({
    "git", "clone", "--filter=blob:none", "https://github.com/folke/lazy.nvim.git",
    "--branch=stable", lazypath,
  }, { text = true }):wait()
  if result.code ~= 0 then
    error("Unable to bootstrap lazy.nvim: " .. (result.stderr or "git clone failed"))
  end
end
vim.opt.rtp:prepend(lazypath)

require("config.options")
require("lazy").setup("plugins", {
  defaults = { lazy = false, version = false },
  install = { missing = false, colorscheme = { "catppuccin" } },
  checker = { enabled = false },
})
