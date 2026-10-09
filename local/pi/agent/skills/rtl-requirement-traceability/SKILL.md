---
name: rtl-requirement-traceability
description: Trace approved RTL requirements through design artifacts, implementation, verification intent, and available evidence.
---

# RTL Requirement Traceability

Use this workflow to assess whether requirements have a clear path from source to design and verification, or to audit an existing trace matrix. It complements `rtl-test-planning` and `rtl-coverage-analysis`; it does not replace design or signoff review.

All project files live on VMware. Use `rtl-remote` for reads and writes. Preserve the project's requirement IDs, schema, and document layout; do not impose REQ-XXXX or an upstream JSON format.

## Workflow

1. Identify the authoritative, approved requirement sources and relevant architecture, microarchitecture, RTL, assertions, test plan, tests, and run evidence. Record missing inputs.
2. Build both directions of the trace: requirement → design/RTL/assertion/test/evidence, and each test/assertion → requirement. Include source paths and line or section references where available.
3. Check that each claimed verification item actually stimulates the behavior, checks an expected result, and would fail if the requirement were violated. A test name, coverage point, or unrun plan alone is not proof of behavior.
4. Separate implementation/design trace from verification trace. Mark each link as evidenced, planned, missing, ambiguous, or not applicable with a reason. Distinguish a planned test from an executed test and a test result from a passing requirement.
5. Report orphan requirements, orphan tests/assertions, unclear ownership, conflicting sources, and gaps. Do not infer satisfaction from an implementer's summary.
6. If asked to save a matrix, use the project's existing location and format. Otherwise return the matrix in the response. Never silently create or rewrite the project's requirement schema.

## Evidence and status

Every verified claim needs a concrete artifact reference. A requirement can be implemented without adequate verification evidence; report those states separately. Use `unknown` or `not assessed` when inputs are absent, not PASS. Recommend fixes without changing requirements or test intent.

Do not run simulation, formal, lint, or coverage commands unless requested or required by the task. Record the exact existing evidence inspected and its limits.

## Output

Provide a concise summary and a bidirectional trace matrix with requirement ID, design/RTL evidence, assertion/test links, execution evidence, status, gap, and next action. Preserve project terminology and status vocabulary.
