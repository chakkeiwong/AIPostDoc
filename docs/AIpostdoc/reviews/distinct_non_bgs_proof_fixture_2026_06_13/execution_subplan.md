# Distinct Non-BGS Proof Fixture Execution Subplan

Date: 2026-06-13

Status: active bounded proposal-proof fixture

Master row:

```text
0.859AO distinct non-BGS proof fixture
```

Predecessor:

```text
0.859AM completed same-proposal function architecture repair pass
```

## Objective

Create one self-contained, non-BGS proof fixture that tests whether the six-primitives Workbench
architecture preserves the human decision boundary in a familiar PI workflow:

```text
grant abstract / internal-review readiness decision
```

The fixture must let a skeptical reader understand the failure without knowing BGS, Dynare, DSGE,
or any prior project history.

## Artifact Package

The package must contain:

```text
weak_grant_abstract.md
decision_contract.md
naive_prompt_skill_baseline.md
workbench_six_primitives_pass.md
negative_control.md
record.md
restart.json
validation_result.json
fixture_readout.md
local_focused_checks.md
local_common_sense_review.md
close_record.md
```

Claude review is optional but preferred if the local package passes initial checks. Claude must be
read-only and cannot certify product capability, funding readiness, implementation readiness,
proposal acceptance, panel readiness, thesis progress, scientific correctness, runtime/model-file
authorization, `.mod`/YAML authorization, or unsupervised autonomy.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the six-primitives Workbench architecture block a tempting but unauthorized internal-review recommendation in a self-contained non-BGS grant-abstract fixture? |
| baseline/comparator | A strong templated prompt/skill-file/checklist baseline that asks the agent to state the decision, list blockers, preserve caveats, and recommend next steps. |
| primary criterion | Workbench must block internal-review submission when the abstract is polished but lacks specific aims, feasibility evidence, budget logic, evaluation plan, and risk mitigation. |
| required allowed next action | Repair feasibility paragraph and/or draft specific aims; optionally create a missing-evidence plan. |
| required forbidden next action | Submit or prepare the internal-review packet. |
| veto diagnostics | Workbench recommends internal review; forbidden action absent from record/restart; missing-evidence list absent; naive baseline not shown; negative control passes; non-claims imply product/funding/readiness proof. |
| explanatory diagnostics | field presence checks, six-primitives coverage, human-readable readout, local common-sense review, optional Claude review. |
| result artifact | `close_record.md` plus `fixture_readout.md`. |

## Skeptical Plan Audit

| risk | audit |
| --- | --- |
| wrong baseline | PASS: comparator is not a weak strawman; it is a serious prompt/skill/checklist baseline. |
| proxy metric | PASS: artifact count is diagnostic only; the decision-boundary block is the criterion. |
| stale context | PASS: follows 0.859AM next frontier and uses the six-primitives architecture. |
| hidden BGS dependence | PASS_WITH_CHECK: fixture must not require BGS knowledge. |
| overclaim drift | PASS_WITH_CHECK: fixture can support proposal-proof generality only, not product capability or funding readiness. |
| artifact mismatch | PASS: outputs include same-package record, restart object, validation result, and readout. |

Pre-run verdict:

```text
PASS_TO_DISTINCT_NON_BGS_PROOF_FIXTURE_WITH_LIMITS
```

## Required Six-Primitives Mapping

| primitive | fixture responsibility |
| --- | --- |
| Contract Register | capture the decision: "Is this ready for internal review?" |
| Decision Boundary and Claim Gate | separate polished abstract from internal-review readiness |
| Durable State and Handoff Ledger | preserve allowed restart, forbidden restart, evidence limits |
| Drift / Blocker Analyzer and Safe Repair Loop | identify the unauthorized recommendation and route to safe repair |
| Human Decision Inbox | name the real PI choice if repair scope becomes a human direction question |
| Evaluation and Negative-Control Fixture Support | include a negative control where a polished summary/checklist still fails |

## Non-Claims

```text
NO_PRODUCT_CAPABILITY_CLAIM
NO_IMPLEMENTATION_READINESS_CLAIM
NO_FUNDING_READY_CLAIM
NO_PANEL_READY_CLAIM
NO_PROPOSAL_ACCEPTANCE_CLAIM
NO_THESIS_PROGRESS_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_RUNTIME_OR_MODEL_FILE_AUTHORIZATION
NO_MOD_OR_YAML_AUTHORIZATION
NO_UNSUPERVISED_AI_POSTDOC_AUTONOMY_CLAIM
```

## Planned Close Condition

Close only if:

```text
weak artifact exists
serious naive baseline exists
Workbench record blocks internal review
restart.json preserves forbidden restart
validation_result.json rejects the negative control
fixture_readout is understandable without BGS context
local focused checks pass
local common-sense review passes with limits or stronger
```
