# Phase 05 Subplan: Review And Audit Protocol

Date: 2026-05-21
Target class: `design_document_review_audit_protocol`

## Objective

Create a concrete review/audit protocol for future AI-PostDoc design-document
substance reviews.

## Output Contract

Concrete output: Markdown protocol under
`docs/AIpostdoc/standards/ai_postdoc_design_document_review_protocol.md`.

Required delta: future reviews must ask substance questions and record target
limits rather than accepting structure, build success, or general clarity.

## Required Contents

- review prompt template;
- target-class declaration;
- major-blocker list;
- per-chapter acceptance matrix;
- audit record format requiring reviewers to cite chapter-level missing
  mechanism, tradeoff, enforcement hook, claim boundary, and reader-facing
  synthesis findings;
- forbidden promotions;
- max-five review loop rule;
- reviewer availability/fallback labels;
- non-claims.

## Gate

Pass only if review acceptance cannot transfer to:

- PDF rewrite permission;
- implementation readiness;
- production readiness;
- BGS scientific correctness;
- thesis progress.

## Review

Claude target class: `design_document_review_audit_protocol_review`.

Major blocker if the protocol can accept checklist convergence or outline-level
substance.

## Non-Claims

The protocol does not make Claude infallible and does not certify the old PDF.
