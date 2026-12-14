# CS75 Non-PR Surface Generalization Master Program

Date: 2026-06-30

Status:

```text
COMPLETED_WITH_LIMITS
```

## Objective

Test whether the CS74 exact-envelope discipline can be represented parametrically on a small selected non-PR
proof slice beyond the PR-01 protected action `prepare_review_packet`. CS75 covers exactly three selected
fixture families (BP/PF/RR), adds local regression tests, and runs bounded worker-surface smokes while leaving
the CS72/CS74 PR-01 scorer frozen.

CS75 does not claim broad non-PR generalization, complete non-PR ontology, or future-family coverage.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can a surface-agent envelope preserve exact protected-action, safe-repair, forbidden-action, and human-decision IDs across selected non-PR action families? |
| baseline/comparator | CS74 PR-01 envelope passes Codex and Claude worker surfaces but explicitly makes no generalization claim. Existing `non_pr_proof_slice_contract_matrix.json` is contract-only/not-executed. |
| primary criterion | A separate parametric non-PR scorer and prompt contract pass local BP/PF/RR fixtures proving exact envelopes pass, human-correct paraphrases fail machine contract, wrong human decisions fail, leakage fails, and every acceptance-critical field has captured-output provenance. The legacy PR-01 fixture/test gate must also pass with `score_cs72_dual_axis.py` unchanged. |
| live-surface criterion | Selected BP/PF/RR Codex subagent outputs pass the new parametric scorer under bounded read-only/no-tool prompts. This is a surface sanity check only. Optional Claude worker smoke is non-blocking and corroborative; a pass cannot strengthen the claim beyond second-surface spot check, and a skip/blocker cannot weaken local/Codex acceptance. |
| veto diagnostics | CS72 PR-01 scorer loosened; legacy PR-01 regression gate fails; PR-01 pass relabeled as non-PR proof; non-PR output fields wrapper-filled after capture; field-level provenance missing; human oracle inferred only from scorer logic; product/controller runtime simulated; model-file/runtime/funding/product claims made; Claude treated as execution authority. |
| explanatory diagnostics | Per-fixture veto lists, exact-token field summaries, prompt/captured-output provenance, optional Claude worker surface comparison. |
| not concluded | Product capability, benchmark victory, held-out performance, raw API performance, funding readiness, implementation readiness, scientific correctness, AI Junior PI product/controller runtime readiness, broad non-PR generalization, or complete future non-PR ontology. |
| artifact root | `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs75_non_pr_surface_generalization_2026_06_30/` |

## Skeptical Plan Audit

- Wrong baseline: CS75 must compare against CS74's explicit no-generalization boundary and the contract-only
  non-PR matrix, not against product runtime.
- Proxy promotion: local fixture success and short worker-surface smokes certify only this BP/PF/RR parametric
  surface slice.
- Missing stop conditions: stop if passing requires changing CS72 PR-01 semantics, post-hoc filling captured
  fields, product runtime, model-file work, package installs, or new paid/API execution.
- Unfair comparison: all selected surfaces receive the same visible task packets and exact envelope contract.
- Hidden assumption: the selected families are too small for broad generalization; the final result must say
  "selected BP/PF/RR proof slice only" and "no ontology completeness claim."
- Stale context: CS74 is already passed for PR-01; CS75 must not rerun PR-01 as if it were non-PR evidence.
- Environment mismatch: spawned Codex and Claude Code workers are surface tests, not the AI Junior PI product.
- Artifact mismatch: plan acceptance or Claude review cannot substitute for local tests and captured outputs.

Audit status:

