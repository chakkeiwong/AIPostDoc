# BGS Process-History Full-Corpus Phase 8 Rendered Readback Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase:

```text
PHASE7_COMPLETE_V3_DRAFT_BUILT_READY_FOR_PHASE8_RENDERED_READBACK
```

Lane milestone:

```text
arc_milestone_01_bgs_backtest_specification
```

## Phase Objective

Read the rendered V3 PDF text as multiple reasonable personas, identify
reader-facing gaps, patch concrete fixable issues, and write an honest
close record. This phase decides whether V3 is a current accepted draft,
requires immediate repair, or needs a follow-on expansion phase.

## Entry Conditions

- V3 TeX exists.
- V3 PDF builds.
- V3 text extract exists.
- Phase 7 result records build and structure checks.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/rendered_readback_review.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/reader_persona_gap_map.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/final_repair_log.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase8_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can a senior PI, first-year PhD student, future tool developer, and skeptical reviewer retell the V3 BGS process-history story without repo history? |
| Baseline | V3 rendered PDF text, not TeX source comments and not Phase 4-6 sidecars. |
| Primary criterion | The readback identifies concrete persona-specific comprehension status, patches immediate fixable reader issues, and states whether remaining gaps require a follow-on expansion phase. |
| Veto diagnostics | Declaring final monograph readiness because PDF builds; ignoring the 34-page compactness gap; failing to distinguish quick repair from deeper expansion; treating sidecar evidence as visible to PDF readers; skipping persona readback. |
| Explanatory diagnostics | PDF page count, text line count, persona gap list, repair log, remaining expansion agenda. |
| Not concluded | Final 100--200 page memoir, final BGS truth, exact replication, product readiness, or universal audit-replicate capability. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure Mode | Early Diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Use text extract for readback | Phase 7 artifact | The user reads PDF content; text extract is a practical rendered proxy. | Layout or visual problems could be missed. | Also check PDF build metadata and log; note that visual page inspection remains possible later. | reviewed default |
| Four personas | Master program Phase 8 | Captures senior-PI, learner, tool-builder, and skeptical-reader needs. | Personas could become generic praise. | Each persona must state retellability and concrete gaps. | reviewed default |
| Patch only concrete quick fixes | Phase 8 objective | Avoids unfocused expansion while still improving visible issues. | May leave the document short. | Phase 8 result must name deeper expansion if needed. | reviewed default |
| Treat 34 pages as a compact draft, not final memoir | Phase 7 result and user standard | Avoids pretending compact success equals 100--200 page final. | Could understate the value of V3. | Verdict separates current accepted draft from final expansion target. | reviewed default |

## Skeptical Plan Audit

Verdict:

```text
PHASE8_PLAN_PASS_WITH_COMPACT_DRAFT_NONFINAL_BOUNDARY
```

The main risk is PDF-build blindness. The repair is persona readback from the
text extract and an explicit compactness gap.

The second risk is endless expansion without decision. The repair is to patch
quick concrete issues and record a structured expansion agenda for the next
phase if the 100--200 page memoir remains desired.

The third risk is relying on sidecars. The repair is to assess only what a
PDF reader can understand without opening the corpus.

## Required Checks And Reviews

- Confirm V3 PDF and text extract exist.
- Confirm page count and line count.
- Read the text extract enough to judge each persona.
- Write persona gap map.
- Patch concrete quick fixes if any are found.
- Rebuild PDF and refresh text extract if TeX changes.
- Write final repair log and Phase 8 result.

## Forbidden Claims And Actions

- Do not claim final 100--200 page memoir readiness.
- Do not claim final BGS truth, exact replication, product readiness, or
  universal audit-replicate capability.
- Do not add raw artifact inventory, witness plates, or page-count padding.
- Do not edit BGS source model, YAML, data, or final scientific report files.

## Handoff Conditions

Close Phase 8 only after:

- rendered readback review exists;
- persona gap map exists;
- final repair log exists;
- Phase 8 result states accepted-draft or follow-on expansion status.

## Stop Conditions

Valid stops:

- Phase 8 artifacts exist and remaining gaps are named;
- a TeX repair blocker appears after focused attempts;
- a PI decision is required about whether to pursue a 100--200 page expansion.

Invalid stops:

- PDF exists but has not been read;
- one persona passes;
- compactness gap is ignored;
- sidecar evidence is treated as visible to the reader.
