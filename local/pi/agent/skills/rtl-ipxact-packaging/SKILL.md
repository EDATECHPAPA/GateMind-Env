---
name: rtl-ipxact-packaging
description: Prepare an IP-XACT component description from authoritative RTL and project interface/register sources.
---

# RTL IP-XACT Packaging

Use this when a project requests an IEEE 1685 IP-XACT component description for RTL integration. The package is a derived artifact; RTL and the project's register/interface source remain authoritative.

## Workflow

1. Confirm the requested IP-XACT revision, consumer tool requirements, output location, vendor/library/name/version identifiers, and project naming conventions. Do not assume IEEE revision or vendor identifiers.
2. Identify the authoritative top-level RTL, parameter/define configuration, interface description, and register map if present. Read related project docs and use `rtl-remote` for all project access.
3. Extract ports and directions exactly. Resolve widths only for an explicit parameter configuration; preserve expressions where the selected IP-XACT revision and consumer support them. Record unresolved widths instead of guessing.
4. Add bus interfaces only when the interface and protocol revision are explicitly established by source artifacts. Add memory maps/register fields only from an authoritative register map. Never infer register addresses or access semantics from names.
5. Generate/update only the requested package files. Do not modify RTL or make generated XML the new source of truth.
6. Validate well-formed XML and, when the project provides an approved schema/validator, validate against that exact schema and record its version and result. Do not claim standards compliance from XML parsing alone.

## Output

List source artifacts, IP-XACT revision and identifiers, generated files, unmapped or unresolved items, and validation evidence. Clearly distinguish syntactic XML validity from schema validation and consumer-tool import validation.
