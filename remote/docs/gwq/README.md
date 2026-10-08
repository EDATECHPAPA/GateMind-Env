# Remote RTL worktrees with gwq

All RTL source repositories live on the VMware host, so `gwq` must run there. The shared configuration is linked from `remote/.config/gwq/config.toml` to `~/.config/gwq/config.toml` by `rtl-connect`.

## Install gwq on VMware

Install a reviewed release using your organization's approved package source. The upstream project also documents Homebrew and Go installation methods: <https://github.com/d-kuro/gwq>. For Go installation, its documented command is:

```sh
go install github.com/d-kuro/gwq/cmd/gwq@latest
```

Make sure `$(go env GOPATH)/bin` is on `PATH`. `rtl-connect` reports whether `gwq` is present; it does not install software or execute third-party installers.

## Use it from the workstation

```sh
rtl-remote worktree list
rtl-remote worktree add --new feature/my-change
rtl-remote worktree add --existing feature/review
rtl-connect --worktree feature/my-change
```

In a Herdr pane, `prefix+Alt+W` opens the remote interactive `gwq cd` selector. Once in the selected worktree, run `nvim` as usual.

Pi can target a worktree explicitly:

```sh
rtl-remote --worktree feature/my-change status
rtl-remote --worktree feature/my-change read -- rtl/top.sv
rtl-remote --worktree feature/my-change exec -- rtl-lint rtl/top.sv
```

Worktree paths are resolved on the VMware host and checked against the Git common directory of `RTL_PROJECT_ROOT`. Read/write/patch paths remain confined to the selected worktree. Use a distinct worktree for each concurrent agent or task; merge branches through the team's normal Git review process.
