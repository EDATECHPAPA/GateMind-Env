---
name: rtl-spec-to-uarch-review
description: Check a proposed microarchitecture draft for traceable coverage of approved specification behavior.
---

# Specification to Microarchitecture Review

Use to review a draft microarchitecture against an approved specification before RTL implementation.

1. Identify the authoritative spec revision and the draft's declared scope.
2. Map each applicable behavior, sequence, boundary, error response, and timing requirement to an architecture element or mark it unresolved/not applicable with justification.
3. Check that state, data/control ownership, interfaces, reset, and latency assumptions are explicit enough for implementation and verification.
4. Record unsupported design decisions as questions; do not fill gaps with convention or infer behavior from an existing RTL implementation.

Deliver a trace table and prioritized gaps. This is a review, not the authoring workflow in `rtl-microarchitecture`.
