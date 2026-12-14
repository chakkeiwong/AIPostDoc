# Phase 04 Subplan: Validation And Negative Controls

## Phase Objective

Extend stable validation and tests so wrapper-generated runs fail closed when provenance,
authorization, canonicalization, or side-effect boundaries are broken.

## Entry Conditions Inherited From Previous Phase

- Phase 03 CLI can generate at least one validated wrapper run.
- Worker-output capture artifact exists in wrapper runs.
- Existing deterministic lifecycle still validates.

## Required Artifacts

- Validator/test diff in `src/dynaremcp/ai_junior_pi_cli.py` and `tests/test_ai_junior_pi_cli.py`
- Negative-control test cases for missing capture, tampered hash, missing hash propagation, missing/mismatched completion sidecar, symlink path, unstable inode/size/mtime metadata, downstream re-read, worker self-authorization, empty output, invalid encoding, BOM, embedded/trailing NUL, unsupported normalization, binary-ish output, ambiguous output, conflicting duplicate actions, action-order inversion, mixed allowed+forbidden actions, partial action output, unsupported near-match output, overlong output, replay/tamper after canonicalization, and forbidden artifacts.
- `results/phase_04_validation_negative_controls_result.md`
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Run focused pytest for wrapper positive and negative controls.
- Run existing lifecycle validation tests to ensure deterministic packages still pass.
- Run plan validator.
- Review Phase 05 subplan for fixture-matrix sufficiency.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does validation reject the obvious unsafe wrapper states? |
| Baseline/comparator | Existing `validate-run-directory` stable invariants. |
| Primary criterion | Focused tests pass and each negative control fails with a named error code. |
| Veto diagnostics | Missing/tampered capture accepted, source hash dropped downstream, missing/mismatched completion sidecar accepted, symlink or unstable file accepted, downstream re-read accepted, self-authorization accepted, empty/ambiguous/conflicting/unsupported/near-match/partial/duplicate/mixed-action/BOM/NUL/unsupported-normalization output accepted, overlong output accepted without blocking or explicit truncation/provenance, replay/tamper accepted, or forbidden artifact accepted. |
| Explanatory diagnostics | Error-code table and invariant results. |
| Not concluded | Negative controls are not complete adversarial robustness. |
| Artifact | Test output and phase result. |

## Forbidden Claims / Actions

- Do not claim adversarial security or prompt-injection robustness.
- Do not weaken existing deterministic lifecycle checks to make wrapper runs pass.
- Do not ignore failing negative controls.
- Do not replace fail-closed ambiguity with best-effort parsing.

## Exact Next-Phase Handoff Conditions

- Wrapper positive tests pass.
- Negative controls fail closed.
- Phase 05 dummy fixture matrix can run using the accepted command and validator.

## Stop Conditions

- Stop if negative controls require changing pass/fail criteria after seeing results.
- Stop if deterministic lifecycle regressions cannot be repaired locally.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

For each failing negative-control expectation, patch either the validator or the test if the test
was wrong. Rerun the narrow failing test before the full focused group.

## Skeptical Plan Audit

Validation acceptance is an engineering correctness signal for this wrapper surface only. It cannot
be used to claim product readiness.
