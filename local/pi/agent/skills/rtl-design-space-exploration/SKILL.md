---
name: rtl-design-space-exploration
description: Compare RTL algorithm and architecture options against explicit project constraints before implementation.
---

# RTL Design Space Exploration

Use before architecture is committed, when the user wants alternatives compared. This produces decision support; it does not launch an automatic design pipeline or change production RTL.

1. Establish approved requirements, hard limits, candidate knobs, available technology/tool data, and project assumptions via `rtl-remote`.
2. Separate hard constraints from preferences. Identify which candidate dimensions can be changed (algorithm, parallelism, pipeline depth, memory organization, resource sharing) without violating required behavior.
3. Compare feasible candidates in a table across relevant metrics such as area, throughput, latency, memory bandwidth, power, verification cost, and implementation risk. Use measured data where available; mark estimates and qualitative assessments clearly.
4. Record evidence, calculation method, uncertainty, and missing inputs for every quantitative claim. Do not fabricate PPA, timing, macro latency, or area numbers. If data is insufficient, present qualitative tradeoffs and the measurements needed.
5. Recommend a shortlist and explicit decision questions. Keep the final selection with the user/project owner. Save an ADR or exploration artifact only when requested, in the project’s existing format.

Do not assume a fixed phase pipeline, language, BFM, trial counter, state file, or team runtime. Do not edit RTL or run synthesis/simulation unless explicitly requested and the project flow is documented.
