---
name: rtl-synthesizability-gate
description: Assess RTL synthesizability with the project's available elaboration/lint/synthesis evidence and explicit tool limitations.
---

# RTL Synthesizability Assessment

Use before synthesis handoff or when asked whether RTL is synthesizable. This is a scoped assessment; only a completed configured tool flow can establish the corresponding result.

1. Identify RTL scope, top/filelist, defines/parameters, project synthesis instructions, and available lint/elaboration/synthesis reports through `rtl-remote`.
2. Inspect actual reports for parse/elaboration errors, inferred latches, unsupported constructs, unresolved modules, unintended memories, and unmapped cells. Record tool/version and exact command.
3. If asked to run a check, use the project's documented tool flow. A parser failure due to unsupported language syntax is NOT APPLICABLE for that tool, not proof of unsynthesizability. Do not silently substitute generic Yosys for a commercial flow.
4. Separate static code concerns, elaboration evidence, synthesis evidence, and full technology-mapped signoff. A lint pass is not a synthesis pass.
5. Report exact scope, observed findings, missing prerequisites, and whether the declared project gate is met. Do not create a hard FAIL gate unless the project defines one.

Do not modify RTL to satisfy a check unless separately requested. Never claim synthesizability from source review alone.
