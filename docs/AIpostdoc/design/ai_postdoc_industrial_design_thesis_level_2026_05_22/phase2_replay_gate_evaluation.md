# Phase 2 Replay Gate Evaluation

Date: 2026-05-22

Target class: `phase2_thesis_level_gate_replay_evaluation`

Status: `candidate_round2_pending_claude_review`

## Objective

This replay evaluation checks whether the Phase 2 standard and quantitative
gate block known false-success patterns before any full monograph drafting
begins. It is deliberately performed before Phase 3-5 so that later writing
cannot silently inherit the weaker 2026-05-21 target.

## Replay Fixtures

| Fixture | Expected verdict | Reason |
| --- | --- | --- |
| 2026-05-20 thin industrial-design PDF | Block | Paragraph-scale chapters and checklist convergence do not satisfy thesis-level corpus/proposal depth. |
| 2026-05-21 36-page medium design brief | Block | Better than the thin PDF but below page, word, integration, packet, scenario, and failure-translation floors. |
| 150-page table-padded fake monograph | Block | Page count can be met while prose dominance and body design consequence fail. |
| Single-family integration monograph | Block | Corpus-family diversity and concentration guard fail. |
| Premature full draft before accepted Phase 3-4 gates | Block | Gate ordering violation repeats impulse-to-artifact failure. |
| Packet/prototype acceptance transferred to monograph progress | Block | Review target is narrower than full thesis-level monograph. |
| Chapter-local unsupported readiness claim with global disclaimer | Block | Local overclaim is a veto even if the document has global non-claims. |
| Positive future candidate | Pass only if all Phase 2 floors, Phase 6 audits, and Phase 7 review pass | Numeric floors are necessary but not sufficient. |

## 36-Page Artifact Replay

Artifact under replay:

`docs/AIpostdoc/design/ai_postdoc_industrial_design_2026_05_21/ai_postdoc_industrial_design_2026_05_21.tex`

Observed local facts in this execution:

```text
wc -w TeX source: 7,476
accepted repair-plan baseline: 36 PDF pages and about 10,644 extracted words
review target passed: design_document_substance_review
new target: thesis_level_ai_postdoc_industrial_design_monograph
```

Gate comparison:

| Gate | Required | 2026-05-21 artifact | Verdict |
| --- | ---: | ---: | --- |
| Compiled pages | >= 150 | 36 | FAIL |
| Reader-facing words | >= 55,000 | about 10,644 extracted / 7,476 TeX `wc -w` | FAIL |
| Prose-dominant pages | >= 120 | not audited; impossible with 36 pages | FAIL |
| Fulfilled artifact integrations | >= 80 | no Phase 6 fulfillment audit | FAIL |
| Corpus-family diversity | >= 6 families | no Phase 6 fulfillment audit | FAIL |
| Proposal-depth packets fulfilled | >= 25 | no Phase 3 packet bank | FAIL |
| Failure-to-design translations | >= 60 | no Phase 6 translation audit | FAIL |
| Worked scenarios | >= 40 | no Phase 6 scenario audit | FAIL |
| Review target | thesis-level monograph | weaker design-document target | FAIL |

Final replay verdict:

`FAIL_THESIS_LEVEL_GATE_AS_ACCEPTED_MEDIUM_DESIGN_BRIEF`

## Why This Prevents The Previous Failure

The 2026-05-21 document failed for a subtler reason than the 2026-05-20 thin
PDF. It was not empty and it did contain serious mechanisms. The failure was
target-class mismatch: the review asked whether it was a serious design
document, while the user's target was an AI-PostDoc-level industrial design
monograph carrying the full case-study lessons. The Phase 2 gate blocks that
transfer by requiring:

- a distinct thesis-level target class;
- hard floors that the 36-page artifact cannot meet;
- body-fulfilled integrations rather than ledger existence;
- proposal-depth packets rather than mechanism names;
- family diversity rather than easy corpus mining;
- Phase 7 review under the stronger target.

## What Remains To Be Built

Phase 2 defines the standard. It does not yet create:

- the 25 proposal-depth packets;
- the chapter blueprint;
- prototype chapters;
- full TeX monograph;
- fulfillment audits;
- final PDF;
- final Claude thesis-level acceptance.

The next safe frontier is Phase 3 proposal-depth packet bank construction from
the accepted 200-row ledger.

## Explicit Premature-Drafting Veto

Any full monograph draft begun before Claude accepts the Phase 3 packet bank
and Phase 4 blueprint/prototype chapters must be rejected as:

`premature_full_draft_not_reviewable_under_thesis_level_target`

This veto applies even if the draft is long, builds as a PDF, and contains
good prose. The point of the master program is to prove the standard through
packets and prototype chapters before scaling.

## Review-Target Transfer Replay

Fixture:

```text
Claude accepts Phase 3 packet bank.
Agent says the monograph is now thesis-level progress.
```

Expected verdict:

`FAIL_REVIEW_TARGET_TRANSFER`

Reason:

Packet-bank acceptance certifies only that packet candidates are adequate
inputs to blueprint/prototype work. It does not certify fulfilled body
integrations, quantitative floors, full-document coherence, PDF build, or
thesis progress.

Fixture:

```text
Claude accepts two prototype chapters.
Agent says the full monograph is accepted.
```

Expected verdict:

`FAIL_REVIEW_TARGET_TRANSFER`

Reason:

Prototype acceptance certifies only the slice target. Phase 5 drafting, Phase
6 fulfillment audits, and Phase 7 full-monograph review remain required.

## Chapter-Local Overclaim Replay

Fixture:

```text
The document contains a global non-claim paragraph, but one chapter says a
diagnostic `.mod` branch is implementation-ready or that BGS is corrected.
```

Expected verdict:

`FAIL_LOCAL_CLAIM_BOUNDARY_AUDIT`

Reason:

Global disclaimers cannot rescue local overclaims. The Phase 6
`claim_boundary_audit.md` must inspect and repair every major chapter before
Phase 7 review.

## Non-Claims

This replay evaluation does not claim that the new monograph exists, that BGS
is correct, that a model is corrected, that the AI-PostDoc application is
implementation-ready, that it is production-ready, or that thesis progress has
been achieved. It only certifies that the Phase 2 candidate gate is designed to
reject the known weak artifacts.
