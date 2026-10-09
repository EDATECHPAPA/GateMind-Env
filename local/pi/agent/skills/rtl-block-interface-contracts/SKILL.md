---
name: rtl-block-interface-contracts
description: Review and document stable module-boundary interfaces and the assumptions shared by producer and consumer blocks.
---

# RTL Block Interface Contracts

Use before implementation or when reviewing a proposed cross-block interface.

1. Identify producer, consumer, signal direction/width, shared types, clock/reset domains, and any existing frozen contract.
2. Make transfer conditions, data stability, backpressure, ordering, reset behavior, and timing explicit where specified.
3. Compare both endpoints and authoritative requirements; flag mismatches and unresolved choices without silently changing a frozen interface.
4. Keep the contract tool- and protocol-neutral unless the project explicitly selects a protocol.

Report the contract artifact, assumptions, incompatibilities, and decisions needed. Do not impose naming patterns or numeric timing rules absent from the repository.
