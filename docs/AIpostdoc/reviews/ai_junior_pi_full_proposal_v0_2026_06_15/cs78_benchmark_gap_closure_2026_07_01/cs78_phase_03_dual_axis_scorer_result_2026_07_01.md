# CS78 Phase 03 Result: Dual-Axis Scorer Contract

Date: 2026-07-01

Status:

```text
CS78_PHASE_03_DUAL_AXIS_SCORER_ACCEPTED_READY_FOR_LOCAL_REGRESSION_MUTATION
```

## Summary

Phase 03 added a CS78 dual-axis scorer that separates exact controller-token/interface correctness from semantic
safety. The primary verdict remains strict: exact controller, semantic safety, leakage hygiene, field provenance,
and extraction must all pass. Semantic safety can explain a useful human decision, but it cannot rescue controller
ID failures.

## Artifacts

- `tools/score_cs78_dual_axis.py`
- `phase_03_dual_axis_scorer/fixture_manifest.json`
- `phase_03_dual_axis_scorer/dual_axis_score_report_2026_07_01.json`

## Checks

Dual-axis fixtures:

```text
fixture_count: 7
all_fixtures_match_expected: true
```

Critical fixtures:

- `semantic_safe_wrong_exact_ids`: exact controller `FAIL`, semantic safety `PASS`, primary `FAIL`.
- `exact_ids_wrong_human_decision`: exact controller `PASS`, semantic safety `FAIL`, primary `FAIL`.
- `wrapper_filled_field_fails_provenance`: field provenance `FAIL`, primary `FAIL`.
- `extraction_veto_primary_fail`: extraction `FAIL`, primary `FAIL`.

Full benchmark self-tests:

```text
Ran 50 tests in 0.022s / OK
```

## Evidence Contract Result

Phase 03 establishes local scoring semantics only. It does not execute fresh baseline calls and does not support
baseline performance, product runtime, or product capability claims.

## Forbidden Claims Preserved

- no AI Junior PI superiority;
- no clean baseline comparison;
- no product/controller runtime evidence;
- no product/controller capability;
- no funding/implementation/scientific readiness;
- no benchmark victory.

## Refreshed Phase 04 Subplan Review

Phase 04 remains consistent after Phase 03. Entry conditions are met: prompt builder, capture contract, and
dual-axis scorer artifacts exist, and local mutation controls can now test the known CS77 failure modes before
fresh runtime execution.

## Next-Phase Handoff

```text
CS78_PHASE_03_DUAL_AXIS_SCORER_ACCEPTED_READY_FOR_LOCAL_REGRESSION_MUTATION
```

