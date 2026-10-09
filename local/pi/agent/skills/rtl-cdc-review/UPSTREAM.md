# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Related upstream areas: [`agents/cdc-reviewer.md`](https://github.com/babyworm/rtl-agent-team/blob/main/agents/cdc-reviewer.md), [`agents/p5s-cdc-orchestrator.md`](https://github.com/babyworm/rtl-agent-team/blob/main/agents/p5s-cdc-orchestrator.md), and [`skills/rtl-p5s-cdc-verify`](https://github.com/babyworm/rtl-agent-team/tree/main/skills/rtl-p5s-cdc-verify)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/main/LICENSE)
- Reviewed: 2026-10-09

This Pi adaptation adds a scoped CDC/RDC reviewer and reuses this repository's existing reset/CDC checklist and `rtl-cdc` discovery helper. It does not copy the upstream parallel orchestration, vendor goals, generated constraints, or claim tool signoff when no approved project flow exists.
