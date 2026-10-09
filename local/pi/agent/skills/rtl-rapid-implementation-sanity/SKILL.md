---
name: rtl-rapid-implementation-sanity
description: Run a bounded early sanity pass on an authorized RTL implementation before full verification closure.
---

# RTL Rapid Implementation Sanity

Use when the user wants early feedback on a scoped implementation.

1. Confirm the approved microarchitecture and implementation scope are stable enough to code.
2. Review the patch and select a minimal set of available checks: syntax/elaboration, lint, and focused smoke tests as appropriate.
3. Use configured project commands only; distinguish checks run from checks deferred.
4. Report interface mismatches, obvious functional risks, and next verification steps.

This is an early feedback loop, not full regression, CDC/formal signoff, or tapeout readiness. Do not impose mandatory stage gates or auto-retry loops.
