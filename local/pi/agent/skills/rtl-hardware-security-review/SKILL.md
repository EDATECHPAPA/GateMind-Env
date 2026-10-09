---
name: rtl-hardware-security-review
description: Review RTL security properties for secrets, access control, debug exposure, reset lifecycle, side channels, and fault response.
---

# RTL Hardware Security Review

Use when a project has security-sensitive assets or explicitly requests a hardware security review. This is a design review, not a certification or penetration test.

1. Establish the threat model, security target, trusted boundary, security-relevant requirements, and relevant RTL/register/debug/boot artifacts. Access project data through `rtl-remote`.
2. Inventory secrets and sensitive state, ingress/egress paths, privilege checks, debug/trace access, reset/zeroization lifecycle, and security decisions.
3. Review applicable concerns: data-dependent timing/control, power/EM side-channel claims and countermeasures, fault response, debug locks, access control, secure boot/rollback, and secret clearing. Only assess concerns within the provided design and threat model.
4. Cite concrete source evidence. Separate observed design behavior from properties that require simulation, formal analysis, physical measurement, or security lab testing. Missing evidence is not proof of vulnerability or protection.
5. Give defensive recommendations and impact. Do not provide exploit procedures or claim compliance/certification without the required evaluation evidence.

Do not modify RTL. Use project severity rules; if none exist, describe risk without inventing a mandatory severity scheme. Report assumptions, unreviewed scope, and validation needs.
