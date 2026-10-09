---
name: rtl-sva
description: Derive, review, and optionally verify requirement-traceable SystemVerilog assertions for remote RTL using the project's documented tool flow.
---

# RTL SVA Workflow

Use this when the task asks for assertions, assertion review, formal properties, or property-based verification. This workflow complements `rtl-design` and `rtl-review-signoff`; it does not replace simulation, lint, CDC analysis, or full signoff.

When Pi Subagent support is available, delegate the property pass to `rtl-sva-engineer`; otherwise follow this workflow directly.

## Workflow

1. Confirm the selected remote checkout/worktree with `rtl-remote status` or `rtl-remote --worktree NAME status`.
2. Read applicable requirements, interface/microarchitecture docs, RTL, clock/reset contract, current assertions, simulator/formal versions, and existing filelist/build scripts through `rtl-remote`.
3. Build a property table before writing code: requirement or verification intent, safety/liveness/reachability class, clock, reset condition, inputs/assumptions, expected DUT behavior, and intended evidence source.
4. Draft properties using project conventions. Define exact sampling semantics, especially around reset, handshake completion, `$past`, `$rose`, and `$stable`. Justify every `assume` using an interface contract; avoid tautologies and over-constraining the DUT.
5. Include cover properties for required scenarios where supported. Check that each assertion antecedent can be reached and that reset disabling does not mask required behavior.
6. Follow the project's established location and filelist conventions for inline assertions, checker modules, or bind files. If none exists, propose the layout and ask for direction before introducing a new formal structure.
7. Present proposed files and property mapping before writing. After authorization, write only agreed assertion/harness/report files through `rtl-remote`.
8. Run checks only when requested or required by the project task, using the existing project flow. Record the exact command, tool/version, mode, bound/depth, result, and log/counterexample path.

## Evidence rules

- Property source review is `[reasoning]`; it is not proof.
- Compilation establishes syntax/elaboration only, not property correctness.
- A bounded model check pass applies only to its reported bound and assumptions.
- Call a property proven only when the actual configured proof completed successfully; identify induction, engine, assumptions, and scope.
- Report counterexamples and vacuity concerns. A failed or unsupported run is not a pass.
- Do not assume SBY, `sv2v`, Yosys, commercial formal tools, or a specific concurrent-SVA subset is installed or appropriate.

## Completion report

List the remote worktree and artifacts read/changed; property-to-requirement mapping; assumptions and covers; simulator/formal setup; checks actually run and their limits; counterexamples, vacuity risks, and remaining gaps.
