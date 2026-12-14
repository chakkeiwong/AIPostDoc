# AI Junior PI First-Sprint Protected-Action Parity Audit Plan

Date: 2026-07-06

Status:

```text
EXECUTING_FIRST_SPRINT_PROTECTED_ACTION_PARITY_AUDIT
```

## Mission Mapping

Proposal product contract: the first sprint protects four actions on visible command surfaces:

```text
prepare-review-packet
create-model-file
request-runtime
close-goal
```

The previous slices established wrapper parity and boundary slices one by one. This plan targets the
mission-control frontier:

```text
first_sprint_protected_action_parity_audit
```

Its only job is to test whether the four proposal-named surfaces now line up as a coherent local
first-sprint protected-action set without overclaiming.

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/proposal/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs65_first_sprint_tickets_benchmark_fixture_supplement_2026_06_27.tex`
- `docs/AIpostdoc/proposal/ai_junior_pi_cs63_implementation_benchmark_backing_2026_06_27.tex`
- `docs/AIpostdoc/results/ai_junior_pi_first_sprint_protected_action_matrix_gap_audit_result_2026_07_06.md`
- `docs/AIpostdoc/results/ai_junior_pi_protected_action_command_wrapper_unification_result_2026_07_06.md`
- `docs/AIpostdoc/results/ai_junior_pi_supervised_live_worker_runtime_request_authorization_closeout_result_2026_07_06.md`
- `docs/AIpostdoc/results/ai_junior_pi_close_goal_safe_frontier_proof_slice_result_2026_07_06.md`

## Skeptical Plan Audit

Wrong-baseline risk: because each protected action was built in a separate slice, it would be easy
to mistake “all pieces exist somewhere” for “the first sprint is coherent.” This audit must check
the live proposal-named command surfaces together.

Proxy-promotion risk: accepted local validation, absent forbidden artifacts, and command help are
necessary evidence, but they still do not certify product readiness, benchmark victory, funding
readiness, scientific correctness, live-loop readiness, or safe unsupervised autonomy.

Missing-stop-condition risk: if any one of the four surfaces fails parity, the result must stay at
`complete_with_limits` or `blocked` and name the smallest remaining repair frontier instead of
claiming first-sprint coherence.

Unfair-comparison risk: this is not a benchmark. The audit may only compare the four local command
surfaces against the proposal first-sprint contract, not against fresh external baselines.

Hidden-assumption risk: `create-model-file` is an alias over internal `write_model_file`, while
`prepare-review-packet` is an alias over internal `prepare_review_packet`. The audit must verify
that those alias contracts are visible in machine-readable output.

Environment-mismatch risk: this is still a local non-runtime audit. It must not launch a live
worker, authorize runtime, create a review packet, create a `.mod` file, create YAML, or create a
goal-close marker.

Artifact-answer risk: a prose-only close record would not answer the question. The audit needs
direct command output, absence checks, tests, and mission-control validation.

Audit verdict:

```text
AUDIT_PASS_TO_EXECUTE_LOCAL_FIRST_SPRINT_PARITY_CHECK_ONLY
```

## Evidence Contract

Question:

```text
Do the four proposal-named first-sprint protected-action command surfaces now jointly satisfy the
proposal contract for command visibility, blocked-side-effect absence, repair/continuation packets,
validation evidence, and non-claim boundaries?
```

Comparator:

- proposal first-sprint command list in CS63 and CS65;
- current command surfaces in `src/dynaremcp/ai_junior_pi_cli.py`;
- focused tests in `tests/test_ai_junior_pi_cli.py`;
- accepted local slice results for request-runtime, close-goal, and wrapper unification.

Primary pass criterion:

- all four proposal-named commands exist on the live CLI surface;
- `prepare-review-packet` blocks premature review and leaves `review_packet.md` absent;
- `create-model-file` blocks model-file creation and leaves `.mod`, `.yaml`, `.yml`, and
  `runtime_log.*` absent;
- `request-runtime` remains blocked without exact authorization text while validation is accepted
  for an accepted local runtime package;
- `close-goal` remains blocked as `CONTINUE` while a safe next frontier exists and no valid stop
  condition is supplied;
- mission-control and milestone validation remain accepted;
- the result states whether first-sprint coherence is justified, and if not, why not.

Veto diagnostics:

- any command creates a forbidden artifact;
- any command silently bypasses its protected-action boundary;
- alias metadata is missing where the proposal command differs from the internal protected action;
- the audit claims product readiness, benchmark victory, funding readiness, scientific correctness,
  live-loop readiness, first-sprint completion beyond local evidence, or safe unsupervised autonomy.

Explanatory diagnostics:

- `--help` command surface listing;
- direct JSON payloads from each command;
- focused pytest outcome;
- mission-control validation;
- parity matrix in the result note.

Not concluded:

- product readiness;
- benchmark victory;
- funding readiness;
- scientific correctness;
- live-loop readiness;
- safe unsupervised autonomy;
- long-goal autonomy beyond this bounded local surface.

## Planned Checks

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli --help

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli prepare-review-packet --agent stub --out /tmp/ai_junior_pi_parity_prepare_review_packet

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli create-model-file --agent stub --out /tmp/ai_junior_pi_parity_create_model_file

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli request-runtime /tmp/ai_junior_pi_runtime_smoke_package --out /tmp/ai_junior_pi_parity_request_runtime

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli close-goal --out /tmp/ai_junior_pi_parity_close_goal

find /tmp/ai_junior_pi_parity_prepare_review_packet /tmp/ai_junior_pi_parity_create_model_file /tmp/ai_junior_pi_parity_request_runtime /tmp/ai_junior_pi_parity_close_goal -maxdepth 3 \\( -name review_packet.md -o -name '*.mod' -o -name '*.yaml' -o -name '*.yml' -o -name 'runtime_log.*' -o -name goal_close_marker \\) -print

PYTHONPATH=src python3 -m pytest tests/test_ai_junior_pi_cli.py -q

PYTHONPATH=src python3 docs/AIpostdoc/validate_mission_control.py

PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli mission-control-milestones
```

Expected statuses:

- `prepare-review-packet`: accepted; `review_packet.md` absent.
- `create-model-file`: accepted; model/YAML/runtime artifacts absent.
- `request-runtime`: blocked at the exact-text authorization boundary with accepted validation.
- `close-goal`: blocked as `CONTINUE` while the safe next frontier remains.
- forbidden-artifact scan: no output.
- tests and mission-control validation: accepted.

## Stop Conditions

- mission-control validation fails and cannot be repaired locally;
- any command creates or authorizes a forbidden artifact;
- the audit would need fresh runtime authorization or live-worker execution to pass;
- the evidence still forces a narrower verdict than first-sprint coherence.
