# Snapshot 04 Execution Plan

Date: 2026-05-21

## Objective-Output Contract

```text
output_kind: thesis_body_delta
concrete_output: thesis_snapshot_04.tex and compiled PDF with materially improved
  reader-facing thesis chapters.
intended_user_or_reader: macro-finance reader with no pilot history.
prior_state_to_improve_or_supersede:
  - docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.tex
  - docs/AIpostdoc/thesis_snapshots/thesis_snapshot_03_2026_05_20/thesis_snapshot_03.tex
required_delta: full explanatory chapter synthesis with narrative, derivations,
  equations, propositions, and scholarly negative/partial results.
fake_progress_modes:
  - artifact production without thesis authorship
  - valid tick or operation counts as progress
  - compiled PDF as progress
  - Claude acceptance under weak target class as progress
  - material body delta without better reader understanding
  - preserving v1 plus framing
  - integration table without chapter synthesis
  - blocker summaries without scholarly argument
validation_review_target: substantial_thesis_chapter_improvement_review
```

Decision Kernel validation:

- status: `accepted`
- selected action: `A1`
- validation record:
  `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_04_2026_05_21/objective_output_contract_validation.json`

## Candidate Action Tree

### A1: Write a New Substantial Snapshot 04 Monograph Draft

Action type: `thesis_writing`

Expected output kind: `thesis_body_delta`

Issues and solutions:

- Issue: the rewrite may become a prettier Snapshot 03.
  - Solution: rewrite chapters around reader-facing arguments, not around packets.
  - Solution: compare each chapter against v1 and Snapshot 03.
- Issue: the draft may overclaim while trying to sound more thesis-like.
  - Solution: keep claim-status labels and forbidden claims.
  - Solution: frame blockers as scholarly negative/partial results.

### A2: Add More Integration Appendices And Matrices

Action type: `audit_scaffolding`

Expected output kind: `audit_files`

Pruned because Snapshot 03 already showed that integration matrices are helpful
but insufficient when the thesis chapters themselves remain thin.

### A3: Run More Research Or Node Exploration

Action type: `research_run`

Expected output kind: `research_packets`

Pruned because the active blocker is manuscript authorship, not lack of more
research packets. The existing corpus already contains enough material to write
better chapters.

## Branch Scores

| Action | contract_satisfaction | goal_alignment | substance_gain | false_success_risk | reversibility | information_gain | supervisor_babysitting_risk | Rationale |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| A1 | 5 | 5 | 5 | 2 | 4 | 4 | 2 | Directly satisfies the thesis-body-delta contract by writing expanded reader-facing chapters. |
| A2 | 1 | 2 | 1 | 5 | 5 | 1 | 5 | Repeats the matrix/scaffolding failure. |
| A3 | 2 | 3 | 3 | 5 | 3 | 4 | 5 | May produce new facts but avoids integrating existing research into the thesis. |

Selected action: `A1`

Selected-action contract evaluation: A1 satisfies `thesis_body_delta` by
producing a rewritten and expanded `thesis_snapshot_04.tex` and PDF with
monograph chapters. A2 and A3 are false-progress risks under the current
objective.

## Chapter Authorship Targets

Snapshot 04 will improve actual thesis chapters:

1. Rewritten introduction: explain the BGS problem as a self-contained
   macro-finance research-salvage monograph problem.
2. Stronger model-frontier chapter: teach candidate-world reasoning through the
   QE/intermediary mechanism.
3. Expanded banking chapter: present C.71/C.75/C.76/C.77 as a coherent local
   banking mechanism with equations and scholarly negative results.
4. Expanded household chapter: tie C.52, C.55/C.56, C.57, SDF, and labor-scale
   blockers into a household component portfolio.
5. Stronger real-side chapter: present C.58/C.67/C.68 as candidate coefficient
   worlds with proof/blocker ladder.
6. Data/OBC/likelihood chapter: explain why data loading, OBC source syntax,
   covariance rows, and likelihood readiness are distinct.
7. Dynare diagnostic chapter: turn branch/badge evidence into a bounded
   diagnostic atlas.
8. Tool-design chapter: tie MCP/tool requirements to exact thesis blockers.

## Source Artifacts To Synthesize

- `docs/FullRealLifeCaseStudy/03_research_dossiers/banking_c71_c75_c76_c77/proposition_packet.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/banking_c71_c75_c76_c77/derivation_report.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/household_c52_c57/proposition_packet.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/household_c52_c57/derivation_report.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/policy_qe_obc_c80/proposition_packet.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/measurement_data_likelihood/proposition_packet.md`
- `docs/FullRealLifeCaseStudy/03_research_dossiers/real_side_c58_c68/derivation_report.md`
- `docs/FullRealLifeCaseStudy/05_candidate_mods/mod_candidate_portfolio.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_259_model_atlas_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_260_banking_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_261_household_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_262_real_side_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_263_data_obc_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_264_tool_design_chapter_package.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_265_mod_badge_promotion_matrix.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_269_propositions_index.md`
- `docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_295_mcp_tool_gap_acceptance_tests.md`

## Fake-Progress Vetoes

Snapshot 04 must be rejected if it is mostly:

- governance prose;
- artifact counts;
- integration tables without chapter argument;
- cautious packet summaries;
- PDF compilation;
- Claude acceptance without substantial chapter comparison;
- page count without reader-facing improvement.

## Claude Review Prompt Shape

Target class: `substantial_thesis_chapter_improvement_review`.

Claude must inspect the actual `.tex`, `.pdf`, and audits. It must answer
whether Snapshot 04 is substantially better than v1 and Snapshot 03 for a
macro-finance reader with no pilot history. It must reject marginal improvement,
scaffolding, weak target-class acceptance, and blocker summaries that are not
converted into scholarly argument.
