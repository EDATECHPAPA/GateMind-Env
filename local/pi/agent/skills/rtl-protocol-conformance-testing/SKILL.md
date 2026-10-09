---
name: rtl-protocol-conformance-testing
description: Plan or assess RTL tests against an explicitly selected protocol or standards conformance profile.
---

# RTL Protocol Conformance Testing

Use when a project requires verification against a named protocol revision/profile, beyond a static protocol review.

1. Confirm standard revision, profile/options, normative requirements, approved vectors, reference model, and available simulator/tool flow.
2. Map applicable clauses to tests and expected observations. Separate mandatory cases, selected options, and exclusions.
3. Compare observed outputs to an authoritative oracle or normative expectation; preserve failures with seed/vector and first divergence evidence.
4. Do not label a partial suite as full conformance. Report unsupported features, missing vectors, and tool limits.

This workflow does not assume a video codec, JM/HM, bit-exactness, or a particular vendor tool.
