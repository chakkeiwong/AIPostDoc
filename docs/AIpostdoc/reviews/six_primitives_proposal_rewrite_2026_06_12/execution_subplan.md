# Six-Primitives Proposal Architecture Repair Subplan

Date: 2026-06-12

Status: active bounded proposal rewrite subplan

Master row:

```text
0.859AM same-proposal function architecture repair pass
```

Predecessor gate:

```text
0.859AJ completed product function set red/blue design gate
```

## Objective

Rewrite the product-function section of the AI-PostDoc proposal around the validated six core
Workbench primitives:

```text
Contract Register
Decision Boundary and Claim Gate
Durable State and Handoff Ledger
Drift / Blocker Analyzer and Safe Repair Loop
Human Decision Inbox
Evaluation and Negative-Control Fixture Support
```

The rewrite must preserve the per-primitive nontriviality defense against:

```text
Claude + templated prompt + skill file + checklist/audit instruction
```

It must not show the old eight-function brainstorm list in the reader-facing proposal. The old list
is design-history evidence preserved in plan/review artifacts, not proposal body material.

## Live Artifact To Repair

Input artifact:

```text
docs/AIpostdoc/reviews/layer_1_2_product_substance_proposal_2026_06_12/rendered_artifact/ai_postdoc_workbench_layer_1_2_product_substance_proposal.tex
```

Output artifact:

```text
docs/AIpostdoc/reviews/six_primitives_proposal_rewrite_2026_06_12/rendered_artifact/ai_postdoc_workbench_six_primitives_proposal.tex
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal present the mature six-primitives architecture persuasively without exposing brainstorm history or losing nontriviality defenses? |
| baseline/comparator | Current 13-page proposal explains eight functions, but red/blue design gate found overlap and required repair. |
| primary criterion | A skeptical senior reader can understand the six primitives, why each is nontrivial, and why these six form a justified design hypothesis. |
| required design defense | Include a section explaining why these six: six recurring failure surfaces, independent design convergence, external source-pattern convergence, red/blue repair. |
| veto diagnostics | old eight listed as proposal architecture; per-function nontriviality defenses removed; red/blue evidence hidden entirely; prose becomes governance; claims imply product capability or implementation readiness. |
| explanatory diagnostics | rendered text checks, function-name checks, forbidden old-list checks, non-claim scan, local common-sense review. |
| artifact preserving result | revised TeX/PDF/text, focused checks, local review, close record. |

## Skeptical Plan Audit

| risk | verdict |
| --- | --- |
| wrong baseline | PASS: baseline is current eight-function proposal after red/blue gate, not a blank page. |
| proxy metrics | PASS: page count is diagnostic only; architecture clarity and nontriviality defense matter. |
| stale context | PASS: consumes 0.859AJ and retroactive master rule. |
| artifact mismatch | PASS: this is a same-proposal repair, not sidecar-only design repair. |
| overclaim drift | PASS: no product/funding/implementation/readiness/scientific/runtime claims are authorized. |
| reader burden | PASS_WITH_RISK: design history must be compressed into one mature design-defense section. |

Pre-run verdict:

```text
PASS_TO_SIX_PRIMITIVES_PROPOSAL_REWRITE_WITH_LIMITS
```

## Required Checks

Rendered text must include:

```text
Contract Register
Decision Boundary and Claim Gate
Durable State and Handoff Ledger
Drift / Blocker Analyzer and Safe Repair Loop
Human Decision Inbox
Evaluation and Negative-Control Fixture Support
Why These Six
templated prompt
skill file
grant abstract
specific aims
forbidden next action
```

Rendered proposal body must not present the old eight-function list as architecture.

## Non-Claims

```text
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_PRODUCTION_READINESS_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_MOD_OR_YAML_AUTHORIZATION
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```

