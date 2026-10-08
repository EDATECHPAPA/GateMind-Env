#!/usr/bin/env bash
set -euo pipefail

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
PI_AGENT_DIR="${PI_CODING_AGENT_DIR:-$HOME/.pi/agent}"
STATE_HOME="${XDG_STATE_HOME:-$HOME/.local/state}/rtl-dotfiles"
BACKUP_DIR="$STATE_HOME/backups/$(date +%Y%m%d-%H%M%S)"
BIN_DIR="$HOME/.local/bin"
INSTALL_GHOSTTY=0
while (($#)); do
  case "$1" in
    --with-ghostty) INSTALL_GHOSTTY=1; shift ;;
    -h|--help) printf 'Usage: %s [--with-ghostty]\n' "$0"; exit 0 ;;
    *) printf 'Usage: %s [--with-ghostty]\n' "$0" >&2; exit 2 ;;
  esac
done

for tool in bash ssh rsync; do
  command -v "$tool" >/dev/null || { printf 'Missing required local command: %s\n' "$tool" >&2; exit 1; }
done
mkdir -p "$CONFIG_HOME/rtl-dotfiles" "$PI_AGENT_DIR" "$BIN_DIR"

if [[ ! -e "$CONFIG_HOME/rtl-dotfiles/team.env" ]]; then
  install -m 600 "$REPO_ROOT/config/team.env.example" "$CONFIG_HOME/rtl-dotfiles/team.env"
  printf 'Created %s; edit RTL_SSH_HOST and RTL_PROJECT_ROOT.\n' "$CONFIG_HOME/rtl-dotfiles/team.env"
fi

link_managed() {
  local source="$1" target="$2"
  mkdir -p "$(dirname -- "$target")"
  if [[ -L "$target" && "$(readlink -- "$target")" == "$source" ]]; then return; fi
  if [[ -e "$target" || -L "$target" ]]; then
    mkdir -p "$BACKUP_DIR/$(dirname -- "${target#"$HOME/"}")"
    mv -- "$target" "$BACKUP_DIR/${target#"$HOME/"}"
    printf 'Backed up %s\n' "$target"
  fi
  ln -s -- "$source" "$target"
}

for name in settings.json AGENTS.md extensions skills prompts agents; do
  link_managed "$REPO_ROOT/local/pi/agent/$name" "$PI_AGENT_DIR/$name"
done
link_managed "$REPO_ROOT/local/herdr/config.toml" "$CONFIG_HOME/herdr/config.toml"
if (( INSTALL_GHOSTTY )); then
  link_managed "$REPO_ROOT/local/.config/ghostty/config" "$CONFIG_HOME/ghostty/config"
fi
link_managed "$REPO_ROOT/scripts/rtl-pi" "$BIN_DIR/rtl-pi"
link_managed "$REPO_ROOT/scripts/rtl-connect" "$BIN_DIR/rtl-connect"
link_managed "$REPO_ROOT/scripts/rtl-remote" "$BIN_DIR/rtl-remote"
link_managed "$REPO_ROOT/scripts/rtl-worktree" "$BIN_DIR/rtl-worktree"
link_managed "$REPO_ROOT/scripts/rtl-ssh-tty" "$BIN_DIR/rtl-ssh-tty"
link_managed "$REPO_ROOT/scripts/rtl-eda-check" "$BIN_DIR/rtl-eda-check"

if [[ ! -e "$PI_AGENT_DIR/models.json" ]]; then
  install -m 600 "$REPO_ROOT/local/pi/models.json.example" "$PI_AGENT_DIR/models.json"
  printf 'Created %s; edit the endpoint and model ID for your local model service.\n' "$PI_AGENT_DIR/models.json"
fi

printf '\nLocal configuration linked. Add this to ~/.ssh/config using local/ssh/config.example, then edit %s.\n' "$CONFIG_HOME/rtl-dotfiles/team.env"
printf 'Ensure ~/.local/bin is on PATH. Herdr: prefix+Alt+P opens Pi, prefix+Alt+E connects, and prefix+Alt+W opens remote gwq.\n'
if (( ! INSTALL_GHOSTTY )); then printf 'Optional Ghostty config: rerun ./scripts/install-local.sh --with-ghostty\n'; fi
command -v pi >/dev/null || printf 'Note: Pi Coding Agent is not installed; install it separately before using the Pi pane.\n'
command -v herdr >/dev/null || printf 'Note: Herdr is not installed; install it separately before using the Herdr layout.\n'
