# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Reviewed snapshot: commit `56c02875d77bd7b6d44fe9c5acd27d7d03f34b12` (2026-10-07), local clone `/tmp/rtl-agent-team-upstream-20261009`
- Related upstream file: [`agents/waveform-analyzer.md`](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/agents/waveform-analyzer.md); waveform diff helper is bundled in [`skills/rtl-bug-repro`](https://github.com/babyworm/rtl-agent-team/tree/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/skills/rtl-bug-repro)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/LICENSE)

This Pi adaptation keeps evidence-based causal tracing and read-only diagnosis. It omits hard-coded GTKWave/python-vcd tooling and the bundled VCD diff script; available formats and tools must be discovered on each VMware host. RTL changes and reproducing the failure remain separate tasks.
