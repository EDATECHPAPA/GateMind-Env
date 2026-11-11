#!/usr/bin/env bash
set -euo pipefail
set -E
trap 'status=$?; printf "ERROR: setup failed at %s:%s (exit %s)\n" "${BASH_SOURCE[0]}" "${BASH_LINENO[0]:-?}" "$status" >&2; exit "$status"' ERR

REPO_ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)"
CONFIG_HOME="${XDG_CONFIG_HOME:-$HOME/.config}"
SETUP_CONFIG="$CONFIG_HOME/rtl-dotfiles/setup.hjson"
TEAM_CONFIG="$CONFIG_HOME/rtl-dotfiles/team.env"
CONFIG_TOOL="$REPO_ROOT/scripts/setup-config.py"
MODE="${1:-menu}"

usage() {
  cat <<'HELP'
RTL Dotfiles setup

Usage:
  ./scripts/setup.sh             Open the interactive menu
  ./scripts/setup.sh local       Check/install local workstation config
  ./scripts/setup.sh remote      Check VMware and offer remote dotfiles setup
  ./scripts/setup.sh all         Run local setup, then remote setup
  ./scripts/setup.sh check       Detect local and remote environment only
  ./scripts/setup.sh --help      Show this help

SSH target:
  remote.sshHost is an SSH destination, not an IP-only field. Recommended:
  add Host eda-vmware to ~/.ssh/config and set sshHost to "eda-vmware".
  A DNS name, IP address, or user@IP also works. Put user, port, and key
  settings in ~/.ssh/config; this setup does not edit that file or save secrets.

Configuration:
  ~/.config/rtl-dotfiles/setup.hjson   Per-user Hjson-compatible setup choices
  ~/.config/rtl-dotfiles/team.env      Shell variables used by rtl-* commands
  config/setup.hjson.example          Shared defaults; contains no credentials

The local installer checks Bash, Git, OpenSSH, rsync, and Python 3, and can
offer to install missing base packages through a detected package manager.
The remote step checks SSH, RTL project path, editor/LSP/worktree tools, and EDA
availability. Commercial EDA tools are not installed by this repository.
See docs/setup-guide.md for the step-by-step guide.
HELP
}
case "$MODE" in menu|local|remote|all|check) ;; -h|--help) usage; exit 0 ;; *) usage >&2; exit 2 ;; esac

has_tty() { [[ -t 0 ]]; }
ask_yes() {
  local prompt="$1" answer
  if ! has_tty; then return 1; fi
  read -r -p "$prompt [y/N] " answer
  [[ "$answer" == [yY] || "$answer" == [yY][eE][sS] ]]
}

ensure_config() {
  mkdir -p "$(dirname -- "$SETUP_CONFIG")"
  if [[ ! -e "$SETUP_CONFIG" ]]; then
    cp "$REPO_ROOT/config/setup.hjson.example" "$SETUP_CONFIG"
    chmod 600 "$SETUP_CONFIG"
    printf 'Created Hjson-compatible setup config: %s\n' "$SETUP_CONFIG"
  fi
  python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" schemaVersion >/dev/null
}

prompt_config() {
  ensure_config
  local host project dotfiles ghostty_profile tmp
  host="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" remote.sshHost)"
  project="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" remote.projectRoot)"
  dotfiles="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" remote.dotfilesRoot)"
  ghostty_profile="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" local.ghosttyProfile 2>/dev/null || true)"
  if [[ -z "$ghostty_profile" ]]; then
    if [[ "$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" local.ghostty 2>/dev/null || true)" == true ]]; then ghostty_profile=team; else ghostty_profile=none; fi
  fi
  if has_tty; then
    read -r -p "SSH host alias [$host]: " answer; host="${answer:-$host}"
    read -r -p "Remote RTL project path [$project]: " answer; project="${answer:-$project}"
    read -r -p "Remote dotfiles sync path [$dotfiles]: " answer; dotfiles="${answer:-$dotfiles}"
    read -r -p "Ghostty profile [none/team/typecraft] [$ghostty_profile]: " answer
    ghostty_profile="${answer:-$ghostty_profile}"
    case "$ghostty_profile" in
      none|team|typecraft) ;;
      *) printf 'ERROR: invalid Ghostty profile %s; choose none, team, or typecraft.\n' "$ghostty_profile" >&2; return 2 ;;
    esac
  fi
  tmp="$(mktemp)"
  HOST_VALUE="$host" PROJECT_VALUE="$project" DOTFILES_VALUE="$dotfiles" GHOSTTY_PROFILE_VALUE="$ghostty_profile" python3 - "$SETUP_CONFIG" "$tmp" <<'PY'
import json, os, sys
with open(sys.argv[1], encoding="utf-8") as source:
    data = json.load(source)
local = data.setdefault("local", {})
local["ghosttyProfile"] = os.environ["GHOSTTY_PROFILE_VALUE"]
local["ghostty"] = local["ghosttyProfile"] != "none"
data.setdefault("remote", {}).update({
    "sshHost": os.environ["HOST_VALUE"],
    "projectRoot": os.environ["PROJECT_VALUE"],
    "dotfilesRoot": os.environ["DOTFILES_VALUE"],
})
with open(sys.argv[2], "w", encoding="utf-8") as target:
    json.dump(data, target, indent=2)
    target.write("\n")
PY
  mv "$tmp" "$SETUP_CONFIG"
  chmod 600 "$SETUP_CONFIG"
  python3 "$CONFIG_TOOL" write-env "$SETUP_CONFIG" "$TEAM_CONFIG"
}

