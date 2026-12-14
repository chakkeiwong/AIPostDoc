# D244 Phase Result: Active-CBL Shadow-Omission And Total-Coefficient Model Design

Date: 2026-06-30

## Verdict

```text
D244_ACTIVE_CBL_MODEL_DESIGN_DECISION_PACKAGE_BUILT_NO_RUNTIME_YET
```

## Result

D244 inspects the source tension between the paper's CBL shadow-omission note
and the YAML `NU_CBL` recursion. The strongest next model-design candidate is
a paper-shadow-omission branch: treat the CBL shadow value as omitted from
later equilibrium dynamics, so the direct incentive effect is governed by
`lambda_CBL` rather than by `lambda_CBL + NU_CBL`. This is a direct-incentive
interpretation; it does not by itself remove the lagged CBL cashflow, CBL
state, or CBL observable.

This is not a runtime nomination yet. It needs a separate package-local
YAML/Dynare delta plan and same-surface bridge plan. The no-CBL branch remains
runtime-nominated only as robustness. Total-coefficient and boundary-aware
branches remain model-design lanes pending prior/equivalence contracts.

Claude read-only review returned `PASS_WITH_LIMITS`. The limit is material:
the move from the paper's shadow-omission note to "`NU_CBL` should be
non-propagating in equilibrium dynamics" is still an interpretive source
inference, not a finished equation-level proof against the YAML
`(lamb_cbl+NU_CBL)*cbl` implementation. Therefore D244 ranks
paper-shadow-omission as the best next design hypothesis, not as a proven
repair.

## Artifacts

```text
active_cbl_shadow_omission_derivation_note.md
run/source_tension_anchors.tsv
run/candidate_decision_table.tsv
run/validate_d244_model_design.py
run/d244_validation_result.json
reviews/claude_d244_active_cbl_review.md
```

## Validation

The validator checks required paper/YAML anchors, five candidate rows, required
candidate fields, source-path existence, required derivation-note phrases, and
overclaim phrases.

## Nonclaims

- No active-CBL repair.
- No final-BGS code.
- No source YAML/data/model edit.
- No runtime started.
- No posterior validity.
- No paper-error accusation.
