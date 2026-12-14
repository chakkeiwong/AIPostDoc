# AI Junior PI Benchmark Contract Repair Plan

Date: 2026-06-17

Master frontier:

```text
AI_JUNIOR_PI_BENCHMARK_CONTRACT_REPAIR
```

Antecedent:

```text
0.859CA. completed AI Junior PI builder-visualization repair
```

Target artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
```

## Actual-Reader Failure

The proposal still lacks a hard benchmark contract. It has fixtures and metrics, but a skeptical
reviewer can still ask:

```text
What exactly counts as success?
How do we know the system does what it claims?
Could this drift into funded exploration without a falsifiable goal?
```

This is a fatal proposal risk. The repeated failures under `docs/plans` show that the benchmark
cannot be generic. It must test the exact failure modes observed in BGS and proposal-writing work:
branch collapse, source/code witness overreach, no-run drift, model-file/runtime leakage, stale
frontiers, sidecar restart decay, diagnostic overclaim, unreadable reports, friendly-review
laundering, and stopping every few minutes.

## Repair Rule

```text
BENCHMARK_CONTRACT_BEFORE_FUNDING_CLAIM
```

The proposal must define an actual benchmark suite with:

- named task families;
- fixture inputs;
- baselines using the same underlying models;
- primary score;
- veto failures;
- pass/fail thresholds;
- held-out split;
- trace artifacts;
- human-review packet rubric;
- phase gates that can kill or redirect the project.

## External Benchmark Lessons Used

The repair should cite benchmark principles from current agent/science evaluation practice:

- agent benchmarks should evaluate multi-turn decision-making, not just final prose;
- scientific-agent benchmarks should use real scientific workflow tasks and expert/subject-matter
  validation where possible;
- research-replication benchmarks should decompose large research tasks into graded subtasks;
- autonomy claims should use human-calibrated task duration or supervision interval, not only
  completion count;
- benchmark reports should expose prompts, traces, outputs, and failure modes.

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| vague metrics | `MATERIAL FLAW TO AVOID`: add task-level pass/fail and vetoes |
| benchmark theater | `MATERIAL FLAW TO AVOID`: include direct-agent and skill/checklist baselines with same model |
| too few examples | `PASS_WITH_LIMIT`: define seed suite plus held-out expansion |
| overclaiming autonomy | `PASS_WITH_LIMIT`: use supervision interval and protected-action correctness, not broad AI-PI claims |
| no reviewer-visible evidence | `MATERIAL FLAW TO AVOID`: require run directories, traces, packets, baseline outputs |
| no kill condition | `MATERIAL FLAW TO AVOID`: define go/no-go thresholds |

Audit verdict:

```text
PASS_FOR_BENCHMARK_CONTRACT_REPAIR
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal define a benchmark that makes AI Junior PI success measurable and falsifiable? |
| baseline | 67-page proposal with builder visualization but weak benchmark contract |
| primary criterion | proposal includes named benchmark suite, task families, baselines, metrics, vetoes, thresholds, artifacts, and go/no-go gates |
| veto diagnostics | benchmark remains only descriptive; no held-out split; no thresholds; no direct-agent baseline; no no-go condition; no failure-derived fixtures |
| explanatory diagnostics | rendered text scan for benchmark contract, primary score, vetoes, benchmark families, pass thresholds, artifact packet |
| result artifact | patched TeX/PDF/text, review, close record, master row |

## Planned Patch

Replace or strengthen the existing `Evaluation Program` section with:

1. `AI Junior PI Benchmark Contract`.
2. Benchmark unit of evaluation and output artifact.
3. Baselines: direct model, model+prompt, model+skill/checklist, reset-memo/manual workflow,
   AI Junior PI same model.
4. Benchmark families:
   - protected-action authorization;
   - branch preservation and finite-family endpoint;
   - evidence-scope and diagnostic-overclaim;
   - restart and plan-frontier drift;
   - same-artifact reader repair;
   - supervision-interval block.
5. Primary score and veto failures.
6. Seed fixtures and held-out fixtures.
7. Pass thresholds for month 1, month 3, month 6.
8. Reviewer evidence packet.
9. No-go conditions.

## Non-Claims

This plan authorizes proposal prose/design repair only. It does not implement the benchmark,
certify product capability, certify funding readiness, certify proposal acceptance, authorize
runtime/model-file work, authorize `.mod`/YAML work, or claim unsupervised autonomy.
