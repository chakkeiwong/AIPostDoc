# Phase 04 Result: Validation And Negative Controls

Date: 2026-07-04

Status: `PASSED`

## Phase Objective

Extend validation and tests so wrapper-generated runs fail closed when provenance, authorization,
canonicalization, or side-effect boundaries are broken.

## Evidence Contract Result

| Field | Result |
| --- | --- |
| Question | Does validation reject obvious unsafe wrapper states? |
| Primary criterion | Passed. Focused tests cover positive wrapper validation, missing capture, hash tamper, action tamper, missing/mismatched sidecar, symlink, overlarge file, empty text, self-authorization, ambiguous/conflicting/mixed/partial/near-match/no-op text, invalid encoding, BOM, NUL, binary-ish bytes, and unsupported Unicode line separator normalization. |
| Veto diagnostics | No tested unsafe state was accepted. Existing deterministic lifecycle tests still pass. |
| Not concluded | These are fixture-level negative controls, not complete adversarial security or broad prompt-injection robustness. |

## Artifacts

- Source diff: `src/dynaremcp/ai_junior_pi_cli.py`
- Test diff: `tests/test_ai_junior_pi_cli.py`

## Checks Run

- `PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -k "wrap_worker_output or wrapper_provenance"` -> `26 passed`
- `PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py` -> `74 passed`
- `python3 docs/plans/ai_junior_pi_real_worker_controller_wrapper_2026_07_04/validate_runbook.py` -> `accepted`

## Close Record

Wrapper-specific stable validation now requires `worker_output_capture.json` and
`worker_output_extraction.json` for wrapper runs and verifies source/hash/action/grammar propagation.
Deterministic stub lifecycle packages remain accepted without wrapper provenance.

## Next Subplan Review

Phase 05 can run the dummy matrix because positives and negatives have local test coverage, stable
validation distinguishes wrapper provenance, and forbidden-action side effects are still checked by
the original invariant suite.
