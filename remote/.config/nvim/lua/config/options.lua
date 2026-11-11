vim.opt.expandtab = true
vim.opt.tabstop = 2
vim.opt.softtabstop = 2
vim.opt.shiftwidth = 2
vim.opt.number = true
vim.opt.signcolumn = "yes"
vim.opt.termguicolors = true
vim.opt.updatetime = 250
vim.opt.swapfile = false

-- Neovim otherwise may detect .v as Coq; in this EDA config it means Verilog.
vim.filetype.add({ extension = { v = "verilog", sv = "systemverilog", svh = "systemverilog" } })

for _, key in ipairs({ "h", "j", "k", "l" }) do
  vim.keymap.set("n", "<C-" .. key .. ">", "<C-w>" .. key, { silent = true })
end
vim.keymap.set("n", "<leader>h", "<cmd>nohlsearch<cr>", { silent = true })
