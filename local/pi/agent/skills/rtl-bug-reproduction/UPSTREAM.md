# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Reviewed snapshot: commit `56c02875d77bd7b6d44fe9c5acd27d7d03f34b12` (2026-10-07), local clone `/tmp/rtl-agent-team-upstream-20261009`
- Related upstream files: [`skills/rtl-bug-repro`](https://github.com/babyworm/rtl-agent-team/tree/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/skills/rtl-bug-repro), [`agents/p4s-bugfix-orchestrator.md`](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/agents/p4s-bugfix-orchestrator.md), and [`agents/waveform-analyzer.md`](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/agents/waveform-analyzer.md)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/LICENSE)

This adaptation keeps failure isolation and separates reproduction from the already-added waveform analysis. It omits automatic VCD diffing, fixed output paths, test generation by a cocotb verifier, and mandatory simulator execution.
