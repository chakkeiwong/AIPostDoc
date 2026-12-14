# BGS Process-History Phase 37 Subplan: V11 Reader-Facing Rewrite

Date: 2026-07-08

Parent master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Lane milestones:

```text
arc_milestone_01_bgs_backtest_specification
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Write and compile a V11 process-history/tool-design monograph draft that uses
the Phase 36 architecture as a real reader-facing document: shorter themed
process-history chapters first, followed by tool-design chapters. The draft
must explain the BGS process as a story and then translate the lessons into
controller requirements.

## Entry Conditions

- Phase 36 repaired the generated report architecture.
- Episode dossiers, deep dossiers, lesson synthesis, and V10 exist as evidence
  sources.
- Public retrieval, model runtime, posterior sampling, and publication actions
  remain unauthorized.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase37_v11_reader_facing_rewrite_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v11.tex
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v11.pdf
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v11_pdf_text.txt
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v11_rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase37_result.md
```

## Required Checks

```text
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v11.tex
pdftotext bgs_replication_bumpy_ride_monograph_v11.pdf bgs_replication_bumpy_ride_monograph_v11_pdf_text.txt
rg -n "chapter_0|D447|B16|package-local|governance artifact|page-count appendix" bgs_replication_bumpy_ride_monograph_v11_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the process-history monograph be rewritten as a human-readable themed history followed by tool-design chapters? |
| Baseline | V10 monograph plus Phase 36 scaffold architecture. |
| Primary pass criterion | V11 PDF builds and contains reader-facing prose in the required chapter order, without raw artifact appendix padding or machine-ID chapter headings. |
| Veto diagnostics | TeX build fails; chapters remain mostly scaffold/TODO text; raw inventories become main-text filler; internal labels substitute for explanation; tool-design chapters do not state concrete requirements; overclaims appear. |
| Explanatory diagnostics | PDF text readback, targeted string scan, mission-control validators. |
| Not concluded | Final process-history monograph, product readiness, universal audit-replicate ability, fresh-pilot success, exact BGS replication, final BGS truth, or committee submission readiness. |

## Forbidden Claims And Actions

- Do not browse, fetch, download, or run public-source retrieval.
- Do not run Dynare, pydsge, MCMC, posterior, or model diagnostics.
- Do not edit source model/YAML/data files.
- Do not claim V11 is final.
- Do not claim product readiness, universal replication, exact BGS truth, or
  committee submission readiness.

## Handoff Conditions

The phase may hand off when:

- V11 TeX, PDF, and text extract exist;
- the readback confirms the requested chapter architecture;
- obvious machine-label language is either absent or explained in ordinary
  prose;
- focused local checks and mission-control validations pass;
- phase result records nonclaims and next frontier.

## Skeptical Plan Audit

Verdict:

```text
PHASE37_PLAN_AUDIT_PASS_READER_FACING_REWRITE_REQUIRED
```

The risk is producing another artifact shell. The phase avoids that by making
the compiled PDF and text readback the promotion surface, not the existence of
a TeX file. Raw file inventories and governance records remain sidecars.
