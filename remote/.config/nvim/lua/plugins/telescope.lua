return {
  {
    "nvim-telescope/telescope.nvim",
    dependencies = { "nvim-lua/plenary.nvim" },
    keys = {
      {
        "<leader>rF",
        function()
          require("telescope.builtin").find_files({
            prompt_title = "RTL Sources",
            find_command = {
              "rg", "--files", "--hidden",
              "-g", "*.sv", "-g", "*.svh", "-g", "*.v", "-g", "*.vh",
            },
          })
        end,
        desc = "Find RTL Sources",
      },
      {
        "<leader>rL",
        function()
          require("telescope.builtin").find_files({
            prompt_title = "EDA Filelists",
            find_command = {
              "rg", "--files", "--hidden",
              "-g", "*.f", "-g", "*.vf", "-g", "*.vc", "-g", "*.list",
            },
          })
        end,
        desc = "Find EDA Filelists",
      },
    },
  },
}
