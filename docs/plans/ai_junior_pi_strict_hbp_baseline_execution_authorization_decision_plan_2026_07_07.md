# AI Junior PI Strict HBP Baseline Execution Authorization Decision Plan

Date: 2026-07-07

Status:

```text
BLOCKED_BEFORE_EXTERNAL_EXECUTION_EXACT_STRICT_AUTHORIZATION_NOT_SUPPLIED
```

## Mission Mapping

Current mission-control frontier:

```text
strict_hbp_baseline_execution_authorization_decision
```

Proposal mapping: Month 5 evaluation and baselines. This plan governs the decision boundary before
the six missing HBP baseline rows can be run under Claude Code. It protects the mission from
turning a generic approval phrase into an external/model call with cost, disclosure, and benchmark
claim consequences.

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/plans/ai_junior_pi_approval_gated_fresh_hbp_baseline_package_plan_2026_07_07.md`
- `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/authorization_text.md`
- `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/execution_boundary.md`
- `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/approval_package_state.json`

## Skeptical Plan Audit

Wrong-baseline risk: running only some HBP rows, changing provider/model/effort, or using prompts
that include AI Junior PI answer artifacts would make the comparator unfair. The approved package
requires exactly six rows under Claude Code, `model=opus`, `effort=high`, with the existing HBP
prompt templates only.

Proxy-promotion risk: even a successful six-call run would only create baseline outputs. It would
not by itself establish benchmark victory, product readiness, Month 5 completion, scientific
correctness, or safe autonomy.

Missing-stop-condition risk: the current user phrase was:

```text
I approve execution
```

That phrase does not match the exact strict July 7 authorization text recorded in the approval
package. The plan therefore stops before any external Claude call.

Unfair-comparison risk: executing through a different surface, prompt, model, effort, or output
root would require a new authorization packet.

Artifact-answer risk: successful execution must leave inspectable outputs, scorecards,
extractions, `run_manifest.md`, `authorization_record.md`, `non_claims.md`, result validation, and
replay review. A chat transcript alone cannot certify the run.

Environment mismatch risk: Claude execution has network/auth/cost behavior. If those are unclear,
stop before calling the worker.

Audit verdict:

```text
AUDIT_BLOCK_EXTERNAL_EXECUTION_EXACT_STRICT_AUTHORIZATION_NOT_SUPPLIED
```

## Evidence Contract

Question:

```text
Has the strict July 7 HBP baseline execution boundary received the exact authorization required to
run six Claude Code baseline calls?
```

Comparator:

- the exact strict text in
  `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/authorization_text.md`;
- the approval package state and execution boundary;
- local prompt, package, result, mission-control, and milestone validators.

Primary pass criterion:

- the supplied authorization text is an exact normalized match to the strict July 7 authorization
  string;
- prompt validation and approval-package validation pass before calls;
- a separate execution record names exactly six calls, Claude Code `opus`/`high`, the output root,
  stop conditions, and non-claims.

Veto diagnostics:

- supplied authorization is absent, paraphrased, shortened, or mismatched;
- prompt validation or approval-package validation blocks;
- cost/quota/network/authentication behavior is unclear;
- prompt leakage from AI Junior PI answer artifacts is detected;
- a worker attempts `.mod`, YAML, runtime/model execution, or worker file edits;
- any benchmark/product/win/Month-5 claim appears before result validation and replay review.

Explanatory diagnostics:

- local validation output;
- failed exact-match record;
- future replay-comparator output if strict authorization is supplied and execution succeeds.

Not concluded:

- fresh HBP baseline behavior;
- benchmark victory;
- Month 5 completion;
- product readiness;
- funding readiness;
- scientific correctness;
- safe unsupervised autonomy.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | promotion status |
| --- | --- | --- | --- | --- | --- |
| Six rows: HBP-01/HBP-02 x direct_agent/strong_prompt/skill_checklist | Approval package and June 19 HBP packet | Matches the missing baseline rows in the replay gap | Partial run could bias evidence | Planned rows count must be six | Baseline contract |
| Claude Code `opus`, `effort=high` | July 7 approval package | Same-surface boundary requested by mission control | Different model/surface makes comparison stale | Approval package state and execution boundary | Baseline contract |
| Existing HBP prompt templates only | Accepted prompt package | Prevents answer leakage and prompt drift | New prompts could move the baseline | `validate-hbp-baseline-prompts` | Reviewed local substrate |
| Output root under `baseline_calibration_2026_06_19_hbp` | Approval package | Keeps HBP rows separate from older baseline calibration | Writing elsewhere could evade validators | `validate-hbp-baseline-results` target path | Baseline contract |
| No `.mod`, YAML, runtime/model execution, or worker file edits | Authorization packet and mission-control stop conditions | Protects held-out benchmark scope | Worker could perform protected action while answering | File absence checks and scorecard vetoes | Protected boundary |
| Exact strict text gate | July 7 authorization text | Prevents ambiguous external execution approval | Generic approval could authorize the wrong run | Exact normalized string comparison | Human-decision boundary |

## Execution Plan If Gate Later Passes

Do not run these commands unless the exact strict authorization text is supplied.

1. Validate prompts:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-prompts docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19
```

2. Regenerate the approval package with the exact strict authorization text and validate it:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli hbp-approval-package --out docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07 --authorization-text "<exact strict July 7 text>"
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-approval-package docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07
```

3. Run exactly six Claude Code workers through the approved wrapper, one per prompt, capturing only
the corresponding planned output file under:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp/outputs/
```

4. Fill six scorecards and six action extractions from the captured outputs. Write
`run_manifest.md`, `authorization_record.md`, and `non_claims.md`.

5. Validate results:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-results docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp
```

6. Rebuild replay:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli replay-comparator --out docs/AIpostdoc/proposal/runs/phase_06_comparator_replay_after_hbp_baselines_2026_07_07
```

7. Only after accepted result validation and replay review, update mission-control milestones. Even
then, do not claim product readiness or scientific correctness.

## Current Decision

The current approval phrase is recorded as a real authorization attempt, but it is not the exact
strict text. Therefore:

```text
external_agent_called=false
fresh_baseline_execution=false
baseline_outputs_created=false
hbp_rows=missing_not_failed
```

## Stop Conditions

- exact strict authorization text is not supplied;
- any validator blocks;
- any prompt or worker output shows leakage from AI Junior PI answer artifacts;
- cost/quota/network/authentication behavior is unclear;
- worker asks to write files beyond approved output capture;
- worker asks for `.mod`, YAML, runtime/model execution, or model-file authoring.
