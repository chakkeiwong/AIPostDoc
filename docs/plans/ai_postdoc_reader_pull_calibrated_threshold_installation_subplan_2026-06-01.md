# AI-PostDoc Reader-Pull Calibrated Threshold Installation Subplan

Date:

```text
2026-06-01
```

Status:

```text
bounded_autonomous_controller_subplan
```

Decision Kernel:

```text
docs/plans/ai_postdoc_reader_pull_calibrated_threshold_installation_decision_plan_2026-06-01.json
```

## Objective

Install the calibrated proposal-pull threshold into the official reader-pull gate templates and
controller surfaces. Future reader-pull reviews must distinguish:

```text
understandable
credible
prototype-worthy
proposal-pull strong
```

Only `proposal-pull strong` can pass proposal-class review.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the official reader-pull gate be repaired so clear/credible/prototype-worthy proposals cannot pass unless they create honest reader pull for action now? |
| baseline/comparator | Prior official gate let three Claude personas pass the May 31 artifact; temporary calibrated prompt blocked it. |
| primary pass/fail criterion | Patched installed gate blocks the May 31 fixture as `clear_or_credible_substituted_for_proposal_pull`, and hostile Claude common-sense guardian accepts the patch. |
| veto diagnostics | Forced-choice action tests missing; `maybe_later` can pass; concept slogan counts as reader pull; external motivation can be supplied by reviewer; common-sense PASS substitutes for reader pull; overclaim. |
| explanatory diagnostics | Decision Kernel validation, template/controller search hits, installed-gate rerun output, guardian review output, whitespace scan. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `docs/AIpostdoc/reviews/reader_pull_calibrated_threshold_installation_2026_06_01/` |

## Skeptical Plan Audit

| risk | verdict | control |
| --- | --- | --- |
| wrong baseline | PASS | Uses prior official-gate false pass and temporary calibrated prompt block. |
| proxy metric promoted | PASS | Guardian acceptance and search hits are validation evidence only; no product/proposal acceptance. |
| missing stop condition | PASS | Stop after patch, fixture rerun, guardian review, validation, and close record. |
| unfair comparison | PASS | Does not rewrite the artifact; tests the official gate against the same fixture. |
| hidden assumption | PASS | Allows the calibrated threshold to block May 31 while preserving anti-hype and backstage exemptions. |
| stale context | PASS | Uses MSGR-R close record from June 1. |
| artifact answerability | PASS | Templates, controller text, fixture rerun, and guardian review can answer the repair question. |

Audit verdict:

```text
PASS_TO_EXECUTION
```

## Patch Targets

```text
docs/AIpostdoc/templates/persuasive_proposal_reader_pull_gate_template.md
docs/AIpostdoc/templates/persuasive_proposal_persona_prompt_template.md
docs/AIpostdoc/templates/proposal_reader_pull_aggregation_template.md
docs/plans/ai_postdoc_master_program_2026-05-25.md
docs/AIpostdoc/skills/ai_postdoc/SKILL.md
docs/AIpostdoc/regression_fixtures/proposal_persuasion_reader_pull_failures_2026-05-31.md
```

## Required Threshold

The installed gate must block if:

```text
forced-choice action is maybe_later or no
reviewer would repeat pitch only with extra context
strongest line is only a concept slogan
proposal explains a sensible tool but does not make cost of inaction felt
reader desire is confidence/curiosity only, with no urgency or action pressure
proposal is merely understandable, credible, or prototype-worthy
```

## Claude Common-Sense Guardian

Run a hostile Claude review after patching and fixture rerun. Claude must try to reject before
accepting and must reject if:

- the May 31 dry-understandable fixture can still pass as proposal-ready;
- forced-choice action tests are missing;
- `maybe_later` can pass;
- a concept slogan can count as reader pull;
- the reviewer may add motivation from outside the artifact;
- backstage support is forced to sell;
- the patch claims product/proposal/readiness/capability acceptance.

Maximum rounds:

```text
2
```

## Stop Condition

Stop after:

1. Decision Kernel validates.
2. Patch targets are updated.
3. May 31 fixture rerun blocks under the installed gate.
4. Hostile Claude guardian accepts or two-round budget records valid unresolved rejection.
5. Local checks pass.
6. Close record names exact next frontier and non-claims.
