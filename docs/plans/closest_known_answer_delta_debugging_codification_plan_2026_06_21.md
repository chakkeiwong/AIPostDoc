# Closest Known-Answer Delta Debugging Codification Plan

Date: 2026-06-21

## Objective

Codify the debugging move used in the D56G `phi_y` blocker: when a model/debug
problem localizes to a named equation, parameter, optimizer route, prior, or
runtime surface, the agent must first look for the closest known working source
or executable analogue and choose the smallest evidence-preserving delta before
inventing a new branch.

## Evidence Contract

| field | value |
| --- | --- |
| question | Can the BGS/Dynare debugging workflow be amended so future agents automatically perform a closest-known-answer delta inspection before new hypothesis expansion? |
| baseline/comparator | Existing master-program foundation-first and endpoint-backward rules, plus D56G `phi_y`/SW `cry` discovery. |
| primary criterion | A reusable master-program rule and template exist, with explicit trigger, required inspection fields, allowed moves, forbidden moves, and failure labels. |
| veto diagnostics | Rule is too vague to execute; rule permits unsourced branch invention; rule lets analogues override target evidence; rule implies posterior/model correctness; rule adds governance without changing debugging behavior. |
| explanatory diagnostics | Master-program diff, template existence, and local text search for the new rule. |
| artifact preserving result | This plan, updated master program, and `closest_known_answer_delta_debugging_template.md`. |
| not concluded | No BGS model correctness, no posterior validity, no Dynare/pydsge equivalence, no final candidate, no thesis progress. |

## Skeptical Plan Audit

| risk checked | verdict |
| --- | --- |
| wrong baseline | PASS: the baseline is existing controller behavior plus the concrete D56G/SW debugging example, not abstract governance. |
| proxy metrics | PASS: template existence is only a controller installation check; actual future debugging still needs executable evidence. |
| missing stop condition | PASS: if no close analogue exists, the agent must record that and return to source/derivation or a bounded diagnostic, not invent freely. |
| unfair comparison | PASS: analogues nominate deltas; they cannot certify target-model truth. |
| hidden assumptions | PASS: the rule requires analogue role, source, equation/parameter mapping, and mismatch risks. |
| stale context | PASS: codification is dated and tied to live D56G evidence. |
| environment mismatch | PASS: no runtime command is authorized by this plan. |
| artifact mismatch | PASS: artifacts are controller/template changes, not a model result. |

Audit verdict:

```text
PASS_TO_REPAIR
```

## Planned Edits

1. Add a reusable master-program subsection:
   `CLOSEST_KNOWN_ANSWER_DELTA_DEBUGGING_PROTOCOL`.
2. Add the protocol as a required work-order/checkpoint field for supervised
   timed debugging.
3. Add a reusable template agents can fill before expanding a debugging node.

## Non-Claims

This codification does not certify any BGS candidate, posterior, covariance,
MCMC, counterfactual, pydsge/Dynare match, thesis progress, or product capability.
