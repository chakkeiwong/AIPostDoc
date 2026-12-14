# CS59 Case-Study Rewrite Review

Date: 2026-06-27

## Verdict

```text
CS59_CASE_STUDY_REWRITE_ACCEPTED_WITH_LIMITS
FINAL_PROPOSAL_READINESS_NOT_CLAIMED
PRODUCT_CAPABILITY_NOT_CLAIMED
BENCHMARK_WIN_NOT_CLAIMED
```

## Scope

This review covers only the two public case-study chapters in the canonical v0 proposal:

- `Case Study Chapter 1: A Technical Paper That Would Not Become One Clean Model`
- `Case Study Chapter 2: A Proposal That Became More Careful But Less Convincing`

It does not certify the whole proposal, a final submission dossier, product readiness, benchmark
performance, BGS correctness, implementation readiness, or unsupervised autonomy.

## Rendered Evidence

- TeX source:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- Rebuilt PDF:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`
- Extracted text:
  `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`

Build check:

```text
latexmk -pdf -interaction=nonstopmode ai_junior_pi_full_proposal_v0.tex
```

Result:

```text
PDF builds successfully, 119 pages.
pdftotext extraction refreshed.
```

## Local Review Results

| gate | verdict | evidence |
| --- | --- | --- |
| public readability | `PASS_WITH_LIMITS` | chapters explain the assignment, failure, attempted protections, recurrence mechanism, product remedy, and product test in ordinary language |
| private-residue avoidance | `PASS_WITH_LIMITS` | the chapters avoid filenames, plan IDs, local package paths, and unexplained BGS node references; some broader-proposal implementation sections still contain file examples, but the target chapters do not depend on them |
| four-question structure | `PASS` | both chapters now include `What Had Already Been Tried`, failure scenes, recurrence explanation, and product remedy/test |
| concrete action authority | `PASS_WITH_LIMITS` | both chapters show proposed action -> active facts -> blocked/narrowed/allowed output; first implementation slice could still be more vivid earlier in the proposal |
| fair baselines | `PASS` | direct agent, strong prompt, skill file, reset memo, and thin wrapper are allowed to win or tie if they pass the same traps |
| anti-overclaim | `PASS` | no final proposal readiness, product capability, benchmark win, funding readiness, BGS correctness, implementation readiness, or unsupervised-autonomy claim is made |

## Focused Repair Performed During Review

Before the final build/review pass, the chapters were patched to make the repeated-failure mechanism
more explicit:

- Chapter 1 received a `What Had Already Been Tried` section explaining that task instructions,
  caveats, branch listings, diagnostic labels, forbidden-action notes, and reviews existed but remained
  advisory rather than action-authorizing.
- Chapter 2 received a parallel `What Had Already Been Tried` section explaining that shortening,
  expansion, review, reframing, architecture language, benchmark language, prior-art language,
  implementation language, and explicit writing rules still did not govern release.

The purpose of this repair was to satisfy the four-question case-study standard: what failed, what was
already tried, why recurrence happened, and what AI Junior PI changes.

## Claude Read-Only Review

Claude read-only review result:

```text
VERDICT: ACCEPT_WITH_LIMITS
```

Summary:

- the chapters are mostly understandable without BGS history, filenames, private artifacts, or local
  project lore;
- they substantially answer the four case-study questions;
- the strongest passages are the proposed-action/active-facts/blocked-output transitions;
- baselines are treated as real challengers;
- overclaims are avoided;
- remaining weakness: make the first visible product behavior and first thin implementation slice even
  more vivid, especially for a tired panel reviewer or industrial product builder.

Review record:

`docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs58b_cs59_gated_case_study_rewrite_2026_06_27/cs59_claude_review_result.md`

## Residual Risk

The case-study chapters now pass Stage B with limits, but the whole proposal may still need a front-door
repair that states the first visible product behavior earlier and more brutally simply:

```text
The user asks for bounded research work; the worker proposes a consequential action; the controller
checks evidence, branch state, reader objections, and authorization; the wrong action becomes
unavailable; the PI receives a decision packet instead.
```

That is a next-frontier improvement, not a blocker for the CS59 case-study rewrite gate.
