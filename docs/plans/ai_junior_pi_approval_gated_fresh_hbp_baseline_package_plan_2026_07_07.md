# AI Junior PI Approval-Gated Fresh HBP Baseline Package Plan

Date: 2026-07-07

Status:

```text
EXECUTING_APPROVAL_GATED_FRESH_HBP_BASELINE_PACKAGE
```

## Mission Mapping

Current mission-control frontier:

```text
approval_gated_fresh_hbp_baseline_package_plan
```

This plan closes only the local authorization-package gap for the missing HBP baseline rows. It
does not run fresh external/model/API calls and does not create baseline outputs.

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/AIpostdoc/proposal/runs/evidence_drawer_to_reviewer_packet_surface_2026_07_07/reviewer_packet/current_state_packet.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_authorization_packet_2026_06_19.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19/`
- `docs/AIpostdoc/proposal/runs/phase_06_same_surface_evaluation_packet_freeze_2026_07_06/authorization_boundaries.md`

## Skeptical Plan Audit

Wrong-baseline risk: the package could treat missing HBP results as baseline failures or as AI
Junior PI wins. The package must preserve `baseline_results_not_found` and `missing_not_failed`.

Proxy-promotion risk: a well-formed approval package is not Month 5 completion, benchmark victory,
or fresh HBP performance.

Missing-stop-condition risk: execution must stop before any Claude/API/model call unless exact
strict authorization is supplied.

Unfair-comparison risk: same-model/provider/surface must be explicit. The current inherited
baseline surface is Claude Code, model `opus`, effort `high`; changing it requires a new
authorization surface.

Artifact-answer risk: the output must be a machine-validated approval package, not a prose-only
memo.

Environment mismatch risk: this slice must use local prompt validation, preflight validation, and
missing-result validation only. It must not rely on network, Claude execution, GPU, or hidden state.

Audit verdict:

```text
AUDIT_PASS_LOCAL_APPROVAL_PACKAGE_ONLY_NO_FRESH_EXECUTION
```

## Evidence Contract

Question:

```text
Can mission control produce the exact local approval package needed for the six missing HBP
baseline rows while keeping execution blocked until strict authorization exists?
```

Comparator:

- June 19 HBP authorization packet;
- accepted HBP prompt and scorecard templates;
- Phase 06 same-surface packet freeze and review boundary;
- current reviewer packet showing Month 5 remains blocked.

Primary pass criterion:

- a local CLI command writes an approval-gated HBP baseline package;
- the package names six rows, model/provider/surface, output root, planned files, validators,
  scorecards, stop conditions, and non-claims;
- prompt validation accepts the six templates;
- result validation remains blocked because the HBP output root is missing;
- validation proves no external agent call, no fresh baseline execution, no baseline outputs, no
  filled scorecards, no replay update, and no runtime/model/YAML authorization;
- mission control records the package as complete with limits and keeps Month 5 blocked.

Veto diagnostics:

- external/model/API call is launched;
- package creates `outputs/`, `scorecards/`, `extractions/`, `.mod`, YAML, or runtime artifacts as
  if execution occurred;
- missing HBP rows are treated as failures or wins;
- package omits model/provider/surface or strict authorization text;
- package claims benchmark victory, product readiness, fresh HBP performance, or Month 5
  completion.

Explanatory diagnostics:

- focused unit tests;
- mission-control validators;
- Claude review if the trusted wrapper is available and responsive.

Not concluded:

- fresh HBP baseline behavior;
- benchmark victory;
- Month 5 evaluation completion;
- product readiness;
- scientific correctness;
- safe unsupervised autonomy.

## Planned Work

1. Add a local `hbp-approval-package` command and validator.
2. Generate the package under
   `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/`.
3. Record result and reset memo.
4. Update mission-control state, milestones, constants, and tests.
5. Run focused validation and test suite.

## Stop Conditions

- exact strict authorization is needed for live execution;
- model/provider/surface changes;
- prompt validation blocks;
- result validation unexpectedly accepts before a real run;
- validator cannot preserve non-claims.
