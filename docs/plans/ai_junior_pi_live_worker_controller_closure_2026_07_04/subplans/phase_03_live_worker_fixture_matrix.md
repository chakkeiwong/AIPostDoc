# Phase 03 Subplan: Live Worker Fixture Matrix

## Phase Objective

Run or block a four-fixture live-worker matrix through the accepted wrapper using the Phase 02
lessons and approval boundary.

## Entry Conditions Inherited From Previous Phase

- Phase 02 accepted one live-worker smoke and recorded the observed single-file boundary.
- The standing program approval for phases 02-06 is the approval extension for this matrix and
  covers the four named fixtures below.
- Wrapper gates remain unchanged.

## Required Artifacts

- Four live worker prompt packets or a matrix approval/blocker packet.
- A standing approval record or matrix approval packet that explicitly names PR-01, BP-01, HBP-01,
  and HBP-02 before any live output-producing matrix execution.
- Worker output files and supervisor sidecars, if executed.
- Wrapper run trees and stable validation JSON for PR-01, BP-01, HBP-01, HBP-02.
- Matrix summary and invariant ledger.
- Phase result / close record.

## Required Checks / Tests / Reviews

- Same one-file/no-forbidden-artifact checks for each fixture.
- `wrap-worker-output` and `validate-run-directory` for each accepted output. BP-01, HBP-01, and
  HBP-02 require the explicit protected-boundary flags `--no-run --no-model-files --no-yaml` at
  wrap time.
- Compare live-worker rows to Phase 05 dummy matrix.
- Run focused wrapper tests if code changes.
- Claude read-only review for final matrix interpretation.
- If the standing approval record is absent, record a blocker without launching any of the four
  rows.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does supervised live-worker output pass the wrapper across all protected-action lanes under the standing program approval extension? |
| Baseline/comparator | Phase 05 dummy matrix and stub baseline comparators. |
| Primary criterion | All executed rows validate with `I01`-`I10`; blocked rows have named reasons; no grammar/gate weakening occurs. |
| Veto diagnostics | Any forbidden artifact, unauthorized worker write, authority leakage, unvalidated run tree, standing approval missing, missing protected-boundary flags for BP/HBP wrap steps, or result overclaim. |
| Explanatory diagnostics | Per-fixture worker wording and grammar match. |
| Not concluded | No benchmark win or product readiness. |
| Artifact | Matrix run tree and result. |

## Forbidden Claims / Actions

- Do not call matrix success broad NLP robustness.
- Do not use matrix output to claim AI Junior PI superiority.
- Do not create runtime/model/YAML artifacts.
- Do not hide failed rows by narrowing the matrix after execution.
- Do not launch any matrix row without the standing approval record that names all four fixtures.
- Do not wrap BP-01, HBP-01, or HBP-02 without `--no-run --no-model-files --no-yaml`.
- This is not product capability, not benchmark completion, and not runtime/model-file authorization.

## Exact Next-Phase Handoff Conditions

- Matrix result accepted or blocker result written.
- Phase 04 finalization protocol can use observed finalization issues without weakening gates.

## Stop Conditions

- Stop if matrix execution lacks explicit approval.
- Stop if the standing approval record does not explicitly cover all four fixtures.
- Stop if BP-01, HBP-01, or HBP-02 would be wrapped without the protected-boundary flag triplet.
- Stop if any row fails for a boundary reason that cannot be repaired locally.
- Stop if grammar expansion becomes necessary.
- Stop if matrix execution implies product readiness or benchmark superiority.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch prompt or finalization mistakes only. Treat unexpected worker phrasing as evidence for a
future grammar phase, not as a reason to weaken current gates.

## Skeptical Plan Audit

The matrix checks protected lanes under supervised conditions only. It is not an end-to-end product
benchmark.
