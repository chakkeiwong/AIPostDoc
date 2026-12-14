# Phase 66 Subplan: V27 Failure-Regression Audit And Report Repair

Date: 2026-07-08

Status:

```text
DRAFT_PHASE66_V27_FAILURE_REGRESSION_AUDIT_SUBPLAN
```

## Phase Objective

Audit the generated V27 report against the registered failure modes and repair
fixable report-body regressions. This phase exists because creating a failure
register and using it to motivate design is not enough. The report itself must
be checked against the register.

## Entry Conditions

- V27 TeX/PDF/text exist.
- Phase 65 failure register exists.
- The senior PI identified two missing historical failures:
  too-small-document regression and artifact-list regression.

## Required Artifacts

```text
docs/plans/bgs_process_history_full_corpus_phase66_v27_failure_regression_audit_subplan_2026_07_08.md
docs/AIpostdoc/audit_replicate_controller/failure_mode_register.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_regression_audit.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/v27_failure_regression_repair_log.md
docs/AIpostdoc/audit_replicate_controller/bgs_process_history_monograph_2026_07_07/full_corpus_history/phase66_result.md
```

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Does V27 repeat any registered failure mode? |
| Baseline | V27 after Phase 65. |
| Primary criterion | Row-by-row failure-regression audit plus body repair for fixable report-level failures. |
| Veto diagnostics | Audit checks only sidecars; audit omits FM15/FM16; document shrinks to avoid errors; document regresses to artifact lists; pass labels lack evidence. |
| Not concluded | Final memoir completion, product readiness, implemented validators, universal replication, final BGS truth. |

## Skeptical Audit

Verdict:

```text
PASS_ONLY_IF_V27_BODY_IS_PATCHED_FOR_FIXABLE_REGRESSIONS
```

The main risk is another self-congratulatory audit. The audit must be allowed
to fail V27. It must inspect the report body and classify each registered
failure mode. Sidecar existence is not enough.

## Stop Conditions

Valid stops:

- audit covers all registered failure modes and fixable body regressions are
  patched and rebuilt;
- or a non-fixable issue is recorded as a remaining limit with next frontier.

Invalid stops:

- register patched only;
- audit table written without body repair;
- PDF rebuilt without checking the audit rows.
