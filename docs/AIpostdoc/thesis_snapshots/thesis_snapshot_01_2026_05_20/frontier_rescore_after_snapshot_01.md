# Frontier Rescore After Thesis Snapshot 01

Date: 2026-05-20
Basis: Snapshot 01 semantic-delta audit before Claude review

## Rescored Frontier

| Rank | Node id | Target chapter | Direction | Why |
| ---: | --- | --- | --- | --- |
| 1 | `SNAP02-MODEL-ATLAS-NOTATION-TIMING-01` | Model atlas / notation | New top priority | Snapshot 01 has a thesis but still lacks a self-contained model atlas for a macro-finance reader. |
| 2 | `SNAP02-CANDIDATE-PORTFOLIO-APPENDIX-01` | Candidate portfolio | Rise | The ranked table is useful but too compressed; it needs source paths, claim limits, and next tests in an appendix. |
| 3 | `SNAP02-INTRO-LITERATURE-CONTEXT-01` | Introduction | Rise | The thesis statement exists but needs literature/macro-finance context and motivation. |
| 4 | `SNAP02-DATA-OBC-CONTRACT-CHAPTER-01` | Data/OBC | Rise | This chapter is one of the clearest reader-unlock candidates and blocks likelihood claims. |
| 5 | `SNAP02-BANKING-CHAPTER-THICKENING-01` | Banking | Conditional rise | Banking is central but should be thickened only around explicit C.75/C.77 blockers and no-overclaim rules. |
| 6 | `SNAP02-HOUSEHOLD-CHAPTER-THICKENING-01` | Household | Conditional rise | Household is important, but C.52 labor-scale and C.57 source-generation blockers must stay explicit. |
| 7 | `SNAP02-REAL-SIDE-CHAPTER-THICKENING-01` | Real side | Conditional rise | Useful if it adds primitive-proof ladder exposition rather than more template summaries. |
| 8 | `SNAP02-PRESENTATION-FORMATTING-PASS-01` | Whole manuscript | Rise modestly | Current PDF has overfull boxes and long identifiers; presentation matters for monograph trajectory. |
| 9 | `BROAD-RESEARCH-OPS-RESTART-01` | Global frontier | Park | Broad research should wait until Snapshot 02 integration path is specified. |

## New Child Nodes

### `SNAP02-MODEL-ATLAS-NOTATION-TIMING-01`

Required artifact: a revised model-atlas chapter with agents, markets, timing, variables, candidate
worlds, and a canonical notation/timing table.

Acceptance test: a macro-finance reader can understand what the model is trying to be before seeing
C.52/C.75/C.77 details.

### `SNAP02-CANDIDATE-PORTFOLIO-APPENDIX-01`

Required artifact: appendix-quality portfolio table with candidate id, scope, equations, witnesses,
blocked gates, `.mod` disposition, forbidden claims, and next tests.

Acceptance test: the reader can tell which candidate worlds are preserved, ranked, split, parked, or
pruned.

### `SNAP02-INTRO-LITERATURE-CONTEXT-01`

Required artifact: expanded introduction with the macro-finance motivation, QE/intermediary
mechanism, and why forensic recovery is scientifically useful.

Acceptance test: the artifact reads like the beginning of an academic monograph, not only a case
report.

## Parked Work

- New pydsge/runtime research.
- New diagnostic `.mod` branch generation.
- TFP/HMC/posterior work.
- Large operation-budget runs not tied to Snapshot 02 body deltas.

## Controller Recommendation

Do a bounded integration pass before any large research run:

```text
produce thesis_snapshot_02 by improving the model atlas / notation-timing chapter and candidate
portfolio appendix, using only existing artifacts unless a named blocker requires a small targeted
research operation.
```
