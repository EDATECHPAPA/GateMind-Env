---
name: rtl-independent-cross-review
description: Provide an independent second review of completed RTL work with evidence, disagreements, and unresolved risks.
---

# Independent RTL Cross-Review

Use after a deliverable is ready for review. This can be performed by a separate Pi Subagent or by a second reviewer the project already supports; it does not require Codex CLI or an external model.

1. Define review scope, acceptance criteria, changed files, and intended behavior. Give the reviewer primary artifacts and relevant contracts, not the implementer's conclusions as authority.
2. Have the second reviewer independently inspect the artifacts and return findings with evidence, severity rationale, and confidence.
3. Compare findings with the primary review. For each, record accepted, disputed with evidence, or unresolved. Do not force consensus or silently discard a disagreement.
4. Re-review only when requested, after a concrete revision. A human owner resolves material disagreement and decides whether to proceed.

Keep the exchange concise and auditable. No automatic fix loop, fixed round count, state files, commit, or phase-gate approval is implied.
