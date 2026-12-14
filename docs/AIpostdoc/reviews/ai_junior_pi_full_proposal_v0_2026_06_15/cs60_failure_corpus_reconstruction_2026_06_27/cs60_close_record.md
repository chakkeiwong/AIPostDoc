# CS60 Failure-Corpus Reconstruction Close Record

Date: 2026-06-27

Plan:

```text
docs/plans/ai_junior_pi_cs60_failure_corpus_reconstruction_plan_2026-06-27.md
```

Package:

```text
docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/cs60_failure_corpus_reconstruction_2026_06_27/
```

## Verdict

```text
CS60_FAILURE_CORPUS_RECONSTRUCTION_STUDY_PACKAGE_COMPLETE_WITH_LIMITS
CS59_READABILITY_REPAIR_ACCEPTED_WITH_LIMITS
FULL_CASE_STUDY_STANDARD_NOT_YET_CLOSED_BY_PROPOSAL_PROSE
GIGANTIC_FAILURE_CORPUS_GAP_NARROWED_NOT_CLOSED
FINAL_PROPOSAL_PROSE_NOT_WRITTEN
FINAL_PROPOSAL_READINESS_NOT_CLAIMED
PRODUCT_CAPABILITY_NOT_CLAIMED
BENCHMARK_WIN_NOT_CLAIMED
```

## What CS60 Completed

CS60 produced a serious study package before any proposal rewrite:

| artifact | status | role |
| --- | --- | --- |
| `cs60_failure_corpus_inventory.md` | complete with limits | Counts corpus scale, records source classes sampled, distinguishes counts from proof. |
| `cs60_failure_family_atlas.md` | complete with limits | Sixteen failure families with problem, attempted controls, recurrence mechanism, bad next action, product prevention, product objects, first test, and baseline challenge. |
| `cs60_prevention_mechanism_map.md` | complete with limits | Translates failure families into product objects, gates, transition-level acceptance rules, and prototype command surfaces. |
| `cs60_benchmark_regression_suite.md` | complete with limits | Designs fixtures, scoring ledgers, 0-5 scoring scale, vetoes, action extraction, lose/tie conditions, and minimum benchmark batteries. |
| `cs60_proposal_translation_map.md` | complete with limits | Maps CS60 findings into future human-readable proposal chapters without exposing internal filenames or artifact IDs. |
| `cs60_adversarial_depth_review.md` | complete | Records weak rows, additional source sampling, same-artifact repairs, and depth-gate verdict. |
| `cs60_claude_review_prompt.md` | complete | Bounded read-only review prompt prepared. |
| `cs60_claude_review_result.md` | complete | Claude review was later run after explicit PI approval for bounded current-repo disclosure; verdict `ACCEPT_WITH_LIMITS`. |
| `cs60_close_record.md` | complete | This close record. |

## Material Findings

The central CS60 finding is:

```text
The agent often knew the right caution, but the caution did not govern the next action.
```

The sharper finding after the adversarial pass is:

```text
Some local controls worked. Branch-retention audits passed, sidecars synchronized, diagnostic gates
blocked overclaims, and phase close records preserved limits. The recurring failure was that these
local controls did not compose into lifecycle action authority across restarts, reports, and goal close.
```

Therefore the product hypothesis is not "write better memos." It is:

```text
state-backed action authority
```

where worker proposals are canonicalized, checked against live state, and either allowed, narrowed,
blocked, repaired, continued, or routed to a human decision.

## Depth Gate Status

| gate item | status |
| --- | --- |
| BGS evidence sampled | `PASS_WITH_LIMITS` |
| proposal-writing evidence sampled | `PASS_WITH_LIMITS` |
| live controller/goal-execution evidence sampled | `PASS` |
| each accepted family has concrete source support | `PASS_WITH_LIMITS` |
| each accepted family has recurrence mechanism | `PASS` |
| each prevention changes action authority | `PASS_AFTER_REPAIR` |
| benchmark fixtures can make AI Junior PI lose or tie | `PASS_AFTER_REPAIR` |
| adversarial weak-row pass run | `PASS` |
| additional source evidence sampled in adversarial pass | `PASS` |
| same artifacts repaired after weak-row pass | `PASS` |
| Claude read-only review | `PASS_WITH_LIMITS_AFTER_EXPLICIT_DISCLOSURE_APPROVAL` |
| close record preserves limits | `PASS` |

## Additional Sampling Added During Adversarial Pass

CS60 did not stop at the first package. The adversarial pass added:

- branch-retention audit evidence showing local L64/L68/EQ8 branch and guard survival;
- sidecar synchronization evidence showing sidecars can pass locally but still be optional to later action paths;
- the existing action-extraction/adjudication protocol from the baseline comparator design;
- the existing integrated controller command-surface design.

This repaired a major weakness in the first pass: it no longer falsely implies the prior workflow had
no controls. It now says the prior controls were local and non-compositional.

## Claude Review Update

Claude read-only review was first blocked by an external-disclosure escalation boundary. The PI then
explicitly approved sending current-repo files to Claude Code for bounded read-only review. The review
was rerun through:

```text
bash /home/chakwong/python/claudecodex/scripts/claude_worker.sh
```

The result is recorded in:

```text
cs60_claude_review_result.md
```

Claude's verdict was `ACCEPT_WITH_LIMITS`. The review strengthened the CS61 rewrite requirements:
collapse the wide atlas into a core set, write end-to-end episode traces, ban internal vocabulary from
the public reader path, foreground thin-wrapper tie/win conditions, and preserve the hierarchy from
local controls to failed composition to productized action authority.

## Verification

Focused local checks:

```text
find cs60 package -maxdepth 1 -type f
wc -l cs60 package/*.md
rg depth/overclaim/baseline/lifecycle markers
git status --short cs60 package and plan
```

Observed:

```text
9 CS60 package files present
Claude result updated after explicit disclosure approval
depth-gate and nonclaim markers present
CS60 plan and package are untracked/new files in the current dirty worktree
```

## What CS60 Does Not Claim

CS60 does not claim:

- final proposal readiness;
- final case-study chapter readiness;
- product capability;
- benchmark execution or benchmark win;
- AI Junior PI superiority over Claude/Codex/prompt/skill/thin-wrapper baselines;
- implementation readiness;
- funding readiness;
- BGS correctness;
- posterior validity;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

## Remaining Gaps

1. The study package is representative, not exhaustive across all 25,000-plus BGS files.
2. The benchmark suite is designed, not run.
3. The proposed product objects and gates are prototype-guiding, not implementation-complete.
4. Claude/external review accepted the study package with limits; those limits must govern CS61.
5. The future public chapters still must be written carefully; dumping CS60 tables into the proposal
   would repeat the artifact-burden failure.

## Next Frontier

The next valid frontier is not another broad archaeology pass unless the PI requests exhaustive corpus
mining. The next frontier should be:

```text
CS61_TWO_CASE_STUDY_CHAPTER_REWRITE_FROM_CS60_STUDY_PACKAGE
```

Scope:

- rewrite the two case-study chapters from the CS60 scene map;
- include the new "local controls did not compose" chapter/section;
- keep public prose human-readable and persuasive;
- avoid filenames, artifact IDs, and private BGS vocabulary in the main proposal;
- translate mechanisms into scenes, product transitions, and benchmark tests;
- preserve all nonclaims.

CS61 should not claim final proposal readiness unless the rewritten chapters pass a fresh reader review.
