# D242 Phase Result: Active-CBL Full-BGS Five-Object Contract

Date: 2026-06-30

## Verdict

```text
D242_ACTIVE_CBL_FULL_BGS_CONTRACT_BUILT_FINAL_BGS_BLOCKED
```

## Result

D242 turns the active central-bank-liquidity blocker into a source-backed
contract for any future full-BGS candidate. The package records all five CBL
objects, the source/code anchors for those objects, and the current hypothesis
classifications.

The key mathematical result inherited from D131 is that setting
`lamb_cbl = 0` does not remove the implemented CBL incentive effect while
`NU_CBL` remains active. Under the audited calibration, the total implemented
CBL coefficient at `lamb_cbl = 0` is about `1.3149`, and the `lamb_cbl` value
that would zero the total coefficient is about `-1.3007`, outside the
nonnegative gamma-prior support. Therefore active CBL is a model-design and
prior-support problem, not a short runtime problem.

## Artifacts

```text
active_cbl_five_object_contract.md
run/active_cbl_source_code_ledger.tsv
run/active_cbl_hypothesis_nodes.tsv
run/validate_d242_active_cbl_contract.py
run/d242_validation_result.json
```

## Validation

The D242 validator checks that all five CBL objects have anchors, all current
hypotheses have classifications, referenced local source paths exist, and the
contract avoids final-BGS overclaim phrases.

Expected closure is `PASS`. If validation fails, the D242 package must not be
used as a committee-report source.

## Committee-Submission Implication

D242 does not close the final-BGS blocker. It sharpens it. A future
active-CBL/full-BGS candidate must answer the five-object contract before
downstream gates can certify it:

1. pydsge/Dynare same-surface bridge;
2. posterior diagnostics;
3. exact OBC or accepted approximation;
4. structural effect-size validation;
5. independent regeneration;
6. independent synthetic-data or known-truth validation.

Until that happens, the current committee-readable report remains a limited-B16
draft with six blockers open.

## Nonclaims

- No active-CBL repair.
- No final-BGS code.
- No unique corrected BGS model.
- No source YAML/data/model edit.
- No posterior convergence.
- No exact OBC validation.
- No structural QE/CBL effect-size validation.
- No committee-grade independent regeneration.
- No publication-grade synthetic known-truth validation.
- No paper-error accusation.

