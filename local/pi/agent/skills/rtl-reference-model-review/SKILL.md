---
name: rtl-reference-model-review
description: Review a reference model against approved specifications and RTL bit-vector semantics before it is trusted as a verification oracle.
---

# Reference Model Review

Use this to audit an existing C/C++/Python/SystemC model. The approved specification is the authority; RTL is useful for comparing encoding and cycle/interface semantics, not for redefining intent.

1. Identify model sources, approved spec, model interface, relevant RTL types, build configuration, and existing tests via `rtl-remote`.
2. Trace algorithm steps to spec sections. Check fixed-point widths, signedness, truncation, rounding, saturation/wrap, endianness, latency abstraction, and boundary cases.
3. Inspect determinism and language hazards (such as C overflow/undefined behavior or Python unbounded integers) relevant to the model. Treat build/test results as evidence only when the exact command and environment are known.
4. Report mismatches and unverified claims with file:line/section references. Do not use agreement with RTL alone as proof if both may share a misunderstanding.
5. Do not edit the model or run builds/tests unless requested. State which properties require execution, independent vectors, or expert review.

Output: spec-to-model map, numeric semantics table, boundary/interface findings, build/test evidence, and limitations. Never claim the oracle is trustworthy merely because it compiles.
