---
name: rtl-functional-closure-review
description: Assess requirement-level functional verification completeness across module, block, and top scopes from existing evidence.
---

# RTL Functional Closure Review

Use to assess whether existing functional verification evidence covers the requested design scope. This is an audit of evidence, not an automatic regression orchestrator.

1. Identify the scope (module/block/top), approved requirements and acceptance criteria, tests/assertions, regression results, coverage reports, and exact design/test revisions through `rtl-remote`.
2. Build a matrix from requirement/criterion to test or property, execution result, and report location. Distinguish planned, implemented, executed, passed, failed, skipped, and unverified.
3. Assess scope hierarchy: module tests for local behavior, block tests for interactions, and top tests for end-to-end behavior. Do not promote lower-level results to top-level proof.
4. Apply project-defined closure criteria only. If none exist, report evidence and gaps without inventing coverage thresholds or a PASS gate.
5. Recommend missing tests or reruns. Run jobs or modify artifacts only if separately requested.

Output includes examined revisions, trace matrix, scope-specific evidence, gaps, and closure limitations. Owner decides gate status.
