---
name: rtl-stage-gate-review
description: Review a requested RTL phase handoff against project-defined artifacts and evidence, with explicit gaps and human-owned decisions.
---

# RTL Stage Gate Review

Use this to assess a specific phase boundary or delivery handoff. It checks the actual artifacts against project requirements and acceptance rules; it does not automatically approve downstream work.

## Workflow

1. Identify the requested phase/boundary and locate its authoritative project checklist, requirements, handoff contract, and artifact paths. Do not assume fixed phase names or directory layouts.
2. Inspect the actual listed artifacts through `rtl-remote`; do not rely on an implementer's status summary. Cite path and line/section for findings.
3. For each criterion, classify using the project's terms. If none exist, use PASS (evidence present), FAIL (evidence contradicts or required evidence is absent), INCOMPLETE (artifact not yet produced), or NOT APPLICABLE (with reason). Keep unresolved ambiguity visible.
4. Check consistency across the boundary: requirement IDs, interface and parameter contracts, reset/clock assumptions, implementation-to-test links, and required review/run evidence as applicable to this project.
5. Summarize blockers, advisories, missing artifacts, and concrete follow-up actions. State which files and criteria were actually inspected.

## Decision boundary

Return an assessment, not an automatic approval. A human or project-defined owner decides whether a gate passes and whether downstream work begins. Do not invent acceptance thresholds or schema fields, clear stale-state markers, modify deliverables, or run tools unless requested and authorized.

## Output

Boundary and source checklist; criterion-by-criterion status/evidence; blockers and advisories; overall assessment with its basis; uninspected inputs and limitations.
