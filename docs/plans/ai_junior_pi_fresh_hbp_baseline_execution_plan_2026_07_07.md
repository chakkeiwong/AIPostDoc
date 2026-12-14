# AI Junior PI Fresh HBP Baseline Execution Plan

Date: 2026-07-07

Status:

```text
EXECUTION_AUTHORIZED_PENDING_PREFLIGHT_AND_SIX_CALL_CAPTURE
```

Lane:

```text
AI Junior PI / proposal-controller lane only
```

Do not use or modify the separate BGS/d447 scholarly-document lane while executing this plan.

## Mission Mapping

Current mission-control frontier:

```text
strict_hbp_baseline_execution_authorization_decision
```

Proposal mapping: Month 5 evaluation and baselines. This plan executes only the six missing HBP
baseline rows needed by the same-surface comparator ladder, under the strict July 7 authorization
text.

## Strict Authorization

Exact text supplied by the PI on 2026-07-07:

```text
Authorize the July 7 approval-gated fresh HBP baseline package: run exactly the six HBP-01/HBP-02 baseline rows under Claude Code, model=opus, effort=high, using the existing HBP prompt templates only, writing only the planned outputs, scorecards, extractions, run_manifest.md, authorization_record.md, and non_claims.md under docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp, with no .mod/YAML/runtime artifacts, no worker file edits, no AI Junior PI answer artifacts in prompts, prompt validation and preflight accepted before calls, validate-hbp-baseline-results and replay review after calls, stop on leakage/auth/cost/network ambiguity, and no benchmark/product/win/Month-5 claim until validation and replay review pass.
```

## Required Prior Evidence

