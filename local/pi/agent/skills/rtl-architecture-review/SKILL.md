---
name: rtl-architecture-review
description: Review a proposed RTL block architecture against approved requirements, interfaces, and implementation constraints.
---

# RTL Architecture Review

Use for read-only review of an existing architecture proposal or design note.

1. Gather approved requirements, architecture diagrams/notes, interface contracts, clock/reset assumptions, and stated area/latency/throughput targets.
2. Review block boundaries, ownership, data/control paths, backpressure, buffering, reset/clock domains, error paths, and parameterization.
3. Trace each material concern to a requirement or concrete source. Label missing evidence and unresolved choices; propose options with explicit tradeoffs.
4. Treat estimates as valid only when their assumptions and source are documented. Do not invent memory latency, gate counts, or performance targets.

Report findings by severity and evidence. Do not silently rewrite the architecture or make owner decisions.
