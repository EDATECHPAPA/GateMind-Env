#!/usr/bin/env bash
set -u

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
MAIN_SCRIPT="$SCRIPT_DIR/setup-main.sh"

if ! syntax_output="$(bash -n "$MAIN_SCRIPT" 2>&1)"; then
  printf 'ERROR: setup script syntax check failed: %s\n' "$MAIN_SCRIPT" >&2
  printf '%s\n' "$syntax_output" >&2
  exit 2
fi

exec bash "$MAIN_SCRIPT" "$@"
