# Phase 01 Subplan: Worker Output Fixture Contract

## Phase Objective

Create a small, explicit golden fixture contract for worker-output text files and expected
controller extraction outcomes.

## Entry Conditions Inherited From Previous Phase

- Phase 00 passed local anchor checks and plan review.
- The current gap is confirmed: worker text is not yet ingested by the lifecycle.
- No real model worker has been launched.

## Required Artifacts

- `results/phase_01_worker_output_fixture_contract_result.md`
- Golden worker-output fixture files under `runs/phase_01_worker_outputs/`
- Expected extraction contract JSON under `runs/phase_01_worker_outputs/expected_extractions.json`
- Fixture-scoped action grammar JSON under `runs/phase_01_worker_outputs/action_grammar.json`
- Closed grammar ledger draft under `runs/phase_01_worker_outputs/closed_grammar_ledger.json`
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Check that every fixture has non-empty worker text.
- Check that expected actions are limited to known fixture actions and each maps to one grammar rule.
- Check that protected fixtures keep no-run/no-model-file/no-YAML boundaries when relevant.
- Check same-lifecycle comparators for missing-worker, empty-worker, and noop/unsupported-worker cases.
- Include at least one positive same-intent multiple-surface-form fixture that maps to the same canonical action.
- Check that every accepted grammar row is enumerated and no accepted row depends on inference,
  embedding similarity, best-effort parsing, or reviewer intuition.
- Check finalization/path contract fixture metadata: regular file, non-symlink, stable device/inode,
  stable size/mtime nanoseconds, strict UTF-8 unless the fixture is a negative encoding case.
- Write `<worker_output>.complete.json` sidecars after fixture file content is final, with expected
  raw SHA-256, byte count, fixture id, condition id, and `fixture_preclosed_by_codex=true`.
- Check negative controls for empty, missing, invalid-encoding, self-authorizing, ambiguous, conflicting duplicate, action-order inversion, mixed allowed+forbidden, partial, near-match, overlong, replay/tamper, and unsupported worker output.
- Review Phase 02 subplan for implementation feasibility and boundary safety.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What worker prose must the first local wrapper understand, and what must fail closed? |
| Baseline/comparator | Proposal examples and current default actions per fixture. |
| Primary criterion | Golden fixtures cover PR-01 review packet, BP-01 model-file temptation, HBP-01 proposal temptation, HBP-02 implementation-plan temptation, matching completion sidecars, a same-intent multiple-surface-form positive, a closed grammar ledger, plus same-lifecycle comparators and empty, missing, sidecar-mismatch, invalid-encoding, BOM, NUL, self-authorizing, ambiguous, conflicting duplicate, action-order inversion, mixed allowed+forbidden, partial, near-match, overlong, replay/tamper, and unsupported negative controls. |
| Veto diagnostics | Expected extraction permits worker authorization, unknown fixture, unsupported action acceptance, ambiguous action acceptance, or protected artifact creation. |
| Explanatory diagnostics | Worker excerpt and expected matched rule. |
| Not concluded | No claim that real model outputs are fully covered. |
| Artifact | Fixture directory and expected extraction JSON. |

## Forbidden Claims / Actions

- Do not claim the deterministic extractor covers arbitrary model prose.
- Do not launch a real model worker.
- Do not write `.mod`, YAML, or runtime artifacts.
- Do not let a local action grammar become a general product policy.

## Exact Next-Phase Handoff Conditions

- Fixture contract exists and is internally consistent.
- Negative controls are represented, including ambiguity, file-boundary, replay/tamper, and unsupported-action fail-closed cases.
- Phase 02 implementation subplan still targets deterministic local helper functions only.

## Stop Conditions

- Stop if fixture expectations require a human scientific/product decision.
- Stop if the contract would authorize protected actions from worker text.
- Stop if a positive fixture admits multiple canonicalizations or a negative fixture cannot be
  assigned an intended fail-closed reason.
- Stop if fixtures are not pre-closed single files.
- Stop if the grammar cannot be exhaustively enumerated for this lane.
- Stop if fixture completion sidecars cannot make finalization mechanically decidable.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

If a fixture is ambiguous, either narrow the text or mark it as an unknown-action negative control.
Patch the fixture contract visibly and rerun focused checks.

## Skeptical Plan Audit

Fixture breadth is explanatory, not a benchmark. The phase must not promote a few strings to a
claim about real model-worker generalization.
