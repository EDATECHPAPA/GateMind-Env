---
name: rtl-model-consistency-analysis
description: Compare available reference model, BFM, and RTL outputs on the same vectors to localize model drift.
---

# RTL Model Consistency Analysis

Use when two or more independent behavioral representations exist and need comparison. This is separate from validating one RTL against its approved oracle: agreement among models does not prove the shared behavior is correct.

1. Identify available models, exact revisions/builds, input/output encodings, latency alignment, tolerances, and shared test vectors. Use `rtl-remote`.
2. Confirm outputs correspond to the same inputs and transaction ordering. Align cycles only according to documented behavior; do not remove mismatches through guessed shifts or tolerance.
3. Compare each available pair and record counts, first divergence, expected/actual values, and whether the mismatch is bit-exact or within an explicitly approved tolerance.
4. If two representations agree and one differs, label the outlier as a candidate for investigation, not proven faulty. If all pairs differ, report the conflict without choosing a winner. Missing models reduce scope.
5. Run builds/simulations/comparators only when requested and with project commands. Do not generate vectors unless requested and project stimulus rules are known.

Output: model revisions, vector set, pairwise results, first divergence evidence, likely follow-up, and limitations. No consensus-based correctness claim.
