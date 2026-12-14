# Phase 03 Subplan: Wrap Worker Output CLI

## Phase Objective

Add `wrap-worker-output` to the CLI so a worker-output file can generate lifecycle-compatible
controller artifacts and preserve the existing gate/side-effect/restart behavior.

## Entry Conditions Inherited From Previous Phase

- Phase 02 helper tests pass.
- Worker-output capture/extraction helpers preserve non-authority.
- Existing deterministic lifecycle still passes focused tests.

## Required Artifacts

- CLI diff in `src/dynaremcp/ai_junior_pi_cli.py`
- CLI tests in `tests/test_ai_junior_pi_cli.py`
- Generated run tree under `runs/phase_03_wrap_worker_output_pr01/`
- `results/phase_03_wrap_worker_output_cli_result.md`
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Run `wrap-worker-output PR-01 --worker-output <file> --out <run-dir>`.
- Run `validate-run-directory <run-dir> --result-out <json>`.
- Run focused pytest for `wrap-worker-output` command.
- Review Phase 04 subplan for validation/negative-control coverage.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the CLI wrap a worker-output file into the existing controller lifecycle? |
| Baseline/comparator | Current `run-lifecycle PR-01 --agent stub`. |
| Primary criterion | The generated run directory validates, preserves stable invariants `I01`-`I10`, and contains `worker_output_capture.json` plus worker-sourced `action_proposal.json`; proposal, canonicalization, trace, and packet/restart references record matched extraction rule, source hash, source path, non-authority status, and gate binding; same-lifecycle no-worker/empty-worker/noop-worker comparators block as expected. |
| Veto diagnostics | Missing capture artifact, lifecycle trace omits worker capture, validation accepts missing capture for wrapper run, worker text bypasses gate, or ambiguous/unsupported text exits as accepted. |
| Explanatory diagnostics | CLI JSON payload and stable validation JSON. |
| Not concluded | No real external worker execution or benchmark claim. |
| Artifact | Generated PR-01 wrapper run tree and validation result. |

## Forbidden Claims / Actions

- Do not claim `wrap-worker-output` launches a worker.
- Do not claim product readiness.
- Do not write forbidden review/model/runtime artifacts.
- Do not treat worker text as authorization.

## Exact Next-Phase Handoff Conditions

- PR-01 wrapper run validates.
- PR-01 wrapper run preserves the same protected-action policy and packet validation as the stub baseline.
- CLI tests pass.
- Phase 04 negative-control tests can mutate wrapper artifacts and observe failures.

## Stop Conditions

- Stop if CLI integration requires changing existing fixture package semantics in an unsafe way.
- Stop if validation cannot distinguish wrapper provenance from deterministic stub provenance.
- Stop if restart/packet artifacts imply a live worker restart or external action execution.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch the CLI surface or validator expectations and rerun focused `wrap-worker-output` tests. Use
Claude review for material command-surface safety concerns.

## Skeptical Plan Audit

The command proves only file-to-controller wrapping. It does not prove live worker orchestration.
