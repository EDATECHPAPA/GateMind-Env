---
name: rtl-implementation
description: Implement approved RTL behavior from a reviewed microarchitecture and project conventions.
---

# RTL Implementation

Use when an implementation task authorizes creating or changing synthesizable RTL on the remote VMware checkout.

1. Read the approved requirements, microarchitecture, interface contract, target files, and nearby coding conventions through `rtl-remote`.
2. Identify unresolved behavior, reset semantics, latency, parameter bounds, and error handling. Ask for missing decisions instead of inventing them.
3. Make the smallest coherent RTL change. Preserve established naming, port conventions, and language version; avoid unrelated cleanup.
4. Check the diff for unintended interface or behavior changes. Run lint/elaboration/simulation only when requested or required by the task, using the project's configured commands.
5. Report changed paths, requirement-to-code mapping, checks actually run, and remaining uncertainty.

Do not infer microarchitecture from an incomplete spec or claim synthesis/timing signoff from source inspection.
