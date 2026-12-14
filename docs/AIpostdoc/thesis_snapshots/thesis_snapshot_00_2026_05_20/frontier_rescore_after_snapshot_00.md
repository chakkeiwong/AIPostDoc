# Frontier Rescore After Thesis Snapshot 00

Date: 2026-05-20
Basis: baseline thesis trajectory audit of `thesis_snapshot_00`

## Frontier Rescore Summary

| Rank | Node id | Target chapter | Direction | Score rationale | Do not execute yet |
| ---: | --- | --- | --- | --- | --- |
| 1 | `THESIS-INTRO-MODEL-PRIMER-01` | Introduction / model frontier | new high-priority child | The biggest reader-facing blocker is lack of a self-contained introduction, positive thesis argument, and model-primer route. | yes |
| 2 | `CH-NOTATION-TIMING-CANONICAL-01` | Notation, timing, normalization | new high-priority child | Many local results depend on unresolved global timing, domains, and variable definitions; this unlocks every chapter. | yes |
| 3 | `CH-BANK-C77-CHAPTER-INTEGRATION-01` | Banking | rise | C.77 is central to bank-held vs aggregate asset worlds and must be written as a chapter proposition with rejected worlds. | yes |
| 4 | `CH-HH-C52-SDF-BRIDGE-01` | Household / banking bridge | rise | Full household SDF/labor-scale bridge blocks self-contained C.75/C.52 explanation. | yes |
| 5 | `CH-DATA-OBS-MATRIX-MONOGRAPH-01` | Data and measurement | rise | The reader needs an explicit observation/state-space contract and no-likelihood boundary in prose. | yes |
| 6 | `CH-REAL-CALVO-INVESTMENT-PRIMITIVES-01` | Real side | rise moderately | Real side is present but thin; primitive proof packets must become a readable chapter section. | yes |
| 7 | `CH-DYN-MOD-BADGE-MONOGRAPH-01` | Diagnostic Dynare portfolio | conditional | Valuable only if it becomes a branch/badge table and no-promotion explanation in the thesis, not more isolated badge work. | yes |
| 8 | `CH-TOOL-DESIGN-THESIS-INTEGRATOR-01` | Tool design | conditional | Valuable if it implements or specifies an artifact-to-chapter integrator for the next snapshot. | yes |
| 9 | `CH-DYN-MANUSCRIPT-BRANCH-SCORECARD-01` | Diagnostic Dynare portfolio | new conditional child | Claude recommended splitting diagnostic Dynare work into a manuscript branch scorecard and a separate technical badge appendix. | yes |
| 10 | `CHAPTER-THICKENING-PACKAGE-01` | Cross-chapter synthesis | new high-priority child | Claude found several chapters thesis-shaped but still compressed packets; one 50-operation run should thicken at least one chapter into a reader-facing package. | yes |

## New Child Nodes

### `THESIS-INTRO-MODEL-PRIMER-01`

- Research question: What minimal introduction and model primer would let a macro-finance reader
  understand the BGS reconstruction without pilot history?
- Required artifact: revised thesis introduction/model-primer chapter in LaTeX.
- Acceptance test: Claude `thesis_trajectory_review` says the reader can understand the problem,
  mechanism, contribution, and chapter route before seeing local forensic packets.

### `CH-NOTATION-TIMING-CANONICAL-01`

- Research question: What canonical notation/timing table is needed to connect household, banking,
  real-side, policy/OBC, data, and diagnostic `.mod` sections?
- Required artifact: notation/timing table integrated into thesis draft.
- Acceptance test: every major local proposition cites a variable domain/timing convention or
  marks the convention as blocked.

### `CH-BANK-C77-CHAPTER-INTEGRATION-01`

- Research question: Can C.77 bank-held, aggregate, market-clearing, and source-generation worlds be
  explained as a self-contained banking chapter subsection?
- Required artifact: chapter prose with proposition, rejected-world table, forbidden claims, and
  next-test ladder.
- Acceptance test: chapter package improves the banking chapter without claiming final paper error.

### `MODEL-ATLAS-PRIMER-01`

- Research question: What reader-facing model atlas is needed to explain the agents, markets,
  timing, equilibrium objects, and candidate-world logic before local forensic claims?
- Required artifact: model atlas/primer chapter section integrated into the thesis draft.
- Acceptance test: Claude reviewer can read the draft without pilot history and understand the
  economic mechanism before C.57/C.75/C.77 details.

### `CH-HH-C52-SDF-BRIDGE-01`

- Research question: What household SDF/labor-scale bridge is minimally required for the banking
  SDF and C.75 discussion to be self-contained?
- Required artifact: household chapter subsection and dependency note into banking chapter.
- Acceptance test: reader can see why the household block matters for bank-spread equations.

### `CH-DATA-OBS-MATRIX-MONOGRAPH-01`

- Research question: What observation/state-space contract can be documented without likelihood or
  pydsge execution?
- Required artifact: data/measurement chapter section with observable order, excluded columns,
  covariance policy boundary, and no-likelihood certificate.
- Acceptance test: data chapter teaches exactly why likelihood readiness is blocked.

### `CH-DYN-MANUSCRIPT-BRANCH-SCORECARD-01`

- Research question: How should the diagnostic Dynare branch portfolio be presented as a
  manuscript-grade scorecard without implying implementation readiness?
- Required artifact: branch scorecard table in thesis prose plus badge-evidence appendix pointer.
- Acceptance test: the reader can distinguish documented candidate model, diagnostic `.mod`, and
  implementation-ready `.mod` gates.

### `CHAPTER-THICKENING-PACKAGE-01`

- Research question: Which existing thin chapter can be thickened fastest into a
  self-contained dissertation chapter package?
- Required artifact: one revised chapter with model background, notation, assumptions,
  propositions/proofs, witnesses, competing worlds, rejected worlds, implementation implications,
  and next tests.
- Acceptance test: Snapshot 01 shows visible PDF improvement, not just new ledgers.

## Branches To Park Or Penalize

| Node / family | Action | Reason |
| --- | --- | --- |
| More candidate-model records without thesis integration | park | Candidate portfolios already exist; next value is integration into thesis chapters. |
| More diagnostic `.mod` branches without badge/promotion table | penalize | Risk of local implementation drift. |
| Stop-certificate/ledger polishing | penalize | Does not answer the self-contained-monograph question. |
| TFP/posterior/HMC planning | park | Blocked behind state-space contract and final model closure. |

## Next Controller Recommendation

Run a bounded 50-valid-operation pass, not a 150/300-operation pass, with the explicit goal:

```text
produce thesis_snapshot_01 that visibly improves the thesis-shaped PDF over snapshot_00
```

The first selected node should be either `THESIS-INTRO-MODEL-PRIMER-01` or
`CH-NOTATION-TIMING-CANONICAL-01`, because both unlock multiple downstream chapters and directly
serve the governing reader question.

Claude's Snapshot 00 review specifically warns that the next run should optimize for
`reader_unlock_per_page`, not `new_forensic_evidence_per_node`.
