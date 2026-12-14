# Dominance Audit Against v1 And Snapshot 01

Snapshot: `thesis_snapshot_02`
Date: 2026-05-20

## Purpose

Snapshot 01 was a conceptual reframing, but relative to
`partial_thesis_candidate_v1.pdf` it compressed away too much substantive model content. This
audit applies the corrected rule:

```text
A new thesis snapshot must preserve or improve the best previous reader-facing thesis substance.
Material body delta is not enough if the new draft is a regression.
```

## Compared Artifacts

| Artifact | Path | Pages | Role |
| --- | --- | ---: | --- |
| v1 baseline | `/home/chakwong/python/DynareMCP/docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.pdf` | 35 | Previous best substantive thesis artifact |
| Snapshot 01 | `/home/chakwong/python/DynareMCP/docs/AIpostdoc/thesis_snapshots/thesis_snapshot_01_2026_05_20/thesis_snapshot_01.pdf` | 25 | Conceptual reframing, but content regression against v1 |
| Snapshot 02 / v2 | `/home/chakwong/python/DynareMCP/docs/AIpostdoc/thesis_snapshots/thesis_snapshot_02_2026_05_20/thesis_snapshot_02.pdf` | 30 | v1-preserving v2 candidate with Snapshot 01 framing integrated |

## Preservation Check

| v1 substantive component | Preserved in v2? | Evidence |
| --- | --- | --- |
| Status, label, and non-claims | Yes | Front matter retained and extended. |
| Executive academic summary | Yes | Retained. |
| Research problem and witness discipline | Yes | Chapter 1 retained. |
| Self-contained model frontier | Yes | Chapter 2 retained. |
| Notation, timing, and normalization | Yes | Chapter 3 retained. |
| Household local proofs and worlds | Yes | Chapter 4 retained. |
| Banking incentive/net-worth/entry worlds | Yes | Chapter 5 retained. |
| Real-side block | Yes | Chapter 6 retained. |
| OBC proposition and counterexample | Yes | Chapter 7 retained. |
| Data, measurement, and likelihood readiness | Yes | Chapter 8 retained. |
| Diagnostic Dynare candidate portfolio | Yes | Chapter 9 retained. |
| TFP and state-space readiness | Yes | Chapter 10 retained. |
| Synthesis and next research program | Yes | Chapter 11 retained and followed by new governance chapter. |

## Improvements Over v1

- Adds an explicit thesis statement and contribution map.
- Adds a no-regression dominance rule for future snapshots.
- Adds formal definitions of documented candidate model and claim-status levels.
- Adds a ranked candidate-world portfolio from Snapshot 01.
- Adds a diagnostic carrier proposition that separates diagnostic `.mod` usefulness from
  implementation readiness.
- Adds tool-design requirements and acceptance-test shapes.

## Regression Repair Relative To Snapshot 01

Snapshot 02 fixes the Snapshot 01 problem by using v1 as the base rather than replacing the model
chapters with a shorter conceptual manuscript. The Snapshot 01 thesis statement and candidate-world
standard are now integrated around, not instead of, the substantive BGS chapters.

## Formatting And Presentation Debt

The PDF compiles, but the build log reports overfull/underfull boxes and long identifier/table
formatting debt. This does not block the v2 thesis-candidate label, but a future polish pass should
split long candidate identifiers and improve tables.

## Provisional Label

```text
thesis_snapshot_02_v2_candidate_preserves_v1_and_improves_governance
```

This label is provisional pending Claude review.
