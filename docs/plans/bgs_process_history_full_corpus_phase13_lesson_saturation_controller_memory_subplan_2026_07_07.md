# BGS Process-History Phase 13 Lesson Saturation And Controller Memory Subplan

Date: 2026-07-07

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Previous phase close:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase12_result.md
```

## Phase Objective

Test whether the lesson set has saturated after the Phase 11--12 deep evidence
pass, then extract concrete controller-memory requirements for the future
automatic audit-and-replicate tool.

This phase prepares the V5 document. It does not write the V5 document.

## Entry Conditions Inherited From Phase 12

- Phase 11 queue coverage is complete with limits.
- Phase 12 generated one deep delta dossier for every Phase-11-touched macro.
- The current evidence spine is row-level and episode-level, not merely an
  inventory count.

## Required Artifacts

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/deep_lesson_saturation_matrix.tsv
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/controller_requirement_memory_from_deep_forensics.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase13_result.md
```

Optional support artifact:

```text
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/build_phase13_lesson_saturation.py
```

## Required Checks, Tests, And Reviews

- Parse Phase 5 lesson matrix, Phase 11 status rows, contradiction/surprise
  rows, and Phase 12 delta dossiers.
- Produce a saturation row for each lesson ID observed in Phase 11.
- Each lesson must record support macro count, artifact-class diversity,
  contradiction/surprise count, saturation verdict, controller requirement,
  monograph implication, and nonclaim boundary.
- Record new or sharpened lesson candidates when Phase 11 evidence is not well
  captured by the Phase 5 lesson matrix.
- Run coverage check: every lesson ID in Phase 11 status rows appears in the
  saturation matrix.
- Run `git diff --check` on Phase 13 artifacts.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which lessons are saturated, sharpened, weakened, or newly required after the deep forensic pass, and what must the future controller remember? |
| Baseline | Phase 5 lesson matrix and Phase 6 chapter crosswalk. |
| Primary criterion | A lesson saturation matrix and controller-memory note that convert evidence into concrete future tool requirements without claiming product readiness. |
| Veto diagnostics | Lesson list copied without evidence counts; controller requirements are vague slogans; new Phase 11 lessons are ignored; support-only rows become saturation proof; final monograph prose written before Phase 14. |
| Explanatory diagnostics | Macro support count, artifact-class count, contradiction/surprise count, direct evidence examples, and requirement IDs. |
| Not concluded | V5 monograph readiness, product-ready automatic replication, final BGS truth, or universal generality beyond this evidence. |
| Preserving artifacts | Lesson saturation matrix, controller-memory note, Phase 13 result. |

## Forbidden Claims And Actions

- Do not claim a future audit-and-replicate tool already exists.
- Do not claim the lessons are universal laws without further benchmark
  evidence.
- Do not claim final monograph readiness until Phase 14 PDF/readback passes.
- Do not edit BGS model/YAML/data/source files.
- Do not treat support-only rows as lesson-saturation evidence unless paired
  with lesson-bearing rows.

## Handoff Conditions

Phase 13 may hand off to Phase 14 only if:

- every Phase 11 lesson ID appears in the saturation matrix;
- controller requirements are concrete enough to drive tool design;
- the result states which lessons are saturated, sharpened, weak, unique, or
  still under-evidenced;
- V5 writing requirements are named from the saturation outcome.

## Stop Conditions

Stop only if:

- Phase 13 artifacts and checks are complete; or
- the evidence logs are inconsistent enough to block lesson mapping; or
- a senior-PI decision is genuinely required about changing the tool mission or
  monograph target.

Invalid stops:

- a matrix file exists but lacks controller requirements;
- a memory note exists but no saturation evidence is checked;
- one lesson is interesting but the full lesson set is not mapped.

## Skeptical Plan Audit

Verdict:

```text
PHASE13_PLAN_PASS_EVIDENCE_TO_MEMORY_NOT_PRODUCT_CLAIM
```

The main risk is writing generic tool slogans. The repair is to require
evidence counts, example paths, and explicit controller requirements. The
second risk is pretending saturation equals universality. The repair is to
label lessons as saturated within this BGS process-history corpus only.