detect_local() {
  printf '\n== Local workstation ==\n'
  printf 'OS: %s\n' "$(uname -s)"
  local missing=() tool
  for tool in bash git ssh rsync python3; do
    if command -v "$tool" >/dev/null 2>&1; then printf '  [ok] %s: %s\n' "$tool" "$(command -v "$tool")"; else printf '  [missing] %s\n' "$tool"; missing+=("$tool"); fi
  done
  for tool in herdr pi ghostty; do
    if command -v "$tool" >/dev/null 2>&1; then printf '  [optional] %s: %s\n' "$tool" "$(command -v "$tool")"; else printf '  [optional missing] %s\n' "$tool"; fi
  done
  if ((${#missing[@]})); then
    printf 'Required tools missing: %s\n' "${missing[*]}"
    local packages=() package_manager=""
    case "$(uname -s)" in
      Darwin) command -v brew >/dev/null 2>&1 && { package_manager=brew; packages=(git openssh rsync python); } ;;
      Linux)
        if command -v apt-get >/dev/null 2>&1; then package_manager=apt; packages=(git openssh-client rsync python3)
        elif command -v dnf >/dev/null 2>&1; then package_manager=dnf; packages=(git openssh-clients rsync python3)
        elif command -v pacman >/dev/null 2>&1; then package_manager=pacman; packages=(git openssh rsync python)
        elif command -v zypper >/dev/null 2>&1; then package_manager=zypper; packages=(git openssh rsync python3)
        fi
        ;;
    esac
    if [[ -n "$package_manager" ]] && ask_yes "Install base packages using $package_manager (${packages[*]})?"; then
      case "$package_manager" in
        brew) brew install "${packages[@]}" ;;
        apt) sudo apt-get update && sudo apt-get install -y "${packages[@]}" ;;
        dnf) sudo dnf install -y "${packages[@]}" ;;
        pacman) sudo pacman -S --needed --noconfirm "${packages[@]}" ;;
        zypper) sudo zypper install -y "${packages[@]}" ;;
      esac
    else
      printf 'Install the missing base tools with your OS package manager, then rerun this step.\n'
      return 1
    fi
  fi
}

install_local() {
  detect_local
  ensure_config
  prompt_config
  local ghostty_profile
  ghostty_profile="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" local.ghosttyProfile 2>/dev/null || true)"
  if [[ -z "$ghostty_profile" ]]; then
    if [[ "$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" local.ghostty 2>/dev/null || true)" == true ]]; then ghostty_profile=team; else ghostty_profile=none; fi
  fi
  "$REPO_ROOT/scripts/install-local.sh" --ghostty-profile "$ghostty_profile"
  printf "\nLocal install complete. Pi and Herdr themselves are detected above; install them using your team's approved method if absent.\n"
}

remote_check() {
  ensure_config
  if [[ ! -s "$TEAM_CONFIG" ]]; then prompt_config; fi
  local host project
  host="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" remote.sshHost)"
  project="$(python3 "$CONFIG_TOOL" get "$SETUP_CONFIG" remote.projectRoot)"
  local quoted_project
  printf -v quoted_project '%q' "$project"
  printf '\n== Remote VMware EDA Linux: %s ==\n' "$host"
  ssh -o BatchMode=no "$host" "bash -s -- $quoted_project" <<'REMOTE_CHECK'
set -u
project_root="$1"
printf 'OS: '; uname -s
for tool in bash git rsync python3 nvim slang-server verilator vcs gwq tmux; do
  if command -v "$tool" >/dev/null 2>&1; then printf '  [ok] %s: %s\n' "$tool" "$(command -v "$tool")"; else printf '  [missing/optional] %s\n' "$tool"; fi
done
if [[ -d "$project_root" ]]; then echo '  [ok] RTL project path exists'; else echo '  [missing] RTL project path'; fi
if command -v rtl-eda-check >/dev/null 2>&1; then rtl-eda-check; fi
REMOTE_CHECK
}

install_remote() {
  detect_local
  ensure_config
  if [[ ! -s "$TEAM_CONFIG" ]]; then prompt_config; fi
  remote_check
  if ask_yes 'Sync remote dotfiles and run the remote setup step now?'; then
    "$REPO_ROOT/scripts/rtl-connect" --sync-only
    printf '\nRemote dotfiles configured. Review the EDA report above; licensed tools and Slang Server availability depend on your VM setup.\n'
  else
    printf 'Remote setup skipped. Run scripts/rtl-connect --sync-only when ready.\n'
  fi
}

check_all() {
  detect_local || true
  if ! command -v python3 >/dev/null 2>&1; then
    printf '\nCannot read the Hjson config until Python 3 is installed.\n'
    return 0
  fi
  ensure_config
  if [[ -s "$TEAM_CONFIG" ]]; then remote_check; else printf '\nRemote check skipped: complete local setup to create team.env.\n'; fi
}

if [[ "$MODE" == menu ]]; then
  if ! has_tty; then usage >&2; exit 2; fi
  printf 'RTL Dotfiles setup\n  1) Local check and install\n  2) Remote check and install\n  3) Local then remote\n  4) Check local and remote only\n'
  read -r -p 'Choose [1-4]: ' choice
  case "$choice" in 1) MODE=local ;; 2) MODE=remote ;; 3) MODE=all ;; 4) MODE=check ;; *) echo 'Invalid selection.' >&2; exit 2 ;; esac
fi

case "$MODE" in
  local) install_local ;;
  remote) install_remote ;;
  all) install_local; remote_check; if ask_yes 'Continue with remote dotfiles synchronization?'; then "$REPO_ROOT/scripts/rtl-connect" --sync-only; fi ;;
  check) check_all ;;
esac
