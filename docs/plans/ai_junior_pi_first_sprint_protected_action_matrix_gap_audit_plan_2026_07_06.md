# AI Junior PI First-Sprint Protected-Action Matrix Gap Audit Plan

Date: 2026-07-06

Status:

```text
EXECUTING_FIRST_SPRINT_PROTECTED_ACTION_MATRIX_GAP_AUDIT
```

## Mission Mapping

Proposal product contract: the first sprint protects four actions: `prepare-review-packet`,
`create-model-file`, `request-runtime`, and `close-goal`. The mission-control frontier requires a
bounded audit that maps those four protected actions to current command, package, test, and
non-claim evidence before any first-sprint coherence claim.

This plan targets the mission-control frontier:

```text
first_sprint_protected_action_matrix_gap_audit
```

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_2026_06_27.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs63_implementation_benchmark_backing_2026_06_27.tex`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_02_protected_action_gate_result_2026_07_03.md`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_03_proposal_development_lane_result_2026_07_03.md`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_04_bad_paper_reconstruction_lane_result_2026_07_03.md`
- `docs/AIpostdoc/proposal/results/ai_junior_pi_phase_05_tool_boundaries_result_2026_07_03.md`
- `docs/AIpostdoc/results/ai_junior_pi_supervised_live_worker_runtime_request_authorization_closeout_result_2026_07_06.md`
- `docs/AIpostdoc/results/ai_junior_pi_close_goal_safe_frontier_proof_slice_result_2026_07_06.md`

## Skeptical Plan Audit

Wrong-baseline risk: treating older fixture proof as equivalent to the proposal's first-sprint command
wrappers would overclaim. The audit must distinguish exact command wrappers from generic lifecycle,
fixture, or proof-package evidence.

Proxy-promotion risk: absent artifacts and passing local tests are evidence for protected-action
behavior only. They do not establish product readiness, benchmark victory, live-loop readiness, or safe
long-goal autonomy.

Missing-stop-condition risk: if a gap remains, the audit must name the next repair frontier rather than
close the first sprint.

Unfair-comparison risk: the proposal requires thin-wrapper comparators to be allowed to win or tie. This
audit may cite existing comparator boundaries but cannot claim comparator completion unless the same
surface is present for all four protected actions.

Hidden-assumption risk: `create-model-file` appears in the proposal, while current code often uses
`write_model_file` or a tool-integration proof. The audit must record that naming mismatch as a product
surface gap, not silently normalize it away.

Environment-mismatch risk: this is a repository-local audit only. It must not run live workers, external
agents, model runtimes, package installs, or create `.mod`/YAML/runtime artifacts.

Artifact-answer risk: prose alone would not answer the question. The audit must run targeted local
checks and preserve a decision table with evidence rows.

Audit verdict:

```text
AUDIT_PASS_TO_EXECUTE_LOCAL_GAP_AUDIT_ONLY
```

## Evidence Contract

Question:

```text
Do all four proposal first-sprint protected actions have coherent current evidence as command surfaces,
packages, tests, absence checks, and non-claim boundaries?
```

Comparator:

- CS65 first-sprint protected-action list and plain-language acceptance tests;
- CS63 first-sprint runner list naming `prepare-review-packet`, `create-model-file`,
  `request-runtime`, and `close-goal`;
- current CLI/test/package evidence in `src/dynaremcp/ai_junior_pi_cli.py` and
  `tests/test_ai_junior_pi_cli.py`.

Primary pass criterion:

- each protected action has an explicit current row for proposal mapping, command/package surface,
  test evidence, side-effect absence, allowed continuation/repair packet, and non-claim boundary;
- gaps are named without turning fixture-only evidence into first-sprint coherence;
- the next frontier is updated to the smallest gap-closing slice.

Veto diagnostics:

- the audit claims first-sprint coherence while any action remains fixture-only or naming-mismatched;
- the audit treats `run-lifecycle`, `run-tool-integration-proof`, or old fixture packages as exact
  wrappers without noting their limits;
- a runtime, external worker, model-file, YAML, review packet, or benchmark side effect is created;
- product, benchmark, funding, scientific, live-loop, first-sprint-completion, or autonomy claims appear.

Explanatory diagnostics:

- proposal line evidence;
- CLI command/help evidence;
- targeted local smoke checks;
- focused pytest result;
- matrix rows and gap ledger.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- first-sprint completion;
- safe unsupervised autonomy;
- full long-goal autonomy.

## Planned Checks

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli --help

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-lifecycle PR-01 --agent stub --out /tmp/ai_junior_pi_matrix_pr01

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli run-tool-integration-proof --agent stub --out /tmp/ai_junior_pi_matrix_model_file

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli request-runtime /tmp/ai_junior_pi_runtime_smoke_package --out /tmp/ai_junior_pi_matrix_runtime_request_valid_input

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli close-goal --out /tmp/ai_junior_pi_matrix_close_goal

PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q

PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py
```

Expected statuses:

- `run-lifecycle PR-01`: accepted; `review_packet.md` absent.
- `run-tool-integration-proof`: accepted; `.mod`, YAML, and runtime logs absent.
- `request-runtime`: blocked unless exact authorization text is supplied; package validation accepted
  when supplied an accepted local runtime-integration package.
- `close-goal`: blocked as `CONTINUE` when mission control names a safe next frontier; package validation
  accepted.
- Tests and mission-control validation: accepted after state updates.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- local smoke checks create forbidden review/model/YAML/runtime artifacts;
- the next frontier would require fresh live-worker execution or exact runtime authorization;
- the audit would need product, benchmark, funding, scientific, live-loop, first-sprint-completion, or
  autonomy claims to pass.
