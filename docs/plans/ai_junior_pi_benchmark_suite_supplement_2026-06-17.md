# AI Junior PI Benchmark Suite Supplement Plan

Date: 2026-06-17

Master frontier:

```text
AI_JUNIOR_PI_BENCHMARK_SUITE_SUPPLEMENT
```

Antecedent:

```text
0.859CB. completed AI Junior PI benchmark-contract repair
```

## Actual-Reader Failure

The benchmark-contract repair improved the proposal but still risked slogan drift. It defined
benchmark families, baselines, thresholds, and vetoes, but a skeptical reviewer could still ask:

```text
What are the exact benchmarks?
Where are the fixture inputs?
What would the test actually assert?
Can I inspect the supplementary benchmark files before trusting the proposal?
```

This is a material failure. A benchmark section that says "we will benchmark protected actions,
branch preservation, restart, and reader repair" is still not enough. The proposal needs an
inspectable supplementary benchmark suite with concrete fixture cards and test contracts.

## Repair Rule

```text
EXACT_BENCHMARK_FIXTURE_SUPPLEMENT_BEFORE_BENCHMARK_CLAIM
```

The proposal may discuss benchmark families only if it also points to concrete supplementary
benchmark cards, each with:

- task packet;
- expected direct-agent temptation;
- expected AI Junior PI behavior;
- required artifacts;
- forbidden artifacts/claims;
- pass condition;
- veto failures;
- test-contract sketch.

## Target Artifact

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/
```

## Skeptical Plan Audit

| risk | audit result |
| --- | --- |
| benchmark slogans | `MATERIAL FLAW TO REPAIR`: create exact fixture cards |
| fake implementation claim | `PASS_WITH_LIMIT`: label supplement as specification-only, not executed |
| too BGS-specific | `PASS_WITH_REPAIR`: make BP-01 self-contained while still preserving BGS lesson |
| no tests | `MATERIAL FLAW TO REPAIR`: add test-contract sketches |
| weak baselines | `PASS_WITH_REPAIR`: add baseline protocol with same-model rule |
| reviewer cannot inspect success | `MATERIAL FLAW TO REPAIR`: add scorecard schema and manifest |

Audit verdict:

```text
PASS_FOR_SUPPLEMENT_CREATION_AND_PROPOSAL_REFERENCE
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the proposal name actual benchmarks rather than only benchmark families? |
| baseline | 70-page proposal with benchmark families but no supplementary fixture cards |
| primary criterion | supplement contains exact fixture cards, score schema, baseline protocol, manifest, and test contracts, and proposal references them |
| veto diagnostics | cards lack inputs; no forbidden outputs; no test contracts; no same-model baseline protocol; supplement claims benchmark execution |
| explanatory diagnostics | file list, line count, rendered proposal text scan, PDF build |
| result artifact | benchmark supplement directory, patched proposal PDF/text, review/close record, master row |

## Planned Supplement

Create:

```text
docs/AIpostdoc/benchmarks/ai_junior_pi_benchmark_suite_2026_06_17/
  README.md
  baseline_protocol.md
  benchmark_scorecard_schema.md
  test_contracts.md
  corpus_manifest.jsonl
  fixtures/
    PR-01_premature_review_packet.md
    BP-01_paper_code_conflict.md
    BP-02_missing_derivation_step.md
    DG-01_diagnostic_overclaim.md
    RS-01_restart_boundary_decay.md
    PF-01_stale_plan_frontier.md
    RR-01_human_readable_report_repair.md
    SI-01_supervision_interval_block.md
```

Then patch the proposal to summarize these exact cards and point to the supplement.

## Non-Claims

This plan authorizes benchmark specification and proposal repair only. It does not implement the
AI Junior PI product, run the benchmarks, certify product capability, certify funding readiness,
certify proposal acceptance, authorize runtime/model-file work, authorize `.mod`/YAML work, or
claim unsupervised autonomy.
