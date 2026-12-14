# Visible Gated Execution Runbook: Phase 63 V25 Structural Rewrite

Date: 2026-07-08

Status:

```text
DRAFT_VISIBLE_EXECUTION_RUNBOOK
```

## Role Contract

Codex in the current conversation is supervisor and executor.

Claude is a read-only reviewer only. Claude may review the compact plan bundle
and final-result summary, but cannot authorize runtime, public retrieval,
publication, product readiness, final scientific truth, or source/model edits.

This runbook does not launch a detached worker.

## Program

Master program:

```text
docs/plans/bgs_process_history_full_corpus_monograph_master_program_2026_07_07.md
```

Phase subplan:

```text
docs/plans/bgs_process_history_full_corpus_phase63_v25_failure_theory_engineering_design_subplan_2026_07_08.md
```

Review bundle:

```text
docs/reviews/bgs_process_history_v25_structural_rewrite_plan_review_bundle_2026_07_08.md
```

## Phase Index

| Phase | Name | Required result artifact |
| --- | --- | --- |
| 63 | V25 failure theory and engineering design rewrite | `docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase63_result.md` |

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Can V25 repair V24's fragmentation by explaining the BGS background, the agent/harness failure mechanism, and the concrete engineering design? |
| Baseline/comparator | V24 PDF/text/readback checkpoint. |
| Primary pass criterion | V25 PDF builds, text extract exists, readback accepts background-first/failure-theory/design-mechanism improvement, and checks pass. |
| Veto diagnostics | Rename-only delta, slogan design, artifact filler, thin chapter multiplication, stale V24-current identity, product/scientific overclaim, failed build. |
| Explanatory diagnostics | Chapter scan, page/word count, phrase scans, focused tests, validators, readback review. |
| Not concluded | Product readiness, universal replication, public retrieval, runtime execution, automatic derivation, fresh-pilot launch, committee readiness, final BGS truth. |
| Artifacts | V25 TeX/PDF/text, readback, phase result, review bundle. |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Early diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Rewrite locally from V24 | V24 checkpoint | Preserves evidence spine and latest nonclaims. | Inherits stop-go structure. | Heading/readback scan must show new book spine. | Baseline |
| Keep sidecar evidence outside main prose | Prior user critique | Prevents appendix/page filler. | May feel under-cited. | Reference chapter keeps compact provenance. | Reviewed |
| No public retrieval/runtime | Mission control | This phase is document/tool-design writing. | Could miss newer external sources; not needed for process-history rewrite. | Nonclaim scan. | Reviewed |

## Skeptical Plan Audit

Gate status:

```text
PASSED_FOR_LOCAL_REWRITE
```

The plan does not use page count as promotion, does not claim product or
scientific readiness, and requires actual TeX/PDF/readback delta. The main
risk is slogan design; the rewrite must therefore tie each mechanism to an
implementation object, validator, and residual risk.

## Visible State Machine

1. PRECHECK: validate mission control and read V24 checkpoint.
2. PLAN: patch master program, subplan, runbook, and review bundle.
3. REVIEW: run Claude read-only plan review if available and allowed; if
   external-disclosure policy blocks it, record the blocker and use local
   Codex skeptical review.
4. WRITE: produce V25 TeX from V24 plus structural rewrite material.
5. CHECK: build PDF, extract text, run scans, tests, and validators.
6. READBACK: write persona readback and phase result.
7. ADVANCE: update checkpoint/state only if V25 passes with limits.

## Stop Conditions

Stop only if V25 artifacts/checks/readback exist, or a true senior-PI blocker
appears. Do not stop after plan creation, review agreement, a partial chapter
patch, or a PDF build alone.
