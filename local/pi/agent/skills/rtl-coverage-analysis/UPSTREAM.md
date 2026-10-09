# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Reviewed snapshot: commit `56c02875d77bd7b6d44fe9c5acd27d7d03f34b12` (2026-10-07), local clone `/tmp/rtl-agent-team-upstream-20261009`
- Related upstream files: [`agents/coverage-analyst.md`](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/agents/coverage-analyst.md), [`skills/rtl-p5s-coverage-analyze`](https://github.com/babyworm/rtl-agent-team/tree/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/skills/rtl-p5s-coverage-analyze), and [`skills/rtl-p5s-coverage-policy`](https://github.com/babyworm/rtl-agent-team/tree/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/skills/rtl-p5s-coverage-policy)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/56c02875d77bd7b6d44fe9c5acd27d7d03f34b12/LICENSE)

This adaptation keeps report-driven gap analysis, requirement/test-plan traceability, and risk-based scenario recommendations. It omits fixed coverage thresholds, mandatory three-round loops, specific Verilator/lcov parsers, automated test generation, and automatic exclusions; those depend on the actual project's verification and approval flow.
