# CS59 Case-Study Rewrite Close Record

Date: 2026-06-27

## Close Verdict

```text
CS58B_CS59_GATED_CASE_STUDY_REWRITE_COMPLETED_WITH_LIMITS
CS58_INVALIDATED_CLOSE_NOT_REINSTATED
CS58B_DEPTH_GATE_USED_ONLY_AS_STAGE_B_AUTHORIZATION
CS59_PUBLIC_CHAPTER_REWRITE_ACCEPTED_WITH_LIMITS
FINAL_PROPOSAL_READINESS_NOT_CLAIMED
```

## What Was Completed

The corrected CS58B-CS59 block completed the gated sequence:

```text
CS58B evidence reconstruction
-> adversarial weak-row pass
-> CS58B depth gate
-> CS59 same-artifact chapter rewrite
-> PDF rebuild and text extraction
-> local review
-> Claude read-only review
-> close record
```

The two public case-study chapters were rewritten in the canonical v0 proposal TeX. They now contain:

- a public assignment scene;
- a human-readable failure description;
- a `What Had Already Been Tried` section;
- concrete failure scenes;
- explanation of why recurrence happened;
- product remedies as changed action authority;
- fair baseline tests;
- explicit non-claims.

## Artifacts

Plan:

`docs/plans/ai_junior_pi_cs58b_cs59_gated_case_study_rewrite_plan_2026-06-27.md`

Stage A package:

- `cs58b_source_sampling_ledger.md`
- `cs58b_failure_reconstruction_matrix.md`
- `cs58b_public_chapter_scene_map.md`
- `cs58b_adversarial_weak_row_pass.md`
- `cs58b_depth_gate_review.md`

Stage B proposal artifacts:

- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.tex`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.pdf`
- `docs/AIpostdoc/reviews/ai_junior_pi_full_proposal_v0_2026_06_15/rendered_artifact/ai_junior_pi_full_proposal_v0.txt`

Stage B review artifacts:

- `cs59_claude_review_prompt.md`
- `cs59_claude_review_result.md`
- `cs59_case_study_rewrite_review.md`
- `cs59_case_study_rewrite_close_record.md`

## Verification

Build:

```text
latexmk -pdf -interaction=nonstopmode ai_junior_pi_full_proposal_v0.tex
```

Result:

```text
Output written on ai_junior_pi_full_proposal_v0.pdf (119 pages).
All targets are up-to-date.
```

Extraction:

```text
pdftotext ai_junior_pi_full_proposal_v0.pdf ai_junior_pi_full_proposal_v0.txt
```

Text anchors confirm the two chapters and both `What Had Already Been Tried` sections render in the
PDF-derived text.

Claude read-only review:

```text
VERDICT: ACCEPT_WITH_LIMITS
```

## Non-Claims

This close record does not claim:

- final proposal readiness;
- funding or panel readiness;
- product capability;
- benchmark win;
- held-out baseline win;
- implementation readiness;
- BGS correctness;
- posterior validity;
- runtime/model-file authorization;
- `.mod` or YAML authorization;
- unsupervised autonomy.

## Remaining Weakness

The most important remaining weakness is not in the two case-study chapters alone. It is a whole-proposal
front-door issue:

```text
The first visible product behavior and first thin implementation slice should be made even more vivid
earlier in the proposal.
```

The case studies now tell the failure story and product remedy well enough for this stage. The next
proposal frontier should compress the product's first action into a simple reader memory near the front
and ensure the first implementation slice is visible before the reader reaches the detailed architecture
and evidence layers.

## Next Frontier

Recommended next frontier:

```text
FRONT_DOOR_FIRST_VISIBLE_BEHAVIOR_REPAIR
```

Purpose:

- add a simple, early product behavior memory;
- make the first implementation slice feel inevitable;
- preserve the improved case-study chapters;
- avoid shortening away due diligence, prior art, benchmarks, or build substance.

This is a proposal-shaping frontier, not a runtime/model-file frontier.
