# Phase 04 Subplan: Validator And Tests For Document-Substance Gates

Date: 2026-05-21
Target class: `document_substance_validator_implementation`

## Objective

Implement focused validator behavior and tests for AI-PostDoc design-document
substance gates.

## Output Contract

Concrete output:

- validator module under `src/dynaremcp/`;
- focused tests under `tests/`;
- fixtures under `docs/AIpostdoc/document_substance/fixtures/`.

Required delta: bad document-substance fixtures fail and the positive
substantive chapter-slice fixture passes.

## Implementation Scope

Allowed:

- standalone document-substance schema/model;
- validator for chapter required elements, target-transfer claims, and rewrite
  gate state;
- pytest coverage for required fixtures.

Forbidden:

- industrial-design PDF rewrite;
- unrelated Stage 0 governance schemas;
- new BGS research;
- thesis progress claims.

## Gate

Pass only if:

```bash
python -m pytest -q tests/test_decision_kernel.py
python -m pytest -q tests/test_ai_postdoc_design_document_substance.py
```

both pass and negative fixtures fail for the expected reasons.

## Review

Claude target class: `document_substance_validator_implementation_review`.

Major blocker if tests fail, known negative fixtures pass, or implementation
permits rewrite before gates.

## Non-Claims

The validator is a focused writing-behavior gate, not a general prose-quality
judge.
