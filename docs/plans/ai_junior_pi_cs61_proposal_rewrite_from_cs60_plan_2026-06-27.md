# CS61 Proposal Rewrite From CS60 Plan

Date: 2026-06-27

Status: active rewrite plan

## Objective

Produce a new reader-facing proposal/document version from the CS60 failure-corpus reconstruction.
CS60 was only substrate. The current objective is to patch the actual canonical v0 proposal TeX,
compile the PDF, and record honest review results.

Do not claim final proposal readiness, product capability, benchmark win, or funding readiness.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Can the canonical proposal be materially improved by translating CS60 into human-readable case-study chapters with core episode chains rather than taxonomy prose? |
| baseline | The current 119-page v0 proposal after CS59, plus CS60 study package and Claude `ACCEPT_WITH_LIMITS` review. |
| primary criterion | Rendered proposal contains a new proper CS61 case-study layer that collapses the wide atlas into a small core, includes end-to-end episode traces, explains local-control success versus lifecycle-composition failure, foregrounds thin-wrapper tie/win conditions, and avoids private artifact vocabulary in the public reader path. |
| veto diagnostics | The rewrite merely pastes CS60 tables; internal IDs/filenames dominate; product mechanisms remain nouns without actions; thin-wrapper baselines are straw-manned; no PDF is compiled; local reader check says the proposal still looks like process residue. |
| explanatory diagnostics | page count, text anchors, line scans for banned terms, local reader review, Claude review if authorized. |
| not concluded | final proposal readiness, product capability, benchmark win, funding readiness, BGS correctness, implementation readiness, unsupervised autonomy. |
| preserving artifacts | CS61 plan, TeX include, compiled PDF/text, review/close record. |

## Skeptical Audit

| risk | response |
| --- | --- |
| replacing weak taxonomy with longer taxonomy | Collapse to core scenes and episode traces: source episode, attempted control, bypass/non-composition, bad next action, gated product action. |
| public prose leaks internal vocabulary | Ban or minimize terms such as artifact ID, CS number, target class, side effect, protected transition, candidate-family packet, close record, reset memo. If a technical term is needed, explain it in ordinary language first. |
| pretending prior controls did not exist | Say explicitly that branch audits, sidecars, diagnostic cautions, and review loops sometimes worked locally; the product gap is lifecycle composition. |
| benchmark section still decorative | State that strong prompts, skill files, templated audits, and thin wrappers can win or tie, and what product claim shrinks if they do. |
| no real document delta | Patch the canonical proposal TeX and compile PDF/text. A side memo alone fails. |

Audit verdict:

```text
PASS_TO_REWRITE_CANONICAL_PROPOSAL_WITH_CS61_SCOPE
```

## Core Failures To Carry Into Proposal

Use only the core public set:

1. Practical witness versus authoritative witness.
2. Green check versus broad permission.
3. Useful phase result versus completed work block.
4. Reader confusion versus review readiness.
5. Local controls worked but did not compose.
6. Thin-wrapper/prompt/skill baseline may win or shrink the product.

## Required Artifacts

| artifact | status target |
| --- | --- |
| `ai_junior_pi_cs61_case_study_rewrite_2026_06_27.tex` | new reader-facing include |
| canonical `ai_junior_pi_full_proposal_v0.tex` | patched to render CS61 include and hide superseded CS59 case-study block |
| canonical `ai_junior_pi_full_proposal_v0.pdf` | rebuilt |
| canonical `ai_junior_pi_full_proposal_v0.txt` | regenerated |
| `cs61_proposal_rewrite_review_2026_06_27.md` | local review |
| `cs61_proposal_rewrite_close_record_2026_06_27.md` | close record |

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
human_product_direction
external_disclosure_boundary
runtime_or_model_file_authorization
```

Invalid stops:

```text
plan_written
include_written_but_not_compiled
PDF_compiled_but_not_read_checked
Claude_or_local_acceptance_without_same_artifact_delta
```
