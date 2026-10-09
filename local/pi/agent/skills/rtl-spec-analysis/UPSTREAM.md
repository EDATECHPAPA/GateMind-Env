# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Related upstream areas: `skills/p1-spec-research/` and `agents/spec-analyst.md`
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/main/LICENSE)
- Reviewed: 2026-10-09

This Pi skill and Subagent are a project-specific rewrite of the Phase 1 requirements-analysis workflow. No upstream file was copied verbatim. The adaptation routes all project access through this repository's `rtl-remote` workflow and does not impose the upstream Claude plugin runtime, `.rat` state, or JSON schema.
