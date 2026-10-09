---
name: rtl-refactor-risk-classification
description: Classify a proposed RTL refactor by its potential impact on behavior, timing, interfaces, and verification assumptions.
---

# RTL Refactor Risk Classification

Use before a refactor to define review depth and approval needs.

1. Describe the proposed files and transformations, then compare them with the approved behavior and interface/timing contracts.
2. Classify as low risk only when evidence supports unchanged behavior and contracts; raise risk for state, arithmetic, reset, CDC, pipeline, interface, or test-observation changes.
3. State evidence needed to support equivalence and list affected verification artifacts.
4. If the proposal can change specified behavior or contract, stop for owner review before implementation.

Classification is advisory and project policy governs approval. Never auto-apply changes based on a risk label.
