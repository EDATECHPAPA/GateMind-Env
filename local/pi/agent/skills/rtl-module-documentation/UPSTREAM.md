# Upstream notes

- Project: [babyworm/rtl-agent-team](https://github.com/babyworm/rtl-agent-team)
- Related upstream area: [`skills/rtl-document`](https://github.com/babyworm/rtl-agent-team/tree/main/skills/rtl-document)
- License: MIT, see the upstream [LICENSE](https://github.com/babyworm/rtl-agent-team/blob/main/LICENSE)
- Reviewed: 2026-10-09

This Pi adaptation keeps per-module documentation and the split between source facts and interpretive explanation. It omits the upstream Verible extractor/template scripts, fixed port-prefix conventions, and Claude task fan-out; this repository does not select Verible as a documentation dependency or mandate a module-doc format. Synthesis information is included only from existing, configuration-matched reports.
