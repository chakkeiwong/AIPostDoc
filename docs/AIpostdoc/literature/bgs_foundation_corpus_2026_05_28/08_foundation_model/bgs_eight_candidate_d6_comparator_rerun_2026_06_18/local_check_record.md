# Local Check Record: D6 Eight-Candidate Comparator Rerun

Date: 2026-06-18

| check | status | evidence |
| --- | --- | --- |
| D6 plan exists | PASS | `docs/plans/bgs_eight_candidate_d6_comparator_rerun_plan_2026_06_18.md` |
| master row exists | PASS | `0.859CN` in `docs/plans/ai_postdoc_master_program_2026-05-25.md` |
| candidate count | PASS | eight `cand_l64*.mod` files copied |
| candidate hashes | PASS | hashes match prior candidate-generation manifest |
| active allowed commands | PASS | every candidate contains `resid(1); steady; check; model_diagnostics;` |
| forbidden command scan | PASS | no active simulation, estimation, OBC, forecast, ramsey, or osr commands |
| parser prechecks | PASS | all eight parser prechecks exit 0 |
| accepted Dynare diagnostics | PASS WITH ONE CLEAN RETRY | seven direct exits 0; `cand_l64a_l68a_eq8a` initial exit 139 then clean retry exit 0 |
| parser postrun preservation | PASS | all accepted runs have parser postrun JSON; total JSON artifacts include failed initial plus clean retry |
| residual summaries | PASS | all accepted runs have 75 printed tagged residual rows, all zero |
| check/rank condition | PASS | all accepted runs report 12 unstable eigenvalues for 12 forward-looking variables and verified rank condition |
| model diagnostics | PASS | all accepted runs report no obvious problems |
| L64-C boundary | PASS | carried as source boundary, not fake-authored |
| non-claims preserved | PASS | close/result records deny branch truth and BGS correctness |

## Warning Classification

Known environment warnings remain nonfatal in accepted runs:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception& while preparing to exit
```

The initial `cand_l64a_l68a_eq8a` exit 139 is recorded as a packaging/cache/timestamp crash because
it occurred with repeated generated-file timestamp warnings and the same `.mod` hash passed once in
a clean retry directory.

