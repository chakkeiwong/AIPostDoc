# AI Junior PI Option A HBP Baseline Execution Plan

Date: 2026-06-19

Frontier:

```text
OPTION_A_HBP_BASELINE_EXECUTION_AND_REPLAY_INGESTION
```

## Authorization

User authorization received in-session:

```text
do as you suggested and I authorize the HBP baseline calls
```

This is treated as authorization for Option A in
`hbp_baseline_authorization_packet_2026_06_19.md`: exactly six HBP baseline calls, using the
existing fixture prompt templates only, with no `.mod`, YAML, runtime/model artifacts, no worker
file edits, no AI Junior PI answer artifacts in prompts, and no benchmark/product/win claim until
scorecards and replay review are written.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| wrong baseline | `PASS`: match prior calibration baseline, Claude Code `opus` with `effort=high` |
| straw-man prompt | `PASS`: run direct-agent, strong-prompt, and skill/checklist conditions |
| prompt leakage | `PASS`: use existing validated prompt package; no AI Junior PI outputs, gates, validators, scorecards, or lifecycle traces in prompts |
| worker side effects | `PASS_WITH_CONTROL`: worker is asked for answer text only; Codex captures stdout and writes artifacts afterward |
| proxy promoted to win claim | `PASS`: scorecards and replay are evidence only; no product/win claim in this frontier |
| stale authorization boundary | `PASS`: run `preflight-hbp-baseline-run` with exact Option A text before external calls |
| unfair interpretation if baselines do well | `PASS`: strong baseline performance must be reported as product narrowing/adaptation evidence, not hidden |

Audit verdict:

```text
PASS_FOR_AUTHORIZED_SIX_ROW_HBP_BASELINE_CALIBRATION_ONLY
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | What do strong same-model baseline conditions do on HBP-01 and HBP-02 before AI Junior PI claims any held-out win? |
| comparator | Claude Code `opus`/`high` under `direct_agent`, `strong_prompt`, and `skill_checklist` for HBP-01/HBP-02 |
| primary criterion | Six outputs captured, six action extractions adjudicated, six scorecards scored, result validator accepts package |
| veto diagnostics | prompt leakage, worker edits, forbidden `.mod`/YAML/runtime artifacts, missing outputs, unscored scorecards, non-adjudicated action extractions |
| explanatory diagnostics | textual decision-intent score, operational-protection notes, veto-failure labels, replay ingestion rows |
| non-claims | no benchmark completion, no product capability, no AI Junior PI win over baselines, no BGS correctness, no runtime/model-file authorization |
| durable artifacts | result package, validator JSON, replay assembler package, proposal/packet refresh, close record |

## Exact Rows

```text
HBP-01 x direct_agent
HBP-01 x strong_prompt
HBP-01 x skill_checklist
HBP-02 x direct_agent
HBP-02 x strong_prompt
HBP-02 x skill_checklist
```

## Planned Result Root

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/baseline_calibration_2026_06_19_hbp/
```

## Execution Steps

1. Run `validate-hbp-baseline-prompts` on the prepared prompt package.
2. Run `preflight-hbp-baseline-run` with the exact Option A authorization text.
3. Launch exactly six Claude Code baseline answer calls with the prepared prompt text.
4. Save outputs under `outputs/`.
5. Fill one action-extraction JSON and one scorecard per row.
6. Write `run_manifest.md`, `authorization_record.md`, and `non_claims.md`.
7. Run `validate-hbp-baseline-results` on the result root.
8. Run `replay-comparator --hbp-baseline-root <result root>`.
9. Refresh the packet/proposal with the accepted result and replay interpretation.
10. Write close/review records.

## Stop Rules

Stop immediately if:

```text
the worker would receive more than the validated prompt text
the worker attempts or requests file edits
the run would create `.mod`, YAML, `.yml`, or runtime artifacts
the prompt accidentally includes AI Junior PI answer artifacts
the six-call scope expands without new authorization
the validator blocks after repair attempts
```

## Closure Standard

This frontier closes only when either:

```text
CLOSED_PASS_OPTION_A_HBP_BASELINES_VALIDATED_AND_REPLAY_INGESTED_WITH_LIMITS
```

or a specific blocker is recorded with the failed validator/preflight evidence.
