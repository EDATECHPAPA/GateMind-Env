---
name: rtl-ip-instantiation
description: Integrate an existing vendor or reusable RTL IP instance using authoritative port and parameter documentation.
---

# RTL IP Instantiation

Use to connect an existing IP module in a project top or subsystem. Wrapper generation is covered separately.

1. Read the exact IP declaration, datasheet/IP-XACT metadata, supported parameters, clock/reset requirements, and project integration contract.
2. Map every port explicitly. Record intentional tie-offs with rationale; keep widths and conversions visible.
3. Resolve incompatible widths, clocks, reset polarity, or optional-feature settings with the owner before coding.
4. Update only the authorized instantiation and project filelists/configuration. Validate with configured elaboration/lint when requested.

Never guess tie-offs, truncate/extend signals silently, or import naming conventions from another repository.
