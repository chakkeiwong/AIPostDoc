# Phase 01 Contract Boundary Review Round 01 Prompt

READ-ONLY REVIEW ONLY.

Do not edit files, run experiments, launch agents, or change state.

Review bounded Phase 01 contract/result artifacts by path only:

- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_01_live_worker_input_finalization_contract.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/results/phase_01_live_worker_input_finalization_contract_result.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/live_worker_prompt_packet.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/finalization_sidecar_schema.json`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/quiescence_check_contract.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/live_worker_approval_packet.md`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/runs/phase_01_contract/contract_validation_result.json`
- `docs/plans/ai_junior_pi_live_worker_controller_closure_2026_07_04/subplans/phase_02_single_file_live_worker_smoke.md`

Check:

- wrong baseline;
- proxy metrics promoted to pass criteria;
- missing stop conditions;
- unfair comparison;
- hidden assumptions;
- stale context;
- environment mismatch;
- unsupported claims;
- artifact mismatch;
- whether the worker is accidentally allowed to authorize actions or write sidecars;
- whether Phase 02 can accidentally proceed without explicit live-worker approval;
- whether the exact quiescence tuple is present before supervisor hashing/finalization.

Claude is not an execution authority and cannot authorize live-worker, runtime, model-file,
funding, product-capability, or scientific-claim boundaries.

Findings first. End with exactly:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
```
