---
name: rtl-requirement-implementation-audit
description: Audit whether approved functional requirements are visibly implemented in RTL and identify unsupported or partial mappings.
---

# Requirement-to-RTL Implementation Audit

Use to check implementation coverage, distinct from the broader requirements-to-tests trace matrix.

1. Read authoritative approved requirements, architecture/microarchitecture allocations, RTL hierarchy, and any implementation evidence through `rtl-remote`.
2. For each in-scope requirement, map intended feature to design allocation and concrete RTL module/signals/logic with file:line citations.
3. Classify implemented, partially implemented, not located, ambiguous, or not applicable (with rationale). Distinguish absent code from behavior implemented indirectly or through an IP/macro whose source is outside scope.
4. Check for missing implementation and semantic deviations against requirement intent. Do not mark a requirement satisfied from comments, names, or an implementer's claim alone.
5. Report coverage denominator, excluded requirements, uninspected dependencies, and owner questions. Do not infer test verification from implementation presence.

Do not modify RTL, create an automatic gate, or impose universal ID/severity schemas. Verification trace is handled separately by `rtl-requirement-traceability`.
