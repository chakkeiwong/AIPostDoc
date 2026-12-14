# BGS Process-History Full-Corpus Phase 0--1 Inventory Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

## Phase Objective

Create the evidence spine for the full-corpus BGS process-history monograph:
declare corpus scope, define inventory schema, and generate a first
machine-readable artifact inventory plus summary.

This phase deliberately does not write the final monograph.

## Entry Conditions

- V2 process-history draft exists but is labeled as a substantive draft, not
  full historical absorption.
- Bounded archaeology note exists and states its own limits.
- User has requested execution of the evidence-first monograph goal.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/corpus_scope.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/inventory_schema.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/bgs_artifact_inventory.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/bgs_artifact_inventory_summary.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase0_1_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | What is the tractable file universe for a serious BGS process-history synthesis, and how should it be classified before episode reconstruction? |
| Baseline | Raw counts: about 36k BGS files in main docs/corpus area and about 14k tracked BGS-named files. |
| Primary criterion | A TSV inventory and summary that classify declared corpus roots by path, root, date, D-number/phase, extension, artifact class, size, and canonical-candidate status. |
| Veto diagnostics | Missing major corpus roots; no schema; inventory cannot be parsed; no root/date/class counts; final monograph prose written before episode dossiers. |
| Explanatory diagnostics | Counts by root, extension, D-number, date, artifact class, and canonical-candidate heuristic. |
| Not concluded | Full historical synthesis, accepted episodes, final monograph readiness, BGS scientific truth, or product readiness. |

## Corpus Roots

Initial roots:

```text
docs/FullRealLifeCaseStudy
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28
docs/AIpostdoc/finalBGS
docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07
docs/plans
docs/reviews
```

The `docs/plans` and `docs/reviews` roots will be filtered to BGS/Boehl/QE
path-name matches. The dedicated BGS roots will be included wholesale.

## Required Checks

- Confirm corpus roots exist or record missing roots.
- Generate inventory with a deterministic script stored in the same output
  directory.
- Run a parse check on the TSV.
- Produce counts by root, extension, artifact class, date, and D-number.
- Confirm no final monograph prose was newly written in this phase.

## Forbidden Claims And Actions

- Do not claim the inventory has been read or understood.
- Do not claim accepted episodes.
- Do not edit BGS source model/YAML/data files.
- Do not produce page-count padding.
- Do not call this phase monograph progress beyond evidence-spine progress.

## Handoff Conditions

Proceed to Phase 2 only if:

- required artifacts exist;
- inventory parse check passes;
- summary identifies enough D-number/date/phase structure to cluster episodes.

## Stop Conditions

Stop only if:

- inventory generation fails due to a genuine filesystem or permission blocker;
- a corpus root ambiguity requires PI decision;
- Phase 0--1 artifacts and checks are complete.
