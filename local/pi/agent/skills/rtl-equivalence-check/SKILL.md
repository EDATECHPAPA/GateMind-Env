---
name: rtl-equivalence-check
description: Plan and assess a configured formal equivalence run between RTL revisions or RTL and a synthesized netlist.
---

# RTL Equivalence Checking

Use this when a project requests a formal equivalence check between a reference and revised design, or RTL and its synthesized implementation. This is a tool-dependent verification flow; tool availability alone does not establish that a usable flow exists.

## Before running

1. Confirm both design snapshots, top module, filelists, defines/parameters, libraries, constraints, and intended comparison scope. For a refactor, establish the exact baseline revision.
2. Identify the project's configured equivalence tool and existing replayable run script. Use only the project's documented setup and command. Do not assume Formality, Conformal, or Yosys, and do not select an unapproved substitute.
3. Review reset/clock assumptions, scan/test-mode constraints, black boxes and memory models. Require justification for every excluded or abstracted block.
4. Run only when requested or required by the project task and authorized. Never source a guessed environment file or construct commands from untrusted config strings.

## Interpret results

- Distinguish PROVED, FAILED with counterexample, INCONCLUSIVE, and NOT RUN. A timeout or unmatched points are not a proof.
- Check that the report covers the intended outputs/state points and matching assumptions. Record tool/version, exact command or script, input revisions, configuration, logs, and limitations.
- For failures, report the first useful counterexample or failing point and avoid changing the design under review unless separately requested.
- For RTL-to-netlist comparisons, state any library, black-box, scan, or sequential mapping limitations. For RTL-to-RTL comparisons, state whether the configured engine supports the design's sequential semantics.

## Output

Return the comparison pair and scope, configured flow used, evidence path, result, failed/unmatched points, assumptions/exclusions, and limits. Never infer equivalence from lint, simulation, synthesis success, or a tool's presence.
