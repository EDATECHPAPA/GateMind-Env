---
name: rtl-lint-triage
description: Triage existing RTL lint diagnostics into actionable source issues, configuration issues, and justified exceptions.
---

# RTL Lint Triage

Use to interpret an existing lint log or requested lint run and prioritize findings.

1. Capture tool/version, command, configuration, filelist, and source revision for the report.
2. Group diagnostics by root cause and affected design area; distinguish RTL defects, configuration gaps, tool limitations, and existing waivers.
3. Explain each priority finding with source location, likely impact, and a minimal correction or evidence needed.
4. Preserve project waiver policy. Never suppress a warning merely to obtain a clean run; do not assume all warnings have equal severity.
5. If running lint is requested, use the documented project helper/command and report the exact result.
