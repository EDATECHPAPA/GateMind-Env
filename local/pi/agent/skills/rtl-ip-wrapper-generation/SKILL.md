---
name: rtl-ip-wrapper-generation
description: Create project-conformant wrappers for third-party RTL IP from authoritative interfaces and datasheets.
---

# Third-Party RTL IP Wrapper Generation

Use when integrating third-party IP (memory, clocking, DSP, PHY, or other block) that has an authoritative port/parameter description. This generates an adapter wrapper; it does not validate the IP implementation.

1. Confirm IP source/descriptor, license/use constraints, top module, project wrapper conventions, destination, and required adapter behavior through `rtl-remote`.
2. Read every vendor port and parameter. Map each project-facing signal to a vendor port with direction, width, polarity, and clock/reset domain. Use the project interface contract for the wrapper API.
3. Identify required clock/reset/polarity adaptation and parameter values. Tie off a port only with a documented reason and when the IP documentation permits it. Flag width mismatch or unknown semantics for owner decision; never truncate, extend, or invert silently.
4. Present the mapping and output path before writing when scope is not explicit. Implement only the approved wrapper. Preserve IP sources and avoid editing vendor files.
5. Run lint/elaboration only when requested or required, using project tools. Report every unmapped/tied port, validation command, and remaining integration work.

Do not assume naming conventions from other repositories, infer protocol from names alone, or claim full IP integration from a wrapper-only review.
