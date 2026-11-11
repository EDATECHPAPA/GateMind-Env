# Team Pi defaults

- Treat this repository as shared configuration; do not add hostnames, user paths, credentials, model tokens, or EDA license values.
- For RTL/UVM source on VMware, use the Pi Bash tool, which routes to the selected remote worktree by default; use local `rtl-*` commands for workflow management. Do not create a local shadow copy of remote RTL as the source of truth.
- Read relevant specs, filelists, package dependencies, and existing coding conventions before editing. Keep changes scoped and explain the affected modules/interfaces.
- Run only the requested checks. For EDA commands, use the remote host and report the exact command, exit code, and relevant log path.
- For a requested EDA command that may outlive the SSH/Pi call, start it with `rtl-job [--worktree NAME] start --kind KIND -- PROGRAM [ARGS...]`, then poll its status and inspect its log. Choose the matching kind (for example, `simulation` or `lint`) when the result must count toward workflow completion; the runner records the real exit code and checks that the source fingerprint stayed stable. Review the completed result before reporting it.
- Ask before destructive operations such as deleting project files, cleaning generated work areas, or changing shared constraints.
- Do not print or copy secret values from the remote host, shell environment, or license configuration into prompts or output.
- Remote workflow state is `.rtl-workflow/`, not a remote agent runtime. Use `rtl-task`, `rtl-status`, and `rtl-finish` for task/evidence tracking. A done task is not verification evidence. Never register a successful check unless the requested command actually ran through `rtl-remote workflow check`.
- When invoking a phase skill, record it with `/rtl-skill NAME`; mark each actual completion criterion with `/rtl-criterion NAME` and close the activation with `/rtl-skill-done`. These are explicit attestations, not automatic proof. After updating P6 review artifacts run `/rtl-review p6`; after validating an upstream spec cascade record the fresh PASS report with `/rtl-cascade-pass PHASE --report PATH`.
