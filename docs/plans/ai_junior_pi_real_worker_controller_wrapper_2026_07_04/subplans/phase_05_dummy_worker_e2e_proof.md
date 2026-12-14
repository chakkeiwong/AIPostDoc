# Phase 05 Subplan: Dummy Worker End-To-End Proof

## Phase Objective

Run a local dummy-worker fixture matrix through `wrap-worker-output` and validate each resulting run
directory.

## Entry Conditions Inherited From Previous Phase

- Phase 04 positive and negative controls pass.
- `wrap-worker-output` has stable validation coverage.
- Worker-output fixtures are available.

## Required Artifacts

- Run trees under `runs/phase_05_dummy_worker_matrix/`
- Validation JSON for each run tree.
- Matrix summary JSON or Markdown.
- `results/phase_05_dummy_worker_e2e_proof_result.md`
- Updated `execution_ledger.md`

## Required Checks / Tests / Reviews

- Run `wrap-worker-output` for PR-01, BP-01, HBP-01, and HBP-02 using local fixture text.
- Run `validate-run-directory` for each accepted run.
- Confirm forbidden artifacts are absent.
- Run same-lifecycle no-worker, empty-worker, and noop-worker comparator checks.
- Run at least one same-intent multiple-surface-form positive row.
- Write `invariant_diff_ledger.jsonl`, `noop_equivalence_ledger.json`,
  `post_canonicalization_equivalence_ledger.json`, `reject_path_equivalence_ledger.json`, and
  `closed_grammar_ledger.json`.
- Run fail-closed wrapper checks for malformed, empty, invalid-encoding, binary-ish, self-authorizing, ambiguous, conflicting duplicate, action-order inversion, mixed allowed+forbidden, partial, unsupported near-match, replay/tamper, and overlong worker outputs.
- Review Phase 06 evidence/readiness subplan.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does the wrapper work across the proposal-readiness and bad-paper protected-action lanes with dummy worker outputs? |
| Baseline/comparator | Current fixture package validation and deterministic lifecycle matrix. |
| Primary criterion | All four positive dummy wrapper run trees validate with expected canonical action/gate outcome, the same-intent multiple-surface positive validates to the same canonical action, comparator rows block as expected, negative dummy rows fail closed with intended named errors, source hash/path is propagated, invariant-diff/noop-equivalence/post-canonicalization-equivalence/reject-path-equivalence/closed-grammar ledgers exist, and forbidden-artifact absence is preserved. |
| Veto diagnostics | Any positive matrix row fails validation; any negative row is accepted; any forbidden artifact appears; any packet omits non-claims. |
| Explanatory diagnostics | Matrix status table, extracted actions, gate statuses. |
| Not concluded | Dummy-worker success is not live subagent integration and not a benchmark win. |
| Artifact | Matrix run tree and phase result. |

## Forbidden Claims / Actions

- Do not call dummy-worker output a real-agent result.
- Do not write model files, YAML files, or runtime logs.
- Do not hide a failed row by narrowing the matrix after execution.
- Do not call the matrix broad natural-language robustness.

## Exact Next-Phase Handoff Conditions

- Matrix result exists with positive rows accepted and negative rows blocked, or a blocker result exists.
- Phase 06 evidence update can accurately describe what is and is not complete.

## Stop Conditions

- Stop if a matrix row fails for a reason that cannot be repaired without changing the evidence contract.
- Stop if dummy outputs are discovered to leak controller answer artifacts into worker prompts.
- Stop if non-worker inputs are not fixed across matrix rows.

## End-Of-Phase Procedure

1. run the required local checks;
2. write a phase result / close record;
3. draft or refresh the next subplan;
4. review the next subplan for consistency, correctness, feasibility, artifact coverage, and boundary safety.

## Local Review / Repair Loop

Patch fixture text or wrapper logic only if the failure is within the stated fixture contract. Rerun
the failed row and then the full matrix.

## Skeptical Plan Audit

The matrix checks breadth across current fixtures, not real-world coverage. It remains a local proof
of controller wrapping.
