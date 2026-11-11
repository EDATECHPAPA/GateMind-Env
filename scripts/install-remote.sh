#!/usr/bin/env bash
set -euo pipefail

usage() { printf 'Usage: %s --project-root ABSOLUTE_PATH [--dotfiles-root ABSOLUTE_PATH]\n' "$0"; }
PROJECT_ROOT=""
DOTFILES_ROOT="${HOME}/.local/share/rtl-dotfiles"
while (($#)); do
  case "$1" in
    --project-root) PROJECT_ROOT="${2:?Missing project root}"; shift 2 ;;
    --dotfiles-root) DOTFILES_ROOT="${2:?Missing dotfiles root}"; shift 2 ;;
    -h|--help) usage; exit 0 ;;
    *) usage >&2; exit 2 ;;
  esac
done
[[ "$PROJECT_ROOT" == /* && "$PROJECT_ROOT" != *$'\n'* ]] || { echo 'Project root must be an absolute path without newlines.' >&2; exit 2; }
[[ -d "$PROJECT_ROOT" ]] || { printf 'Remote RTL project does not exist: %s\n' "$PROJECT_ROOT" >&2; exit 1; }
[[ -d "$DOTFILES_ROOT/remote/.config/nvim" ]] || { printf 'Remote configs missing under %s; run rtl-connect from the local checkout.\n' "$DOTFILES_ROOT" >&2; exit 1; }

STATE_DIR="${XDG_STATE_HOME:-$HOME/.local/state}/rtl-dotfiles/backups/$(date +%Y%m%d-%H%M%S)"
mkdir -p "$STATE_DIR" "$HOME/.config/rtl-dotfiles" "$HOME/.local/bin"

link_config() {
  local source="$1" target="$2"
  mkdir -p "$(dirname -- "$target")"
  if [[ -L "$target" && "$(readlink -- "$target")" == "$source" ]]; then return; fi
  if [[ -e "$target" || -L "$target" ]]; then
    local backup="$STATE_DIR/${target#"$HOME/"}"
    mkdir -p "$(dirname -- "$backup")"
    mv -- "$target" "$backup"
    printf 'Backed up %s to %s\n' "$target" "$backup"
  fi
  ln -s -- "$source" "$target"
}

link_config "$DOTFILES_ROOT/remote/.config/nvim" "$HOME/.config/nvim"
link_config "$DOTFILES_ROOT/remote/.config/rtl-dotfiles/rtl-env.sh" "$HOME/.config/rtl-dotfiles/remote-env.sh"
link_config "$DOTFILES_ROOT/remote/.config/gwq/config.toml" "$HOME/.config/gwq/config.toml"
LOCAL_ENV="$HOME/.config/rtl-dotfiles/remote-env.local.sh"
if [[ -e "$LOCAL_ENV" ]]; then
  cp -p "$LOCAL_ENV" "$STATE_DIR/remote-env.local.sh.previous"
fi
printf 'export RTL_DOTFILES_ROOT=%q\nexport RTL_PROJECT_ROOT=%q\n' "$DOTFILES_ROOT" "$PROJECT_ROOT" > "$LOCAL_ENV"
chmod 600 "$LOCAL_ENV"

for profile in "$HOME/.bashrc" "$HOME/.bash_profile"; do
  [[ -f "$profile" ]] || continue
  if ! grep -Fq '# >>> rtl-dotfiles managed >>>' "$profile"; then
    printf '\n# >>> rtl-dotfiles managed >>>\n[[ -r "$HOME/.config/rtl-dotfiles/remote-env.sh" ]] && source "$HOME/.config/rtl-dotfiles/remote-env.sh"
[[ -r "$HOME/.config/rtl-dotfiles/remote-env.local.sh" ]] && source "$HOME/.config/rtl-dotfiles/remote-env.local.sh"\n# <<< rtl-dotfiles managed <<<\n' >> "$profile"
  fi
done

mkdir -p "$HOME/.local/bin"
ln -sfn "$DOTFILES_ROOT/scripts/rtl-eda-check" "$HOME/.local/bin/rtl-eda-check"
ln -sfn "$DOTFILES_ROOT/remote/eda/hdl-rtl-skill/bin/rtl-lint" "$HOME/.local/bin/rtl-lint"
ln -sfn "$DOTFILES_ROOT/remote/eda/hdl-rtl-skill/bin/rtl-cdc" "$HOME/.local/bin/rtl-cdc"
ln -sfn "$DOTFILES_ROOT/remote/eda/rtl-job" "$HOME/.local/bin/rtl-job"
ln -sfn "$DOTFILES_ROOT/scripts/rtl-worktree-root" "$HOME/.local/bin/rtl-worktree-root"

ln -sfn "$DOTFILES_ROOT/remote/workflow/rtl-workflow.py" "$HOME/.local/bin/rtl-workflow"
chmod 755 "$DOTFILES_ROOT/remote/workflow/rtl-workflow.py"

printf 'Remote Typecraft-style Neovim configuration is linked.\n'
printf 'Project: %s\n' "$PROJECT_ROOT"   '\n'
printf 'Neovim: '; command -v nvim || echo 'not found\n'
printf 'Slang LSP: '; command -v slang-server || echo 'not found (Mason can install it when network access is available)\n'
printf 'RTL lint: '; command -v rtl-lint || echo 'not found\n'
printf 'gwq: '; command -v gwq || echo 'not found (see remote/docs/gwq/README.md)\n'
printf 'tmux: '; command -v tmux || echo 'not found (required for rtl-job)\n'
printf '\nEDA availability report:\n'
bash -lc '"$HOME/.local/bin/rtl-eda-check"'
