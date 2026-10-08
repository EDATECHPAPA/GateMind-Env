# Team Pi defaults

- Treat this repository as shared configuration; do not add hostnames, user paths, credentials, model tokens, or EDA license values.
- For RTL/UVM source on VMware, use the `rtl-remote` skill and `rtl-remote` command. Do not create a local shadow copy of remote RTL as the source of truth.
- Read relevant specs, filelists, package dependencies, and existing coding conventions before editing. Keep changes scoped and explain the affected modules/interfaces.
- Run only the requested checks. For EDA commands, use the remote host and report the exact command, exit code, and relevant log path.
- Ask before destructive operations such as deleting project files, cleaning generated work areas, or changing shared constraints.
- Do not print or copy secret values from the remote host, shell environment, or license configuration into prompts or output.
