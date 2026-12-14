# Proposal Reader-Pull Gate Audit

Date:

```text
2026-06-06
```

Trigger:

```text
The full proposal passed common-sense review, but the artifact is proposal-class. A proposal must
also be tested for persuasion: whether fresh readers would advance the next slice now.
```

Antecedent common-sense gate:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/final_common_sense_aggregation.md
PASS_FULL_PROPOSAL_COMMON_SENSE_REPAIR
```

Rendered proposal:

```text
docs/AIpostdoc/reviews/full_reader_facing_proposal_round_2026_06_06/rendered_artifact/ai_postdoc_workbench_full_proposal.pdf
```

## Skeptical Audit

| risk | audit question | result |
| --- | --- | --- |
| wrong baseline | Is the baseline the repaired full proposal, not the earlier slice or common-sense reviews? | PASS |
| proxy metrics | Could understandable, responsible, bounded prose be mistaken for proposal pull? | PASS: reader-pull threshold requires action now and repeatable pitch. |
| missing stop condition | Could this become another governance loop? | PASS: three persona reviews, one aggregation, then same-artifact persuasion repair if blocked. |
| unfair comparison | Could reviewers demand a built product from a proposal-class artifact? | PASS: prompt states proposal proof standard and forbids over-demanding live implementation evidence. |
| hidden assumptions | Is "persuasive" being judged by friendly preference? | PASS: calibrated forced choices and scoring threshold are required. |
| stale context | Does this answer the user's concern that it is a proposal? | PASS: the target is explicitly `persuasive_proposal_reader_pull_review`. |
| artifact mismatch | Would another common-sense pass answer persuasion? | PASS: no; this review tests desire, urgency, repeatability, and action. |

Verdict:

```text
PASS_TO_PERSUASIVE_PROPOSAL_READER_PULL_REVIEW
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the repaired full proposal create enough honest reader pull for skeptical personas to advance the one-week Workbench slice now? |
| artifact class | product_proposal |
| acceptable proof standard | proposal proof: concrete worked fixture, first-build contract, or proof exhibit showing expected inputs/outputs. |
| primary pass/fail criterion | All personas meet the calibrated threshold: all eight scores >= 1, at least five scores = 2, forced-choice action = `yes_now`, repeat-to-colleague = `yes`. |
| veto diagnostics | maybe_later/no action, only-with-extra-context repeat, desire missing/curiosity-only, strongest line is only a concept slogan, cost of inaction not felt, compliance theater dominates, hype beyond evidence, first proof disconnected from desire. |
| explanatory diagnostics | Thin evidence, exact wording that creates pull, paragraphs that feel like compliance theater, whether the first build/test is sufficiently concrete. |
| non-conclusions | No product acceptance, proposal acceptance, product capability, implementation readiness, production readiness, thesis progress, BGS correctness, Snapshot authorization, or monograph completion. |
| preserved artifact | `reader_pull_reviews/reader_pull_aggregation.md` |