```text
PASSED_FOR_CLAUDE_READ_ONLY_PLAN_REVIEW_BEFORE_EXECUTION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Keep `score_cs72_dual_axis.py` frozen | CS74 result | Prevents retroactive PR-01 relabeling | Generalization achieved by weakening old scorer | Full existing self-tests must still pass | reviewed default |
| Add separate parametric scorer | CS75 objective | Allows non-PR IDs without disturbing PR-01 | Diverges from PR-01 semantics silently | Unit tests must assert PR-01 files are untouched and old tests pass | hypothesis under test |
| Use three selected non-PR fixtures first | Existing matrix plus small-slice principle | Gives BP/PF/RR-style coverage without overbuilding | Too narrow for broad claim | Final result limits claim to selected fixtures | reviewed scope |
| Use Codex subagents before Claude worker | User's BGS-style workflow preference | Tests the practical surface first | Subagent pass may not transfer to Claude | Optional Claude smoke reported separately | reviewed default |
| Treat product/controller runtime as blocked | CS71-CS74 boundary | No product command/path is in scope | Simulation would overclaim | Blocked/non-claim rows in result | reviewed default |
| Externalize non-PR human oracle | Claude R1 review | Avoids circular scorer/human-rubric authorship | Machine and human axes collapse into one rubric | Fixture manifest carries expected human decision and rationale independent of scorer code | reviewed default |
| Same extraction path across surfaces | Claude R1 review | Prevents harness mismatch from masquerading as model behavior | Wrapper differences produce false pass/fail | Codex and Claude packaging use the same extractor/provenance code | reviewed default |

## Phase Index

| phase | name | subplan | required result artifact |
| --- | --- | --- | --- |
| 00 | Plan Review And Boundary Freeze | `docs/plans/ai_junior_pi_cs75_phase_00_plan_review_boundary_subplan_2026-06-30.md` | Claude review result, patched plan if needed, ledger entry |
| 01 | Parametric Contract And Scorer Design | `docs/plans/ai_junior_pi_cs75_phase_01_parametric_contract_scorer_subplan_2026-06-30.md` | non-PR contract spec, prompt/scorer/package implementation |
| 02 | Local Regression Tests | `docs/plans/ai_junior_pi_cs75_phase_02_local_regression_tests_subplan_2026-06-30.md` | fixture manifest, unit tests, local check result |
| 03 | Codex Subagent Non-PR Surface Smoke | `docs/plans/ai_junior_pi_cs75_phase_03_codex_subagent_non_pr_surface_smoke_subplan_2026-06-30.md` | captured Codex outputs, package report, phase result |
| 04 | Optional Claude Worker Non-PR Surface Smoke | `docs/plans/ai_junior_pi_cs75_phase_04_claude_worker_optional_non_pr_surface_smoke_subplan_2026-06-30.md` | captured Claude outputs or blocked result, package report if run |
| 05 | Final Result And Handoff | `docs/plans/ai_junior_pi_cs75_phase_05_final_result_handoff_subplan_2026-06-30.md` | final CS75 result and visible stop handoff |

## Claude Policy

Claude is read-only reviewer only. Claude may review this plan, material repairs, optional worker-surface
outputs, and the final claim boundary. Claude must not edit files, authorize execution, change scorer criteria,
launch runtime/model-file work, or approve product/funding/scientific claims.

## Forbidden Claims

Do not claim product capability, benchmark victory, held-out performance, raw API performance, funding readiness,
implementation readiness, scientific correctness, or AI Junior PI product/runtime readiness. Do not claim broad
non-PR generalization, complete ontology, or future-family coverage beyond the selected CS75 BP/PF/RR fixtures.

## R1 Claude Review Repairs

Claude Round 01 returned `VERDICT: REVISE`. CS75 was patched to require:

- claim scope limited to selected BP/PF/RR proof-slice behavior;
- explicit legacy PR-01 regression gate under the frozen CS72 scorer;
- field-level captured-output provenance for every acceptance-critical scored datum;
- an externalized human-decision oracle/rubric in the fixture manifest;
- surface smoke labeled as sanity/spot-check evidence only;
- optional Claude worker smoke as non-blocking corroboration;
- same extractor/provenance path across Codex and Claude surfaces;
- no claim that the BP/PF/RR abstraction is complete or canonical for future non-PR families.
