---
name: rtl-integration-review
description: Review top-level RTL hierarchy for connectivity, widths, parameters, clocks/resets, and interface contract consistency.
---

# RTL Integration Review

Use when reviewing a top-level integration or module-boundary wiring. This is static review unless the user requests a project test flow.

1. Establish top module, complete source/filelist, parameter and define configuration, interface contracts, and project clock/reset mapping. Access via `rtl-remote`.
2. Inventory instances and named/positional/wildcard connections. Compare child ports to parent nets for presence, direction, widths, parameter propagation, intentional ties, and unconnected ports.
3. Trace clock/reset connections and bus channels against architecture and interface documents. Check producer/consumer metadata and field packing where relevant.
4. Use actual project lint/elaboration reports when available. Unparsed constructs or unresolved parameter widths are unknown, not assumed correct. Do not execute simulation/lint unless requested or required.
5. Report each finding at the exact parent instance and child port with evidence. Separate likely defect from intentional tie-off or unused output that requires owner confirmation.

Do not modify RTL or create a testbench unless separately requested. Static connectivity review does not establish end-to-end functionality.
