# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Reviewed snapshot: commit `56c02875d77bd7b6d44fe9c5acd27d7d03f34b12` (2026-10-07), local clone `/tmp/rtl-agent-team-upstream-20261009`
- Related upstream files: [`skills/rtl-p5s-uvm-verify`](https://github.com/babyworm/rtl-agent-team/tree/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/skills/rtl-p5s-uvm-verify) and [`agents/p5s-uvm-orchestrator.md`](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/agents/p5s-uvm-orchestrator.md)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/LICENSE)

This Pi adaptation keeps project-existing UVM execution, per-seed result recording, log preservation, and explicit coverage merge status. It omits the hard-coded commercial-simulator gate, fixed directory layout, automatic environment generation, multi-round coverage loop, and guessed vendor commands. The project must supply the run command and toolchain.
