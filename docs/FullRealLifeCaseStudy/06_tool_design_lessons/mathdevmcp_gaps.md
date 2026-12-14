# MathDevMCP Gaps From BGS Pilot

Evidence source: Phase 1 stop decision before Phase 3.

## Blockers

- MathDevMCP was not reached because equation transcription was not review-grade. The next useful tool entry point is not proof checking, but assisted transcription governance: label map, source quote, normalized expression, and status.

## High-Value Improvements

- Add or document a workflow for "low-confidence PDF equation transcription": import page/line candidates, create LaTeX labels, mark each expression as quoted/parsed/manual/checked, then route only reviewed labels to derivation audit.
- Add temporal-contract templates for DSGE papers where timing conventions are partly in prose and partly in equations.

## Documentation/User-Education Gaps

- Clarify certification boundaries: MathDevMCP can check a given formalized expression/derivation, but it cannot certify that a low-confidence PDF extraction is the paper's intended equation.



## Phase 3b Observations - 2026-05-15T01:22:38+08:00

- Useful: MathDevMCP indexed the controlled Phase 3b note and preserved 40 labels with line provenance.
- Blocker/high value: proof-audit output correctly returned `manual_formalization_required`, but the workflow needs a macro-finance transcription/formalization intake mode before derivation audit.
- Documentation gap: system Python 3.10 fails on `tomllib`; conda Python works. The supported Python/runtime expectation should be explicit.
- Search gap: `search-latex marginal` and `search-latex capital` returned empty results despite relevant prose/labels in the note, suggesting search tokenization/index coverage needs review.

## Phase 4-10 Research-Salvage Observations - 2026-05-15T08:47:52+08:00

- Useful: Phase 3d-style residual comparisons are the right shape for forensic validation. They
  can prove equivalence under explicit mappings while rejecting only a tested mapping.
- Blocker/high value: MathDevMCP needs first-class problem-card support: hypothesis, primitive
  derivation target, test plan, result, surviving worlds, rejected worlds.
- High value: add derivation templates for common macro-finance blocks: household habits under
  trend growth, banker net-worth laws, portfolio FOCs, ZLB/complementarity systems, and measurement
  equations.
- High value: add automatic "simple residual diagnosis" suggestions. Example: if a failed mapping
  differs by `2*OM*rd`, propose sign-convention and transcription-sign hypotheses.
- Guidebook need: teach users to reject mappings, not papers, unless all reasonable worlds fail.

## Phase 4 Banking Derivation Template Gap (2026-05-15T14:12:00+08:00)

- Blocker/high-value gap: MathDevMCP needs macro-finance primitive derivation templates for banker net-worth laws, split into old-banker survival law, new-banker entry, balance-sheet identities, market-clearing aggregation, and growth normalization. C.76 closed at the leading-factor level, but C.77 still requires market-clearing/QE closure tests.
