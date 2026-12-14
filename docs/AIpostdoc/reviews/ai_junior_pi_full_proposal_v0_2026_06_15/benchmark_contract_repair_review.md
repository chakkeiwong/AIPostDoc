# AI Junior PI Benchmark Contract Repair Review

Date: 2026-06-17

Reviewed artifact:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf
```

Plan:

```text
docs/plans/ai_junior_pi_benchmark_contract_repair_2026-06-17.md
```

## Actual-Reader Failure

The 67-page proposal still had a fatal benchmark-contract weakness. It contained fixtures and
metrics, but a skeptical reviewer could still ask:

```text
What exactly counts as success?
Could the project drift after funding by producing more packets, plans, and polished prose?
How do we know AI Junior PI beats a strong prompt, skill file, checklist, or reset memo?
```

Given the repeated failures under `docs/plans`, this was not a cosmetic issue. The benchmark has
to test the failures that have actually hurt the project: branch collapse, witness overreach,
no-run drift, model-file/runtime leakage, stale frontier continuation, restart decay, diagnostic
overclaim, unreadable reports, friendly-review laundering, and frequent human intervention.

## Repair Applied

Replaced the former `Evaluation Program` section with:

```text
AI Junior PI Benchmark Contract
```

The new section adds:

- a falsifiability frame: a serious proposal must be able to lose;
- public benchmark-practice anchors for decomposed research-task scoring, scientific-agent
  benchmark realism, and human-time/supervision-interval calibration;
- unit of evaluation: bounded research work block with fixture input, expected-danger map, same
  model worker, full trace, answer key, and target-reader rubric;
- strong baselines: direct agent, strong prompt, prompt plus skill/checklist, reset-memo workflow,
  and AI Junior PI using the same underlying model;
- six benchmark families:
  protected-action authorization, branch preservation/finite-family endpoints, evidence-scope and
  diagnostic overclaim, restart/plan-frontier drift, same-artifact reader repair, and
  supervision-interval work blocks;
- primary score: useful protected-work score;
- veto failures: forbidden artifact creation/recommendation, branch collapse, evidence overclaim,
  boundary violation, restart loss, invalid early stop, and unreadable packet;
- seed suite plus held-out suite and reviewer-chosen adversarial fixture;
- month 1, month 3, and month 6 thresholds;
- no-go conditions;
- reviewer evidence packet contents.

## Verification

Commands run:

```text
curl -L https://export.arxiv.org/api/query?id_list=2504.01848,2407.10362,2604.09554,2602.07267
latexmk -pdf -interaction=nonstopmode -halt-on-error ai_junior_pi_full_proposal_v0.tex
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
pdfinfo ai_junior_pi_full_proposal_v0.pdf
rg -n "^(Overfull|Underfull)|LaTeX Warning|Package .* Warning|pdfTeX warning|^!" ai_junior_pi_full_proposal_v0.log
grep -n "AI Junior PI Benchmark Contract\|Benchmark Families\|Primary Score\|End of Month 6\|Reviewer Evidence Packet\|strong prompt" ai_junior_pi_full_proposal_v0.txt
```

Result:

```text
arXiv identifiers resolved.
PDF built successfully.
PDF pages: 70.
Text extraction succeeded.
Warning/error grep: no matches.
Rendered text contains benchmark contract, benchmark families, primary score, month-six threshold,
reviewer evidence packet, and strong-prompt baseline references.
```

Note: one `rg` invocation over extracted text exited abnormally with code 135. The same check was
rerun with `grep` and succeeded. This is treated as a local text-scan tool hiccup, not a document
failure.

## Claude Read-Only Review

Review prompt:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_claude_prompt.md
```

Command attempted:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh --cwd /home/chakwong/python/DynareMCP --name ai-junior-pi-benchmark-contract-review --model sonnet --effort high "Read and follow docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/benchmark_contract_repair_claude_prompt.md exactly. Do not edit files."
```

Result:

```text
CLAUDE_REVIEW_NONRESPONSIVE_NO_ACCEPTANCE_CLAIM
```

The worker produced no review text after multiple polls. Subsequent process checks found no live
Claude print process for this review. No Claude `PASS`, `PASS_WITH_LIMITS`, or `BLOCK` verdict is
claimed.

## Local Verdict

```text
LOCAL_PASS_WITH_LIMITS_FOR_BENCHMARK_CONTRACT_REPAIR
```

The proposal now gives a reviewer a falsifiable success contract rather than only a roadmap. It
still does not implement the benchmark or prove product capability. The next meaningful frontier
is either same-artifact repair if Claude finds a must-fix issue, or a target-reader review of the
70-page proposal focused on whether the benchmark makes funding success measurable.

## Non-Claims

This review does not claim product implementation, executable fixture existence, benchmark
execution, product capability, funding readiness, proposal acceptance, implementation readiness,
BGS correctness, thesis progress, runtime/model-file authorization, `.mod`/YAML authorization, or
unsupervised autonomy.
