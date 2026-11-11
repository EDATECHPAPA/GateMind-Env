# Ghostty profiles

Choose a profile in `./scripts/setup.sh local`:

- `none`: leave Ghostty unchanged.
- `team`: map the macOS left Option key to Alt and enable SSH environment/terminfo integration.
- `typecraft`: use Typecraft's Catppuccin Mocha theme, 14 point font size, titlebar and scroll preferences, plus the team SSH integrations.

The selected profile is linked to `~/.config/ghostty/config`; switching profiles backs up the current config first. You can also select one directly with `./scripts/install-local.sh --ghostty-profile typecraft`.

Herdr invokes SSH from scripts, so Ghostty's interactive shell wrapper does not cover those calls. `rtl-connect`, `rtl-worktree`, and `rtl-remote worktree open` use `rtl-ssh-tty`, which invokes `ghostty +ssh` when Ghostty's resource environment is present and the installed version supports it; otherwise they use ordinary OpenSSH. Ghostty can install its terminfo entry for the remote user during SSH setup. SSH environment variables may be filtered by the server's `sshd` policy.
