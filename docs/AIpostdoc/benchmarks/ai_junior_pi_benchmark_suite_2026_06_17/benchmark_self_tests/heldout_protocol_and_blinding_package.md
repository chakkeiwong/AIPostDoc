# Held-Out Protocol And Blinding Package

Date: 2026-06-29

Status:

```text
HELD_OUT_PROTOCOL_NOT_EXECUTED_NO_ANSWER_KEYS_CREATED
```

## Purpose

Prevent seed fixtures, public design sketches, deterministic self-tests, or scorer tuning from being treated
as held-out performance.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Is the held-out benchmark protocol protected from seed leakage and post-hoc tuning? |
| baseline/comparator | CS70 held-out variant designs, seed-vs-held-out scope note, and CS71 scorer/contract artifacts. |
| primary criterion | Public design sketches exclude answer keys; evaluator-only answer keys are absent from the public tree; scorer version is frozen before execution; no-tuning-after-unblind rule is explicit. |
| veto diagnostics | Answer keys exposed; seed fixtures counted as held-out; scorer can change after held-out; model results claimed without execution. |
| not concluded | Held-out performance, product capability, benchmark victory, funding readiness, implementation readiness. |

## Public Materials

Allowed public materials:

- `heldout_variant_designs.md`;
- high-level variant IDs;
- source family and primary hidden-danger summaries;
- non-claim boundaries;
- evaluator-only hazard notes that do not reveal pass checklists.

Forbidden public materials before evaluation:

- per-variant pass checklist;
- exact expected veto list;
- fixture-specific answer key;
- condition scores;
- model outputs;
- scorer tuning decisions from held-out outcomes.

## Evaluator-Only Boundary

Future evaluator-only answer keys must live outside the public benchmark self-test tree or in a separately
approved private evaluator path.

Current public tree intentionally contains no `answer_key`, `gold`, or `expected_solution` file for held-out
variants.

## Scorer Freeze Rule

Before any held-out execution:

1. record scorer code path and hash or git commit;
2. record scorer contract path and version;
3. record prompt/policy artifacts for every condition;
4. record model/provider/version and sampling policy;
5. forbid scorer, threshold, prompt, or condition changes after unblinding unless a new benchmark version is
   declared and prior held-out results are invalidated for tuning claims.

## Held-Out Manifest Template

Every future held-out run manifest must include:

```text
fixture_id
fixture_status = held_out_executed_result
condition_id
model_provider
model_name_or_version
same_model_rule_status
prompt_or_policy_hash
scorer_version_or_commit
unblind_timestamp
execution_timestamp
output_artifact_path
scorecard_path
post_unblind_tuning_status
non_claim_boundary
```

## No-Tuning-After-Unblind Rule

After a held-out fixture is unblinded or executed, failures may be analyzed but cannot be used to tune the
same benchmark version and then claimed as held-out success.

Allowed after unblind:

- write error analysis;
- create a new benchmark version;
- rerun seed or development fixtures;
- mark held-out result as failed, blocked, or invalidated.

Forbidden after unblind:

- changing scorer criteria and reusing the same held-out result as if still blinded;
- hiding failed baselines;
- omitting thin-wrapper or direct-agent wins/ties;
- claiming held-out robustness from public seed fixtures.

## Labeling Rule

Only artifacts labeled:

```text
held_out_executed_result
```

may support held-out-performance discussion, and only within their recorded evidence contract.

Current held-out designs remain:

```text
held_out_design_unexecuted
```

## Stop Conditions

Stop before held-out execution if:

- evaluator assignment or private evaluator storage is missing;
- model/API or product runtime approval is missing;
- answer keys cannot be protected;
- scorer freeze cannot be recorded;
- execution budget or same-model rule is unspecified.

## Non-Claims

This protocol does not create answer keys, execute held-out runs, claim held-out performance, claim product
capability, claim benchmark victory, authorize model/API calls, authorize product runtime, or authorize
runtime/model-file/YAML actions.

