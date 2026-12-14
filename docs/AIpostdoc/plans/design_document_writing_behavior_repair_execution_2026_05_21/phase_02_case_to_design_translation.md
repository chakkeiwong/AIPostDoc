# Phase 02 Subplan: Case-To-Design Translation Standard

Date: 2026-05-21
Target class: `case_to_design_translation_standard`

## Objective

Define how BGS/full-real-life case-study lessons must become design mechanisms,
worked scenarios, gates, and non-claims in future design documents.

## Output Contract

Concrete output: a Markdown standard under
`docs/AIpostdoc/standards/ai_postdoc_case_to_design_translation_standard.md`.

Required delta: prevent case-study names from acting as labels or slogans by
requiring each lesson to produce an enforceable design consequence.

## Required Contents

- translation block schema;
- BGS lesson to design mechanism table;
- witness/reliability language;
- examples of allowed design-evidence use;
- negative example of case evidence with no mechanism;
- BGS non-claims.

## Gate

Pass only if every translation block requires:

- case failure;
- source artifact or family;
- old behavior;
- why old checks passed;
- why the real goal failed;
- design mechanism;
- worked scenario;
- gate or replay implication;
- non-claim.

## Review

Claude target class: `case_to_design_translation_standard_review`.

Major blocker if the artifact makes unsupported BGS scientific claims or leaves
case lessons descriptive only.

## Non-Claims

This phase does not run new BGS research and does not certify BGS model
correctness.