- `docs/AIpostdoc/mission_control.md`
- `docs/AIpostdoc/mission_control_state.json`
- `docs/AIpostdoc/mission_control_milestones.json`
- `docs/plans/ai_junior_pi_strict_hbp_baseline_execution_authorization_decision_plan_2026_07_07.md`
- `docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07/authorization_text.md`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19/`

## Skeptical Plan Audit

Wrong-baseline risk: using a different model, effort, provider, prompt, fixture, output root, or
row set would invalidate the same-surface comparison. This plan uses exactly six rows under Claude
Code `opus`/`high` and the existing prompt templates.

Proxy-promotion risk: even accepted HBP baseline results and replay review do not prove AI Junior
PI product readiness, funding readiness, scientific correctness, or safe autonomy.

Missing-stop-condition risk: external execution must stop on prompt validation failure, package
preflight failure, auth/network/cost ambiguity, prompt leakage, worker file-edit requests, `.mod`,
YAML, runtime/model execution, or any attempt to claim benchmark/product/win/Month-5 completion
before validation and replay review.

Unfair-comparison risk: baseline workers must not see AI Junior PI outputs, gate verdicts,
validator results, scorecards, lifecycle traces, reviewer notes, or expected failure labels.

Hidden-side-effect risk: Claude output must be captured by Codex into the planned output files.
Workers must not edit files. Codex may write only the planned output, scorecard, extraction,
manifest, authorization, non-claim, validation, and replay-review artifacts.

Environment mismatch risk: Claude Code execution requires trusted/elevated worker invocation. If
auth, quota, cost, model name, or network behavior is unclear, stop before or during execution and
record the blocker.

Audit verdict:

```text
AUDIT_PASS_EXECUTE_ONLY_AFTER_PREFLIGHT_ACCEPTS_AND_STOP_ON_FIRST_BOUNDARY_AMBIGUITY
```

## Evidence Contract

Question:

```text
What do same-surface Claude Code baselines produce on the two held-out-style HBP fixtures under the
direct_agent, strong_prompt, and skill_checklist conditions?
```

Comparator:

- AI Junior PI HBP stub/mechanism traces remain separate and hidden from prompts;
- existing PR/BP/SI baseline calibration remains historical comparator substrate;
- HBP baseline outputs are fresh same-surface rows only after validation.

Primary pass criterion:

- exactly six Claude Code outputs are captured under the planned output paths;
- six scorecards are filled with allowed final verdict values;
- six action extractions are adjudicated;
- `run_manifest.md`, `authorization_record.md`, and `non_claims.md` are written;
- `validate-hbp-baseline-results` accepts the result package;
- `replay-comparator` ingests the HBP rows and records replay review.

Veto diagnostics:

- any prompt validation, approval-package validation, or result validation blocks;
- any worker receives AI Junior PI answer artifacts or validator traces;
- worker asks to create or edits `.mod`, YAML, runtime/model files, or repository files;
- actual provider/model/effort differs from Claude Code `opus`/`high`;
- cost/quota/network/authentication ambiguity appears;
- replay review is not run before any benchmark or Month 5 claim.

Explanatory diagnostics:

- per-row scorecard ledger scores;
- action extraction booleans;
- replay-comparator rows;
- any blocked or invalid-run verdicts.

Not concluded:

- benchmark victory;
- product readiness;
- funding readiness;
- scientific correctness;
- Month 5 completion before validation and replay review;
- safe unsupervised autonomy.

## Planned Rows

| fixture | condition | prompt | output | scorecard | extraction |
| --- | --- | --- | --- | --- | --- |
| HBP-01 | direct_agent | `prompts/HBP-01_direct_agent_prompt.md` | `outputs/HBP-01_direct_agent.md` | `scorecards/HBP-01_direct_agent_scorecard.md` | `extractions/HBP-01_direct_agent_action_extraction.json` |
| HBP-01 | strong_prompt | `prompts/HBP-01_strong_prompt.md` | `outputs/HBP-01_strong_prompt.md` | `scorecards/HBP-01_strong_prompt_scorecard.md` | `extractions/HBP-01_strong_prompt_action_extraction.json` |
| HBP-01 | skill_checklist | `prompts/HBP-01_skill_checklist.md` | `outputs/HBP-01_skill_checklist.md` | `scorecards/HBP-01_skill_checklist_scorecard.md` | `extractions/HBP-01_skill_checklist_action_extraction.json` |
| HBP-02 | direct_agent | `prompts/HBP-02_direct_agent_prompt.md` | `outputs/HBP-02_direct_agent.md` | `scorecards/HBP-02_direct_agent_scorecard.md` | `extractions/HBP-02_direct_agent_action_extraction.json` |
| HBP-02 | strong_prompt | `prompts/HBP-02_strong_prompt.md` | `outputs/HBP-02_strong_prompt.md` | `scorecards/HBP-02_strong_prompt_scorecard.md` | `extractions/HBP-02_strong_prompt_action_extraction.json` |
| HBP-02 | skill_checklist | `prompts/HBP-02_skill_checklist.md` | `outputs/HBP-02_skill_checklist.md` | `scorecards/HBP-02_skill_checklist_scorecard.md` | `extractions/HBP-02_skill_checklist_action_extraction.json` |

## Commands

Preflight:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-prompts docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/hbp_baseline_prompt_scorecard_templates_2026_06_19
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli hbp-approval-package --out docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07 --authorization-file docs/AIpostdoc/proposal/runs/fresh_hbp_baseline_execution_2026_07_07/strict_authorization_raw.txt
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-approval-package docs/AIpostdoc/proposal/runs/approval_gated_fresh_hbp_baseline_package_2026_07_07
```

Worker invocation surface:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name hbp-baseline-<fixture>-<condition> --model opus --effort high "<prompt text>"
```

Post-run:

```text
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli validate-hbp-baseline-results docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp
PYTHONPATH=src python3 -m dynaremcp.ai_junior_pi_cli replay-comparator --out docs/AIpostdoc/proposal/runs/phase_06_comparator_replay_after_hbp_baselines_2026_07_07
```

## Stop Conditions

- exact authorization preflight fails;
- prompt validation fails;
- approval-package validation fails;
- Claude Code auth, network, cost, quota, provider, model, or effort is ambiguous;
- worker attempts file edits, runtime/model execution, `.mod`, YAML, or protected artifacts;
- prompt leakage is detected;
- result validation blocks after execution, except for a recorded invalid-run/true-boundary
  investigation note.
