---
name: rtl-formal-review
description: Review existing RTL formal properties and proof results for requirement traceability, sound assumptions, vacuity, proof bounds, and honest evidence claims.
---

# RTL Formal Verification Review

Use this after formal properties or proof results exist and need quality review. It complements `rtl-sva` property development and does not replace protocol, CDC, or full RTL signoff.

When Pi Subagent support is available, delegate the read-only review to `rtl-formal-reviewer`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree and exact proof run. Read properties, assumptions, covers, harness/configuration, tool/version, raw logs/results, requirements, and relevant design contracts through `rtl-remote`.
2. Determine the actual semantics and proof mode: simulation assertion, bounded check, induction/PDR, equivalence, or another project-supported flow. Record bounds, assumptions, cutpoints, black boxes, and scope.
3. Map every property to a requirement or stated verification intent. Review clock/reset semantics, antecedent and consequent, temporal range, parameter/configuration coverage, and whether the claim matches the property.
4. Assess assumptions against the approved environment/interface contract. Flag unconstrained inputs and over-constraints; do not assume a numeric assert/assume ratio establishes quality.
5. Assess vacuity using actual reachability evidence where available. Distinguish `Vacuity risk`, `Evidence of vacuity`, and `Not assessed`; absence of a cover property alone does not prove vacuity.
6. Check the report against raw results: failed, unknown, timeout, bounded pass, and proven results must remain distinct. A cover hit is reachability evidence, not proof of an assertion.
7. Provide a prioritized review and missing evidence. Run no proof by default; if a proof run is explicitly requested, use only the project's existing command and report its full provenance.

## Guardrails

- Do not modify assertions, assumptions, harnesses, RTL, or proof configs during review.
- Do not claim unbounded correctness from BMC or a bounded pass.
- Do not label assertions vacuous without reachability evidence.
- Do not prescribe a solver/engine or assume SBY, commercial formal tools, or a particular SVA subset.
- Compilation and lint do not establish formal proof quality.

## Completion report

List worktree/run, tool/version/engine, artifacts reviewed, property traceability, assumptions/covers, actual bounds and results, prioritized findings, and proof limits.
