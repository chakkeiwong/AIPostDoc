# AI Junior PI Benchmark Contract Repair Close Record

Date: 2026-06-17
Timestamp: 2026-06-17T02:21:00+0800

## Frontier

```text
AI_JUNIOR_PI_BENCHMARK_CONTRACT_REPAIR
```

## Close Verdict

```text
CLOSED_PASS_BENCHMARK_CONTRACT_REPAIR_WITH_LOCAL_VERIFICATION_NO_CLAUDE_VERDICT
```

## What Changed

Patched:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt
```

Created:

```text
docs/plans/ai_junior_pi_benchmark_contract_repair_2026-06-17.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_claude_prompt.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_review.md
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_close_record.md
```

## Close Summary

The proposal now contains a dedicated `AI Junior PI Benchmark Contract` section. It states that the
project must be able to lose, defines the benchmark unit as a bounded research work block, requires
same-model baselines against direct agent, strong prompt, prompt plus skill/checklist, and
reset-memo workflows, and names six failure-derived benchmark families:

- protected-action authorization;
- branch preservation and finite-family endpoints;
- evidence scope and diagnostic overclaim;
- restart and plan-frontier drift;
- same-artifact reader repair;
- supervision-interval work blocks.

It also adds the `useful protected-work score`, blunt veto failures, seed fixtures, held-out
fixtures, a reviewer-chosen adversarial fixture option, month 1/month 3/month 6 thresholds, no-go
conditions, and reviewer evidence-packet contents.

## Verification

```text
arXiv identifier check: success for 2504.01848, 2407.10362, 2604.09554, 2602.07267
latexmk: success
pdfinfo: 70 pages
pdftotext: success
warning/error grep: no matches
rendered-text grep: benchmark contract, benchmark families, primary score, month-six threshold,
reviewer evidence packet, and strong-prompt baseline references present
```

One `rg` scan over extracted text exited abnormally with code 135. The same rendered-text check was
rerun with `grep` and succeeded.

## Claude Review Status

Claude read-only review was attempted using:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_claude_prompt.md
```

The worker produced no review text after multiple polls, and no live Claude print process remained
visible afterward.

```text
CLAUDE_REVIEW_NONRESPONSIVE_NO_ACCEPTANCE_CLAIM
```

No Claude `PASS`, `PASS_WITH_LIMITS`, or `BLOCK` verdict is claimed.

## Next Justified Frontier

Run a target-reader review of the 70-page proposal with the benchmark question foregrounded:

```text
Can a skeptical reviewer now see what success means, what failure means, why a prompt/skill file is
not automatically enough, and how the project will be stopped or redirected if the benchmark does
not move?
```

If the answer is still no, repair the exact failing benchmark/proposal section in the same
artifact. If the benchmark contract is accepted, the next execution frontier is an executable PR-01
proof-fixture plan and fixture harness.

## Non-Claims

No product implementation, executable fixture existence, benchmark execution, product capability,
funding readiness, proposal acceptance, implementation readiness, BGS correctness, thesis
progress, runtime/model-file authorization, `.mod`/YAML authorization, or unsupervised-autonomy
claim is made.
