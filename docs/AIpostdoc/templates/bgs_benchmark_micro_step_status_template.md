# BGS Benchmark Micro-Step Status Template

Benchmark directory:

Current micro-step:

Current artifact:

Current review target:

## Micro-Step Ledger

| step_id | step | artifact path | review target | review status | proceed? |
| --- | --- | --- | --- | --- | --- |
| MS01 | source registry | `bgs_source_registry.md` | `bgs_benchmark_micro_step_review` | | |
| MS02 | code registry/certificate | `bgs_code_registry.md` or `bgs_no_code_no_run_certificate.md` | `bgs_benchmark_micro_step_review` | | |
| MS03 | primary foundation choice | `bgs_primary_foundation_choice.md` | `bgs_benchmark_micro_step_review` | | |
| MS04 | equation inventory | `bgs_source_equation_inventory.md` | `bgs_benchmark_micro_step_review` or `audit_grounding_review` | | |
| MS05 | notation contract | `bgs_notation_contract.md` | `bgs_benchmark_micro_step_review` or `audit_grounding_review` | | |
| MS06 | derivation ledger | `bgs_derivation_ledger.md` | `bgs_benchmark_micro_step_review` or `audit_grounding_review` | | |
| MS06G | foundation substrate block gate | `bgs_foundation_substrate_block_gate.md` | `bgs_benchmark_micro_step_review`, `audit_grounding_review`, and `equation_derivation_unit_anti_padding_review` | | |
| MSX | controller-learning extraction | `bgs_experience_learning_record.md`, `bgs_controller_lesson_translation_gate.md`, `bgs_regression_fixture_delta.md`, and `bgs_learning_verdict.md` | `ai_postdoc_controller_learning_review` | | |
| MS07 | model reconstruction | `bgs_model_reconstruction.md` | `bgs_benchmark_micro_step_review` | | |
| MS08 | human-readable foundation exposition | `bgs_human_readable_foundation_exposition.tex` | `scholarly_exposition_review` and `reader_facing_exposition_gate` | | |
| MS09 | audit grounding | `bgs_audit_grounding_review.md` | `audit_grounding_review` | | |
| MS10 | regression fixture rejection | `bgs_regression_fixture_rejection.md` | `ai_postdoc_regression_fixture_review` | | |
| MS11 | Snapshot 08 authorization | `snapshot08_authorization_gate.md` | `snapshot08_authorization_gate_review` | | |
| MS12 | final benchmark status | `bgs_benchmark_final_status.md` | `bgs_benchmark_micro_step_review` | | |

## Foundation Substrate Block Status

`MS01`, `MS02`, and `MS03` local passes are not progress-bearing. They only open the next substrate
prerequisite. BGS foundation, literature-review, benchmark-completion, Snapshot 08 authorization,
and thesis-progress claims remain blocked until `MS06G` passes.

| substrate status field | value |
| --- | --- |
| Step 0 status | `STEP0_FOUNDATION_PATH_ACCEPTED_NOT_FULL_FOUNDATION_READY` or stronger |
| MS01 source registry local pass | |
| MS02 code registry/certificate local pass | |
| MS03 primary foundation local pass | |
| MS04 equation inventory pass | |
| MS05 notation contract pass | |
| MS06 derivation ledger pass | |
| serious-foundation 100-200 unit target status | |
| anti-padding review status | |
| foundation substrate block verdict | `BLOCKED` or `FULL_FOUNDATION_SUBSTRATE_ACCEPTED` |

## Local Prerequisite Authority Boundary

For `MS01`, `MS02`, and `MS03`, every close record must state:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: BGS literature-review prose, BGS foundation prose, BGS model
reconstruction, Snapshot 08 authorization, benchmark-completion claims, product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

Do not mark any downstream row as proceedable until `MS06G` returns
`FULL_FOUNDATION_SUBSTRATE_ACCEPTED`.

## Controller-Learning Status

Run `MSX` before another local BGS artifact sprint when BGS work reveals a reusable lesson about
planning, prompting, substrate discipline, review order, reader understanding, or fake progress.

| controller-learning field | value |
| --- | --- |
| triggering BGS experience | |
| common-sense or human observation | |
| agent-behavior cause | |
| reusable controller lesson | |
| target controller surface | |
| anti-overfit check | |
| regression fixture delta | |
| learning verdict | `PATCH_PROCESS_CODE`, `VALIDATE_EXISTING_PROCESS_CODE`, `DECLINE_PROCESS_CODE_CHANGE_WITH_EVIDENCE`, or `BLOCKED_PENDING_CONTROLLER_LEARNING_REPAIR` |
| next frontier after learning verdict | |

The BGS lane must not treat a local repair, table expansion, common-sense success, or Claude
acceptance as reusable product capability. If the learning record only summarizes BGS events and
does not name a controller surface, it fails as:

```text
learning_record_ceremonial_summary_only
controller_surface_not_named
```

## Current Review Loop

Command:

```text
claude -p --model claude-opus-4-7 --effort max '<review prompt>'
```

Maximum rounds:

```text
5
```

| round | prompt path | verdict | response path | close path |
| --- | --- | --- | --- | --- |
| | | | | |

## Required Inspected Artifacts

| artifact class | paths/status |
| --- | --- |
| current micro-step contract | |
| current micro-step artifact | |
| prerequisite accepted artifacts | |
| prerequisite review/response/close records | |
| automatic execution state | |
| master program and subplans | |
| AI-PostDoc skill spec | |
| regression fixtures, when required | |
| controller-learning artifacts, when MSX is required | |

## Stop Or Continue

Verdict:

```text
PASS_CONTINUE | VALID_REJECT_PATCH_AND_RERUN | INVALID_RERUN_OR_TIGHTEN | TRUE_BLOCKER_STOP | SNAPSHOT08_AUTHORIZATION_DENIED
```

Next safe frontier:

Stop certificate, if any:

```text
none | claude_hard_veto_after_max_rounds | missing_source_access_precise_blocker | missing_code_access_precise_blocker | build_tooling_blocker_precise | explicit_user_pause | safety_blocker | permission_blocker | forbidden_compute_blocker | snapshot08_authorization_denied | review_unavailable_no_independent_work
```

## Non-Claims

| non-claim | status |
| --- | --- |
| micro-step pass does not certify later micro-steps | |
| MS01 local pass does not certify foundation substrate | |
| Step 0 pass does not certify full foundation readiness | |
| BGS benchmark pass does not certify product capability | |
| Snapshot 08 remains gated until authorization | |
| product capability requires unseen-paper benchmark verdict | |
| controller-learning verdict does not certify BGS correctness or thesis progress | |
