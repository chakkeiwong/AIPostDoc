# BGS Process-History Final Memoir Episode Dossier Expansion Subplan

Date: 2026-07-09

Parent plan:

```text
docs/plans/bgs_process_history_v29_failure_recovery_master_plan_2026_07_09.md
```

## Phase Objective

Execute the next progress-bearing block toward the final BGS process-history
and tool-design memoir: expand the required episode dossiers, build
traceability matrices, write a substantive monograph candidate, compile the
PDF, and run anti-regression/readback checks.

This phase must not stop after dossier writing, source drafting, or PDF build
alone. It closes only with a candidate document plus gate result and gap report,
or with a true blocker.

## Entry Conditions

The following artifacts exist:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v29_failed_final_memoir_baseline_2026_07_09.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_anti_regression_gate_2026_07_09.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_ledger_seed_2026_07_09.md
```

## Required Artifacts

Episode dossiers:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E01_v29_target_class_failure.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E02_actual_reader_veto_no_humans_understand.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E03_governance_existed_but_did_not_bind.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E04_pydsge_runtime_archaeology_data_yaml_environment.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E05_appendix_i_l_best_available_reconstruction.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E06_dynare_bridge_same_surface_claim_ladder.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E07_obc_exactness_vs_accepted_approximation.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E08_final_report_assembly_to_D447.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E09_trial1_candidate_tree_to_source_led_tree.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_episode_dossiers_2026_07_09/E10_goal_and_runbook_stop_failure.md
```

Traceability and candidate package:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_chapter_to_episode_traceability_2026_07_09.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_memoir_design_recommendation_traceability_2026_07_09.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v30.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v30.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v30_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v30_anti_regression_gate_result.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v30_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v30_phase_result.md
```

## Required Checks

1. Each dossier must include: background, chronology, artifacts inspected, user
   critique, failure mechanism, repair, lesson, design implication, falsifier.
2. Every major v30 chapter must map to at least one dossier row.
3. Every major design recommendation must map to an episode, mechanism,
   validator input, and kill test.
4. Run `latexmk -pdf` on v30.
5. Run `pdftotext` on v30.
6. Run word/page checks.
7. Run text scans for BGS background, pydsge, Dynare, OBC, Appendix I--L,
   D447, target-class failure, reader veto, governance failed to bind,
   invalid stop, and kill tests.
8. Run anti-regression checklist and rendered readback.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can we produce a substantive candidate document that repairs the v29 failure by grounding the memoir in concrete episodes and design mechanisms? |
| Baseline | v29 failed-baseline record and v29 PDF/text. |
| Primary pass criterion | v30 candidate exists, builds, has expanded episode-backed narrative, and passes anti-regression/readback checks or records exact remaining failures. |
| Veto diagnostics | Missing dossiers; traceability gaps; design slogans; no PDF; PDF before source gates; artifact-list regression; short-doc regression; no why-controls-failed chapter; rendered reader veto. |
| Explanatory diagnostics | Page count, word count, chapter count, dossier count, build warnings. |
| Not concluded | Product readiness, universal audit-replicate capability, final BGS truth, or final memoir acceptance unless all gates pass. |

## Skeptical Plan Audit

Wrong baseline: continuing from v29 can preserve the shallow structure. Repair:
v30 may reuse only selected phrases; it must be organized around the ten
expanded dossiers and traceability matrices.

Proxy metric: page count can mislead. Repair: no acceptance from page count
alone; gate result must name reader-facing deltas.

Artifact-list risk: episode dossiers could become path lists. Repair: each
dossier requires prose chronology and failure mechanism.

Design-slogan risk: recommendations can sound good without implementation.
Repair: design traceability requires mechanism, validator input, and kill test.

Early-stop risk: stopping after dossiers or source draft would repeat the
failure. Repair: phase close requires PDF candidate and gate report unless a
true blocker occurs.

Audit verdict:

```text
SUBPLAN_ACCEPTED_FOR_EXECUTION_TO_CANDIDATE_PDF_OR_TRUE_BLOCKER
```

## Forbidden Claims

- Do not claim v30 is final unless all gates pass.
- Do not claim all 37k artifacts were read.
- Do not claim product readiness.
- Do not claim final BGS truth or committee acceptance.
- Do not count a PDF build as progress without episode/design traceability.

## Exact Next-Phase Handoff Conditions

If v30 passes with limits, the next phase is a deeper longform expansion and
style/readability repair pass. If v30 fails gates, the next phase is targeted
repair of the failed gates. If a true blocker appears, write a blocker packet
with exact missing evidence and safe next nodes.

## Stop Conditions

Stop only if:

1. v30 PDF, text extract, gate result, readback, and phase result exist; or
2. a true blocker prevents candidate production; or
3. permission/tool failure prevents writing or compiling and no safe local
   workaround exists.
