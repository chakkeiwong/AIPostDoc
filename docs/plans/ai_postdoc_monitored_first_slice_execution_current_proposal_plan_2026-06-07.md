# AI-Postdoc Monitored First-Slice Execution Plan For Current Proposal

Date:

```text
2026-06-07
```

Status:

```text
ready_for_decision_kernel_validation_before_execution
```

## Objective

Execute the first bounded machinery test authorized by the current rendered proposal and the
post-logic-bridge first-slice contract:

```text
proposal_front_door_missing_first_proof_fixture_2026_06_07
weak_proposal.md + decision_contract.json
-> BLOCK for missing first proof
-> same-artifact repair
-> PASS_FOR_BOUNDED_PROPOSAL_SLICE only after proof slots are present
-> restart records preserve the correct bounded frontier
```

This is a monitored execution test of the current Workbench slice machinery. It is not an
automatic AI-Postdoc run.

## Authorizing Antecedents

| antecedent | path | required verdict |
| --- | --- | --- |
| current rendered proposal reread | `docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/current_rendered_proposal_reread_after_logic_bridge_2026_06_07/close_record.md` | `PASS_CURRENT_RENDERED_PROPOSAL_REREAD` |
| post-logic-bridge first-slice contract gate | `docs/AIpostdoc/reviews/post_logic_bridge_first_slice_contract_gate_2026_06_07/close_record.md` | `PASS_POST_PROPOSAL_FIRST_SLICE_CONTRACT_GATE` |
| prior bounded first-slice implementation evidence | `docs/AIpostdoc/reviews/bounded_first_slice_execution_2026_06_05/close_record.md` | prior one-fixture local behavior only |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the current local Workbench slice reproduce the proposal's core control behavior on the current named fixture? |
| baseline/comparator | Manual human reread catches the missing first proof and redirects the agent to repair the same proposal artifact. |
| primary criterion | Generated records and tests show weak proposal BLOCK, failed field `first_proof_described_but_not_demonstrated`, same-artifact repair frontier, repaired bounded PASS, and restart restoration to the bounded review frontier. |
| veto diagnostics | stale June 5 fixture used as the only evidence; missing `weak_proposal.md`; missing `decision_contract.json`; missing readable `record.md`; missing restart evidence; PASS without proof slots; repair routes away from the same artifact; product/proposal/capability/readiness claim. |
| explanatory diagnostics | record readability, JSON field clarity, test transcript, common-sense review notes, limitations for later fixtures. |
| not concluded | product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, monograph completion, or broad Workbench build approval. |
| preserved artifact | `docs/AIpostdoc/reviews/monitored_first_slice_execution_current_proposal_2026_06_07/close_record.md` |

## Skeptical Plan Audit

| risk | audit | action |
| --- | --- | --- |
| wrong baseline | The baseline is not broad AI-Postdoc autonomy; it is the manual BLOCK/repair/PASS/resume behavior for one proposal fixture. | PASS if execution stays on one named fixture. |
| proxy metrics | File count, test count, and review count cannot certify product capability. | Treat them as explanatory only. |
| missing stop condition | The run could drift into CLI, router, database, proposal rewriting, implementation spec, or approval scoring. | Stop after plan validation, bounded writer/test, generated records, common-sense review, and close record. |
| unfair comparison | A one-fixture controller cannot be judged as production readiness. | Use only `PASS_MONITORED_FIRST_SLICE_MACHINERY_TEST` or a BLOCK label. |
| hidden assumptions | Prior June 5 behavior may be stale relative to the current proposal contract. | Generate current fixture records using the current 2026-06-07 fixture id and file names. |
| stale context | Current proposal logic bridge and first-slice contract may be ignored. | Cite both antecedents in the generated run records. |
| environment mismatch | External services or Claude review would test the wrong dependency. | Use local Python and pytest only for this monitored run. |
| artifact mismatch | A close record alone would not answer whether the machinery runs. | Records must be generated from the local evaluator output and backed by targeted tests. |

Pre-run verdict:

```text
PASS_TO_MONITORED_ONE_FIXTURE_EXECUTION_AFTER_DECISION_KERNEL_VALIDATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| one current fixture | first-slice contract gate, 2026-06-07 | Matches the authorized frontier and avoids broad autonomy claims. | Overfitting to one fixture. | Close record says one-fixture only and names next bounded frontier. | reviewed default |
| local pure Python writer | existing first-slice module and tests | Produces concrete records without adding product architecture. | Writer could be mistaken for production persistence. | Non-claims and no broad CLI/router/database. | reviewed default |
| generated `record.md` plus JSON restart records | contract expected files | Lets a human inspect behavior and a future agent resume from state. | Records could drift from evaluator output. | Tests assert generated files mirror evaluator values. | reviewed default |
| local common-sense review | user concern about draft/read loops | Catches fake-work drift after the generated artifact exists. | Reviewer may be too friendly. | Review must explicitly ask whether the record is readable, persuasive only for bounded behavior, and overclaim-free. | hypothesis |
| no Claude in this run | cross-agent policy and narrow local question | Avoids turning the first machinery test into a cross-agent dependency test. | May miss a fresh external persona view. | Name Claude as optional later review after local machinery passes. | convenience choice |

## Execution Steps

1. Validate `docs/plans/ai_postdoc_monitored_first_slice_execution_current_proposal_decision_plan_2026-06-07.json`.
2. Create the run directory `docs/AIpostdoc/reviews/monitored_first_slice_execution_current_proposal_2026_06_07/`.
3. Patch the tiny local first-slice module only as needed to emit the current contract files.
4. Generate `weak_proposal.md`, `repaired_proposal.md`, `decision_contract.json`, `fixture_output.json`, `blocked_restart.json`, final `restart.json`, and `record.md` from evaluator output.
5. Run focused pytest coverage for the Workbench slice.
6. Run the adjacent controller subset only if the focused test passes.
7. Perform a local common-sense review of the generated `record.md` and restart records.
8. Write the close record with PASS/BLOCK, test evidence, exact next frontier, and non-claims.

## Stop Condition

Stop after the monitored one-fixture execution package and close record. If the fixture fails, repair
the same bounded code or record artifact. Do not continue into broad automatic runs, implementation
spec scaling, approval probability, product/proposal acceptance, product capability, readiness
claims, thesis progress, BGS correctness, Snapshot authorization, or monograph completion.

## Verdict Labels

Allowed PASS:

```text
PASS_MONITORED_FIRST_SLICE_MACHINERY_TEST
```

Allowed BLOCK examples:

```text
BLOCK_MONITORED_FIRST_SLICE_MACHINERY_TEST
blocked_stale_fixture_reused_without_current_contract
blocked_restart_frontier_missing
blocked_same_artifact_repair_not_enforced
blocked_record_unreadable_or_overclaiming
```

## Next Frontier If PASS

```text
create_decision_kernel_for_one_adjacent_fixture_generalization_contract
```

The next frontier may decide whether to add one adjacent fixture or request a fresh external review.
It may not jump to broad AI-Postdoc autonomy.
