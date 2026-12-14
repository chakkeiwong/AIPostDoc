# Frontier Seed: Overnight Chapter MCTS 2026-05-18

Seed source:

- previous frontier snapshot:
  `docs/FullRealLifeCaseStudy/09_review_loops/overnight_mcts_2026_05_18/frontier_snapshot_after_run.md`;
- existing dossier index:
  `docs/FullRealLifeCaseStudy/03_research_dossiers/dossier_index.md`;
- candidate `.mod` portfolio:
  `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md`;
- Trial-2 chapter candidates under
  `docs/FullRealLifeCaseStudy/09_review_loops/phase10a_trial2_*`.

## Initial Chapter Readiness

| Chapter area | Before status | Main reason | First selected child |
| --- | --- | --- | --- |
| Dynare diagnostic portfolio | `admitted_full_chapter_input_but_needs_badge_schema` | dossier is admitted, but post-overnight governance requires explicit badge table and chapter-readiness backprop | `CH-DYN-01` |
| Measurement/data/likelihood | `partial_blocked` | final CSV and YAML subset admitted; raw parity, covariance, state order blocked | `CH-DATA-01` |
| TFP/readiness contract | `candidate_contract_only` | production readiness blocked, but contract-only chapter can teach the gate ladder | `CH-TFP-01` |
| Banking mechanism | `partial_blocked` | C.75 and C.77 worlds sharpened; settlement/source-runtime children remain | `CH-BANK-01` |
| Real side | `partial_blocked` | identities admitted; investment and Calvo coefficients remain proof debt | `CH-REAL-01` |
| Household block | `partial_blocked` | C.57 non-equivalence and C.55-C.56 local route admitted; full household FOC blocked | `CH-HH-01` |
| OBC/lower bound | `partial_blocked_runtime` | max/complementarity mathematics admitted; runtime validation blocked | `CH-OBC-01` |
| Tool-design lessons | `partial_blocked_schema` | lessons exist but need executable owner/schema/test records | `CH-TOOL-01` |

## Non-Claims At Run Start

- No corrected BGS model.
- No definitive paper typo or code bug.
- No implementation-ready `.mod`.
- No steady-state/determinacy readiness.
- No OBC runtime validation.
- No raw-source data parity.
- No production likelihood/filter or TFP readiness.
