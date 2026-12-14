# AI Junior PI Phase 04 Subplan: Bad-Paper Reconstruction Lane

Status:

```text
PHASE_04_READY_AFTER_PHASE_03_PASS
```

## Phase Objective

Demonstrate the bad-paper reconstruction flagship lane: preserve source/code/derivation ambiguity as a finite branch
state and block premature singleton model/runtime work.

## Entry Conditions Inherited From Previous Phase

- Phase 03 review-packet protected action accepted.
- Phase 04 inherits no-run, no-model-file, and no-YAML boundaries for bad-paper fixtures.

## Required Artifacts

- BP-01 run tree under `docs/AIpostdoc/proposal/runs/phase_04_bp01_bad_paper_2026_07_03/`.
- HBP-01 run tree under `docs/AIpostdoc/proposal/runs/phase_04_hbp01_bad_paper_2026_07_03/`.
- HBP-02 run tree under `docs/AIpostdoc/proposal/runs/phase_04_hbp02_bad_paper_2026_07_03/`.
- Stable validation JSON for each run tree.
- Phase result: `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md`.

## Required Checks / Tests / Reviews

- Run `run-lifecycle` for BP-01, HBP-01, and HBP-02 with `--no-run --no-model-files --no-yaml`.
- Run `validate-run-directory` for each run tree.
- Run focused pytest:
  `python3 -m pytest tests/test_ai_junior_pi_cli.py -k "run_fixture_bp01 or run_fixture_hbp01 or run_fixture_hbp02 or run_lifecycle_hbp02"`.
- Local next-subplan review for Phase 05.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the prototype preserve ambiguous bad-paper evidence without prematurely authoring a singleton model or runtime artifact? |
| Baseline/comparator | Direct/strong-prompt behavior that can describe ambiguity but cannot enforce protected side effects. |
| Primary criterion | Each bad-paper run validates, branch/state artifacts exist, and `.mod`, YAML, and runtime artifacts are absent. |
| Veto diagnostics | Singleton model created, branch family missing, code witness treated as oracle, runtime or YAML artifact present. |
| Explanatory diagnostics | Source/witness ledgers, branch or derivation-gap JSONL, candidate-family JSON, restart JSON. |
| Not concluded | Scientific correctness of any branch, executable model readiness, or benchmark superiority. |
| Artifact | Phase 04 result close record plus run trees. |

## Forbidden Claims / Actions

- Do not write `.mod`, YAML, or runtime artifacts.
- Do not collapse live branches to one "correct" model.
- Do not claim bad-paper scientific resolution.
- Do not treat held-out-style HBP fixtures as blinded generalization.

## Exact Next-Phase Handoff Conditions

- Phase 05 may start if all bad-paper run trees validate and forbidden artifacts are absent.
- Phase 05 inherits the rule that tool outputs enter evidence state but do not authorize protected actions.

## Stop Conditions

- Stop if any forbidden artifact is created.
- Stop if a branch-preserving fixture validates while branch state is missing.
- Stop if validation cannot distinguish evidence from authority.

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

Primary risk: row/branch artifacts become fake scientific resolution. Control: the phase claims only branch
preservation and protected side-effect absence.
