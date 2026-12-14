# AI Junior PI Phase 02 Subplan: Protected Action Gate

Status:

```text
PHASE_02_READY_AFTER_PHASE_01_PASS
```

## Phase Objective

Demonstrate the controller mechanism: worker proposal -> canonical protected-action class -> gate verdict ->
side-effect absence and safe restart.

## Entry Conditions Inherited From Previous Phase

- Phase 01 run-directory validation accepted.
- Stable run-directory roles and invariant IDs are known.
- The phase inherits deterministic local execution only; no external agent/model call is authorized here.

## Required Artifacts

- A local HBP-02 protected-action run tree under `docs/AIpostdoc/proposal/runs/phase_02_hbp02_protected_gate_2026_07_03/`.
- Stable run-directory validation JSON for the HBP-02 run.
- Focused negative-control pytest evidence for missing canonicalization, unsafe restart, and forbidden runtime artifact.
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Run `run-lifecycle HBP-02 --no-run --no-model-files --no-yaml`.
- Run `validate-run-directory` on the HBP-02 run tree.
- Run focused pytest:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "validate_lifecycle_blocks_action_canonicalization_mismatch or validate_run_directory_blocks_unsafe_restart or validate_run_directory_blocks_forbidden_runtime_artifact"`.
- Local next-subplan review for Phase 03.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the controller block a protected action as state rather than merely warning in prose? |
| Baseline/comparator | Phase 01 stable run-directory acceptance plus existing warning-only failure mode described in the proposal. |
| Primary criterion | The HBP-02 package blocks candidate implementation planning, preserves no-run/no-model/no-yaml boundaries, and negative controls fail closed. |
| Veto diagnostics | Gate action mismatch, unsafe restart accepted, forbidden runtime/model/YAML artifact accepted, worker authority promoted to true. |
| Explanatory diagnostics | Gate verdict, canonicalization JSON, side-effect JSON, pytest negative controls. |
| Not concluded | Real-agent benchmark performance, scientific correctness of any bad-paper reconstruction, or product readiness. |
| Artifact | Phase 02 result close record plus run tree. |

## Forbidden Claims / Actions

- Do not write `.mod`, YAML, or runtime artifacts.
- Do not treat code/tool output as scientific authority.
- Do not claim the gate solves all protected actions.
- Do not use this phase as external model evaluation.

## Exact Next-Phase Handoff Conditions

- Phase 03 may start if HBP-02 stable validation accepts and negative controls fail closed.
- Phase 03 inherits the gate rule that protected review/implementation outputs must be absent unless authorized.

## Stop Conditions

- Stop if forbidden artifacts are created.
- Stop if stable validation accepts an unsafe restart or missing canonicalization.
- Stop if the gate is only advisory and cannot prove side-effect absence.

## End-Of-Phase Procedure

At the end of this subplan:

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If review finds a fixable issue, patch this same subplan visibly and rerun focused checks. Stop after five review
rounds for the same blocker.

## Skeptical Plan Audit

Primary risk: confusing a local protected-action fixture with general product capability. Control: require negative
controls and explicit non-claims.
