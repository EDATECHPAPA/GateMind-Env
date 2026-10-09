---
name: rtl-integration-testing
description: Verify cross-module connectivity, reset/clock propagation, handshakes, and end-to-end behavior using project-native benches.
---

# RTL Integration Testing

Use for dynamic or static verification across multiple RTL modules.

1. Confirm participating module revisions, integration top, approved boundary contracts, testbench, and available end-to-end oracle.
2. Check connectivity and width/direction consistency before interpreting dynamic results. Mark constructs the checker cannot analyze.
3. Test agreed data flow, reset/clock behavior, backpressure/handshakes, and end-to-end results against an authoritative oracle.
4. Separate skipped checks from passes; do not fabricate expected data when no oracle exists.
5. Keep RTL unchanged during a test-only task and report exact commands, results, and limits.

Do not require upstream tier names, JSON schemas, fixed test order, or automatic merge gates.
