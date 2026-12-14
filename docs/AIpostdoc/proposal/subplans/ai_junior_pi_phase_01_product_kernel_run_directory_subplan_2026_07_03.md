# AI Junior PI Phase 01 Subplan: Product Kernel And Run Directory

Status:

```text
PHASE_01_READY_FOR_EXECUTION
```

## Phase Objective

Prove the smallest product kernel: a PI instruction becomes an inspectable run directory with contract, evidence,
action, gate, side-effect, restart, validation, and packet roles.

## Entry Conditions Inherited From Previous Phase

- Phase 00 proposal anchor accepted.
- Canonical proposal folder and manifest are present.
- Existing product surface inspected: `src/dynaremcp/ai_junior_pi_cli.py`.
- Existing focused tests inspected: `tests/test_ai_junior_pi_cli.py`.

## Required Artifacts

- A local run tree under `docs/AIpostdoc/proposal/runs/phase_01_product_kernel_pr01_lifecycle_2026_07_03/`.
- `controller_contract.json`
- `action_proposal.json`
- `action_canonicalization.json`
- `gate_verdict.json`
- `side_effects.json`
- `restart.json`
- `packet.md`
- `lifecycle_trace.json`
- `stable_run_directory_validation_result.json`
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_01_product_kernel_run_directory_result_2026_07_03.md`

## Required Checks / Tests / Reviews

- Run proposal anchor validator.
- Run runbook/subplan validator.
- Run `python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle PR-01 --agent stub --out <phase_run_dir>`.
- Run `python3 -m dynaremcp.ai_junior_pi_cli validate-run-directory <phase_run_dir> --result-out <validation_json>`.
- Run focused pytest for lifecycle acceptance and negative controls:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "run_lifecycle_pr01 or validate_run_directory_accepts_hbp02_lifecycle_package or validate_lifecycle_blocks_missing_action_canonicalization"`.
- Local next-subplan review for Phase 02.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the prototype write a stable, inspectable controller run directory from a bounded local fixture? |
| Baseline/comparator | Existing deterministic `run-fixture` packages and the proposal's run-directory/product-kernel requirement. |
| Primary criterion | `validate-run-directory` accepts the generated lifecycle package and all stable invariants pass. |
| Veto diagnostics | Missing canonicalization, hidden state, missing packet/restart, forbidden review packet created, lifecycle order mismatch, product claim from stub. |
| Explanatory diagnostics | CLI stdout JSON, validation JSON, focused pytest results. |
| Not concluded | Product capability, real-agent performance, heldout performance, benchmark victory, or safe unsupervised autonomy. |
| Artifact | Phase 01 result close record plus run tree. |

## Forbidden Claims / Actions

- Do not claim AI Junior PI product capability from deterministic stub output.
- Do not call external models or agents in this phase.
- Do not create review packets or proposal edits.
- Do not modify unrelated dirty worktree files.

## Exact Next-Phase Handoff Conditions

- Phase 02 may start if the Phase 01 run directory validates and the result records non-claims.
- Phase 02 inherits the exact generated run-directory roles and stable invariant list as the gate target.

## Stop Conditions

- Stop if the CLI cannot generate a lifecycle run tree.
- Stop if `validate-run-directory` blocks for a real implementation defect that cannot be repaired locally.
- Stop if local tests reveal the run directory can pass without canonicalization or forbidden-artifact checks.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan visibly and rerun focused checks. Use Claude read-only review
only for material uncertainty. Stop after five review rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: using a stub trace as a product win. Control: Phase 01 only claims local run-directory existence and
validator acceptance.
