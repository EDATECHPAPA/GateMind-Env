---
name: rtl-uvm-configuration-review
description: Review UVM configuration, virtual interface propagation, factory usage, and test selection for consistency.
---

# UVM Configuration Review

Use when UVM components fail to receive configuration or tests behave inconsistently.

1. Trace config creation and propagation from test/env to agents and components; verify paths and types match.
2. Check virtual interface set/get ordering and handle failures explicitly.
3. Inspect factory registration/overrides and test selection to ensure intended component types are instantiated.
4. Report concrete lookup paths, types, creation order, and likely failure point.

Follow project conventions; do not prescribe a universal config_db path or factory naming pattern.
