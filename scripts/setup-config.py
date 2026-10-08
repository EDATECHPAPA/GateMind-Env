#!/usr/bin/env python3
"""Read and validate the JSON-compatible subset of Hjson used by setup.sh."""
import json
import os
import shlex
import sys


def fail(message):
    print(message, file=sys.stderr)
    raise SystemExit(2)


if len(sys.argv) < 3:
    fail("Usage: setup-config.py get CONFIG KEY | write-env CONFIG ENV_FILE")

command, config_path = sys.argv[1:3]
try:
    with open(config_path, encoding="utf-8") as stream:
        config = json.load(stream)
except (OSError, json.JSONDecodeError) as error:
    fail(f"Cannot read Hjson-compatible setup config {config_path}: {error}")

if config.get("schemaVersion") != 1:
    fail("Unsupported or missing schemaVersion (expected 1).")

if command == "get" and len(sys.argv) == 4:
    keys = sys.argv[3].split(".")
    value = config
    for key in keys:
        if not isinstance(value, dict) or key not in value:
            fail(f"Missing config key: {sys.argv[3]}")
        value = value[key]
    if isinstance(value, bool):
        print("true" if value else "false")
    elif isinstance(value, (str, int, float)):
        print(value)
    else:
        fail(f"Config value is not a scalar: {sys.argv[3]}")
elif command == "write-env" and len(sys.argv) == 4:
    remote = config.get("remote", {})
    host = remote.get("sshHost", "")
    project = remote.get("projectRoot", "")
    dotfiles = remote.get("dotfilesRoot", "")
    if not host or any(c.isspace() for c in host):
        fail("remote.sshHost must be a non-empty SSH alias without whitespace.")
    for name, value in (("remote.projectRoot", project), ("remote.dotfilesRoot", dotfiles)):
        if not isinstance(value, str) or not value.startswith("/") or "\n" in value or "\r" in value or "CHANGE_ME" in value:
            fail(f"{name} must be an absolute path without newlines.")
    os.makedirs(os.path.dirname(os.path.abspath(sys.argv[3])), exist_ok=True)
    with open(sys.argv[3], "w", encoding="utf-8") as stream:
        stream.write(f"RTL_SSH_HOST={shlex.quote(host)}\n")
        stream.write(f"RTL_PROJECT_ROOT={shlex.quote(project)}\n")
        stream.write(f"RTL_REMOTE_DOTFILES={shlex.quote(dotfiles)}\n")
    os.chmod(sys.argv[3], 0o600)
else:
    fail("Unknown command or wrong number of arguments.")
