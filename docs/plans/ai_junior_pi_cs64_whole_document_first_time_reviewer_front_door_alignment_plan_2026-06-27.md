# CS64 Whole-Document First-Time-Reviewer And Front-Door Alignment Plan

Date: 2026-06-27

Status: active continuation after CS63

## Objective

Read the current 129-page AI Junior PI v0 proposal as a smart first-time reviewer with no project history.
Check whether the opening pages prepare the reader for the late CS62/CS63 case-study and
implementation-backing layers. If the front door still leaves the reader asking what the product is, why
it is not just prompt plus files, what the first build is, or why the two case-study chapters matter, patch
the same proposal front door.

This is a whole-document alignment pass, not a new proposal rewrite and not a final-readiness claim.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the rendered v0 proposal let a first-time academic/industrial reviewer understand the product, the emotional reason to keep reading, the first build behavior, the fair baseline challenge, and the role of the late case-study chapters without private project history? |
| baseline | Current 129-page PDF after CS62/CS63: late case-study and implementation-backing layers are stronger, but the front door may not fully prepare the reader for them. |
| primary criterion | A local first-time-reader review and bounded Claude review identify whether same-document front-door repair is required; if required, canonical TeX/PDF/text are patched and rebuilt. |
| veto diagnostics | Review becomes another memo with no proposal delta when repair is required; public text adds private filenames or CS labels; front door claims final readiness or product capability; patch moves the two case-study chapters earlier against prior user direction; patch shortens away substance; PDF not rebuilt/read-checked. |
| explanatory diagnostics | first 5 pages read, table of contents read, late case-study/CS63 alignment read, private-vocabulary grep, PDF page count, log scan, rendered anchor scan, Claude read-only review. |
| not concluded | final proposal readiness, funding readiness, product capability, benchmark win, implementation readiness, BGS correctness, runtime/model-file authorization, unsupervised autonomy. |
| preserving artifacts | CS64 plan, local review, Claude prompt/result, patched TeX/PDF/text if needed, close record. |

## Skeptical Audit

Risk: CS64 could become a vague "make it nicer" pass.

Response: the review must answer five concrete first-time-reader questions:

1. What is AI Junior PI?
2. What painful work does it remove from the senior PI?
3. What is the first product behavior that proves this is not only text files plus an LLM?
4. Why do the damaged-paper and proposal-writing case studies matter?
5. What would let a prompt, skill file, existing tool, or thin wrapper beat or shrink the product?

Risk: CS64 could move the late case-study chapters earlier, violating the user's direction.

Response: do not move the chapters. Patch signposting and front-door alignment only.

Risk: CS64 could stop after review.

Response: if review finds same-document repair is required, patch the proposal and rebuild. A review memo
alone is not a valid close.

Audit verdict:

```text
PASS_TO_EXECUTE_CS64_WHOLE_DOCUMENT_FIRST_TIME_REVIEWER_ALIGNMENT
```

## Required Phases

1. Rendered artifact check:
   - confirm PDF/text/log state;
   - inspect first pages, table of contents, case-study chapters, and CS63 section.
2. Local first-time-reader review:
   - adopt academic reviewer, seasoned industrial manager, skeptical AI-tool reviewer, and first-year
     builder personas;
   - record fatal confusions and same-document repair obligations.
3. Claude read-only review:
   - ask for first-time-reader/front-door alignment verdict;
   - require concrete must-fix items and overclaim/private-vocabulary risks.
4. Same-document repair if required:
   - patch canonical proposal TeX only where needed;
   - preserve substance and chapter placement;
   - rebuild PDF/text.
5. Close:
   - write CS64 local review, Claude result, and close record;
   - name the next frontier.

## Stop Conditions

Stop only for:

```text
LaTeX_build_blocker_unrepaired
missing_source_evidence_that_changes_substantive_claim
external_disclosure_boundary
human_product_direction
runtime_or_model_file_authorization
unrepaired_controller_blocker
```

Invalid stops:

```text
plan_written
review_written_but_same_document_repair_required
PDF_compiled_but_not_read_checked
Claude_accept_with_limits_without_local_audit
phase_close_with_safe_next_frontier_available
```
