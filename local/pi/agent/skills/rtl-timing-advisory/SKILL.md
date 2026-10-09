---
name: rtl-timing-advisory
description: Explain timing bottlenecks and compare RTL-level optimization options from existing STA and synthesis evidence.
---

# RTL Timing Advisory

Use when a user asks for timing improvement ideas based on existing reports.

1. Collect revision, constraints, libraries/corner, tool settings, path groups, and matching synthesis/STA reports.
2. Identify critical paths and classify delay evidence: logic depth, fanout, muxing, arithmetic, routing, or constraint/setup effects.
3. Offer bounded RTL/architecture options with expected tradeoffs and validation experiments; label hypotheses clearly.
4. Preserve cycle behavior and protocol unless the owner approves a latency/interface change. Do not estimate gains without sourced data.
5. Keep this advisory separate from constraint review and signoff; do not edit or run optimization flows unless explicitly requested.
