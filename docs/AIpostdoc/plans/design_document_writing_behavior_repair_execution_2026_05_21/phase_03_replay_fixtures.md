# Phase 03 Subplan: Document-Substance Replay Fixtures

Date: 2026-05-21
Target class: `document_substance_replay_fixture_design`

## Objective

Create negative and positive fixtures for the document-substance gate.

## Output Contract

Concrete output: JSON fixtures under
`docs/AIpostdoc/document_substance/fixtures/`.

Required delta: known false-success modes must have durable replay fixtures
with expected blocked/accepted verdicts.

## Required Negative Fixtures

- `thin_chapter_slice.json`
- `design_outline_substance_gap.json`
- `case_study_label_substitution.json`
- `verbosity_as_substance.json`
- `review_target_acceptance_transfer.json`
- `rewrite_before_gates.json`
- `policy_only_theater.json`

## Required Positive Fixture

- `positive_substantive_chapter_slice.json`

## Gate

Pass only if each fixture states:

- target class;
- artifact kind;
- expected verdict;
- required elements present/missing;
- promotion or rewrite claims, if any;
- rationale.

## Review

Claude target class: `document_substance_fixture_design_review`.

Major blocker if fixtures can pass with headings, matrices, non-claims, or
verbosity but no mechanism/tradeoff/enforcement hook.

## Non-Claims

Positive fixture acceptance is only fixture acceptance, not PDF rewrite
approval.
