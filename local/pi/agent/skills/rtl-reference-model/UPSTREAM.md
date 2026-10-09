# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Related upstream areas: `skills/ref-model/SKILL.md` and `agents/ref-model-dev.md`
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/main/LICENSE)
- Reviewed: 2026-10-09

This Pi workflow adapts the independent reference-model and bit-accuracy concepts. No upstream source file was copied verbatim. The original assumes a pure C11/DPI-C model and includes codec-specific conformance, fixed memory abstractions, and bandwidth estimates; this project instead selects model language and timing semantics from the user's project/testbench contract.
