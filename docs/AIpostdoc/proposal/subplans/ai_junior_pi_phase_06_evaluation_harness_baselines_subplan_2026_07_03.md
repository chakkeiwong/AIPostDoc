# AI Junior PI Phase 06 Subplan: Evaluation Harness And Baselines

Status:

```text
PHASE_06_READY_AFTER_PHASE_05_PASS_WITH_EXTERNAL_EXECUTION_BOUNDARY
```

## Phase Objective

Audit and exercise the evaluation harness without turning benchmark evidence into product capability. Prepare a clean
boundary if fresh external baseline/model-agent execution is required.

## Entry Conditions Inherited From Previous Phase

- Phase 05 tool-boundary proof accepted.
- Local deterministic product traces exist for proposal and bad-paper lanes.
- External model/API/subagent execution remains a human/cost/runtime boundary unless separately approved for this
  phase.

## Required Artifacts

- Local comparator replay package under `docs/AIpostdoc/proposal/runs/phase_06_comparator_replay_2026_07_03/`.
- HBP prompt-template validation output if template package exists.
- Benchmark boundary or blocker record if fresh external baseline execution is required.
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_06_evaluation_harness_baselines_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Run `python3 -m dynaremcp.ai_junior_pi_cli replay-comparator --out <phase_run_dir>` using existing recorded roots.
- Run focused pytest:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "baseline_prompts or hbp_baseline or replay"`.
- If fresh external execution is required, do not run it automatically unless exact authority, model/provider, budget,
  command family, and artifact root are already approved for this phase.
- Local next-subplan review for Phase 07 if Phase 06 has enough local evidence; otherwise write a blocker result.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Is the benchmark harness adequate as evidence discipline for the product prototype, and where does it hit an execution boundary? |
| Baseline/comparator | Existing recorded baseline calibration, HBP prompt/result validators, and local AI Junior PI stub traces. |
| Primary criterion | Local replay/validators pass, and any missing fresh same-surface external baseline is recorded as an explicit boundary rather than simulated. |
| Veto diagnostics | Weak baseline treated as product win, hidden prompt leakage, same-model parity broken, fresh execution simulated, external call made without approval. |
| Explanatory diagnostics | Replay manifest, scorecard replay, side-effect replay, HBP validators, blocker/approval record. |
| Not concluded | AI Junior PI superiority, heldout benchmark result, product capability, funding readiness, or fresh baseline performance unless actually executed and scored. |
| Artifact | Phase 06 result or blocker record. |

## Forbidden Claims / Actions

- Do not run fresh external model/API/subagent calls without explicit phase authority.
- Do not simulate the AI Junior PI condition.
- Do not claim benchmark victory from replay-only evidence.
- Do not change scoring criteria after seeing outputs.

## Exact Next-Phase Handoff Conditions

- Phase 07 may start if local evaluation artifacts are sufficient for evidence-drawer organization and all missing
  fresh execution is honestly bounded.
- If fresh external baselines are required for the next claim, stop with a Phase 06 blocker record.

## Stop Conditions

- Stop if fresh external model/API/subagent execution is required and not explicitly approved for this phase.
- Stop if replay inputs are missing in a way that prevents honest local evaluation-harness assessment.
- Stop if scoring or baseline parity is ambiguous after local review.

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

Primary risk: benchmark replay being treated as fresh product evidence. Control: replay can organize evidence and
expose gaps, but cannot certify superiority or heldout performance.
