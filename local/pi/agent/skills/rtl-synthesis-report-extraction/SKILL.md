---
name: rtl-synthesis-report-extraction
description: Extract and normalize metrics from existing synthesis reports while preserving run provenance and units.
---

# Synthesis Report Extraction

Use to turn existing synthesis logs/reports into a structured summary for later review. This does not run synthesis or determine signoff.

1. Identify report files and associate them with the exact design revision, top, tool/version, run stage, library/corner, constraints, and configuration.
2. Extract only metrics explicitly present: cell/area counts, sequential counts, inferred memories/latches, timing/slack, power/activity, warnings, errors, and unmapped objects. Preserve units and report labels.
3. Keep metrics from different runs/stages separate. Do not combine synthesis area with routed timing or compare unlike libraries/corners as if comparable.
4. Compare to project budgets only when units, operating conditions, and metric definitions match. Otherwise label comparison unavailable.
5. Cite source report and section/line for each extracted value. Missing values remain unavailable; do not estimate from generic-library proxies unless explicitly requested and clearly labeled.

Save a normalized summary only when requested and follow the project schema. Report parse ambiguity and tool-specific terms that need owner interpretation.
