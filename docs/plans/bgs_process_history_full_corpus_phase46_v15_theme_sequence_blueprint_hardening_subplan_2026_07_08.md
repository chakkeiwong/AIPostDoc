# Phase 46 Subplan: V15 Theme Sequence And Report-Blueprint Hardening

Date: 2026-07-08

Parent program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Milestones:

```text
arc_milestone_01_bgs_backtest_specification
arc_milestone_05_fresh_small_paper_pilot
```

## Phase Objective

Continue the BGS process-history/tool-design work by producing V15 of the
monograph and hardening the audit-replicate report blueprint. V15 must split
the process history into shorter themed chapters with one reader-facing job
each, then give the future tool-design material explicit chapters for the
state machine, foundation builder, candidate tree, runtime rungs, same-object
bridges, report generation, protected actions, and pilot launch.

The controller must also remember this architecture through executable local
surfaces:

- `human_report_blueprint.json` must carry required process-history and
  tool-design theme sequences;
- report evidence contracts must require `same_object_bridges.jsonl`;
- the traceability surface must point to the current V15 design source;
- tests must fail if those obligations are removed.

## Entry Conditions

- Phase 45 same-object bridge surface is implemented and locally tested.
- V14 TeX/PDF/text/readback exist.
- Public retrieval, pydsge runtime, Dynare runtime, broad MCMC, and source
  model/data/YAML edits are not authorized for this phase.
- The lane validator accepts the current mission-control state before edits.

## Required Artifacts

- `src/dynaremcp/audit_replicate.py` patched with report-blueprint theme
  sequence and same-object bridge evidence requirements.
- `tests/test_audit_replicate_cli.py` patched with positive and negative
  coverage for the new report-blueprint obligations.
- `docs/AIpostdoc/audit_replicate_controller/tool_design_requirement_traceability_matrix_2026_07_08.md`
  and `.json` refreshed after code changes.
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v15.tex`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v15.pdf`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/bgs_replication_bumpy_ride_monograph_v15_pdf_text.txt`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v15_rendered_readback_review.md`
- `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase46_result.md`
- `docs/AIpostdoc/audit_replicate_controller/state.json` updated to record
  Phase 45 close and Phase 46 close/frontier.

## Required Checks

```text
python3 -m py_compile src/dynaremcp/audit_replicate.py src/dynaremcp/cli.py
python3 -m pytest tests/test_audit_replicate_cli.py
latexmk -pdf -interaction=nonstopmode -halt-on-error bgs_replication_bumpy_ride_monograph_v15.tex
pdftotext bgs_replication_bumpy_ride_monograph_v15.pdf bgs_replication_bumpy_ride_monograph_v15_pdf_text.txt
pdfinfo bgs_replication_bumpy_ride_monograph_v15.pdf
wc -w bgs_replication_bumpy_ride_monograph_v15_pdf_text.txt
rg "This V14|V14 draft|current V14|This V13|V13 draft|current V13|TODO|PLACEHOLDER|package-local copies for|page-count appendix|artifact wall" bgs_replication_bumpy_ride_monograph_v15.tex bgs_replication_bumpy_ride_monograph_v15_pdf_text.txt
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
python3 docs/AIpostdoc/validate_mission_control.py
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can the process-history/tool-design document and controller report contract be made more theme-driven and less artifact-driven, while preserving same-object bridge discipline as an executable requirement? |
| Baseline | V14 builds and is readable, but its traceability prose is stale after Phase 45 and its controller report blueprint does not yet require explicit theme sequences or same-object bridge evidence. |
| Primary pass criterion | V15 builds with a clear themed process-history and tool-design sequence; report blueprint tests pass and enforce theme sequences plus `same_object_bridges.jsonl`; traceability points to V15; readback confirms the document is a reader-facing improvement rather than a ledger dump. |
| Veto diagnostics | Only version labels change; process chapters remain overloaded; Part II collapses runtime rungs and same-object bridges into one vague topic; raw ledgers or appendix padding appear; tests do not enforce the new requirements; PDF build fails; nonclaims weaken. |
| Explanatory diagnostics | Page count, word count, chapter list, stale-label scan, focused test count, validator status. |
| Not concluded | Final BGS scientific truth, exact full-paper replication, fresh-pilot launch, public retrieval, pydsge/Dynare runtime, product readiness, universal paper replication. |
| Preserved artifact | V15 TeX/PDF/text/readback, refreshed traceability, tests, and Phase 46 result. |

## Skeptical Plan Audit

- Wrong baseline risk: treating V14 as unreadable and rewriting from scratch.
  Mitigation: preserve V14 body and make targeted V15 changes.
- Proxy metric risk: page count or chapter count could masquerade as reader
  improvement. Mitigation: require readback focused on chapter jobs and
  stale-contract repair.
- Artifact-not-answering-question risk: only compiling a PDF would not change
  future controller behavior. Mitigation: patch and test the report blueprint
  contract.
- Hidden assumption risk: same-object bridge records could be treated as
  computed parity. Mitigation: the evidence contract and validator preserve
  `local_same_object_bridge_record_not_parity_execution`.
- Authorization risk: this phase might drift into fresh runtime or public
  retrieval. Mitigation: forbid those actions explicitly.

Audit verdict:

```text
PASS_LOCAL_V15_AND_BLUEPRINT_HARDENING_ONLY
```

## Forbidden Claims And Actions

- Do not fetch public sources.
- Do not run pydsge, Dynare, posterior, broad MCMC, or fresh pilot runtime.
- Do not edit source model/data/YAML files.
- Do not claim product readiness, final BGS truth, exact full-paper
  replication, or universal paper-replication capability.
- Do not use raw inventories, ledgers, or appendix filler as report substance.

## Exact Next-Phase Handoff Conditions

The next phase may begin only after:

- focused tests pass;
- mission-control validators accept;
- V15 PDF and text extract exist;
- readback records the reader-facing delta and nonclaims;
- state records Phase 46 close and a concrete next frontier.

## Stop Conditions

Stop only if V15 and the controller contract pass the required checks, or if a
local blocker appears that cannot be repaired without crossing a forbidden
runtime/retrieval/source-edit boundary.
