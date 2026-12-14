# Isolated Runtime Copy Diff

Date: 2026-06-13

## Source

Parser-accepted source copy:

```text
../bgs_parser_preprocessor_entry_2026_06_13/run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

Initial isolated runtime copy:

```text
run/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_resid_only.mod
```

Short-name runtime copy used after attempt 01 filename blocker:

```text
run/bgs_resid.mod
```

The long and short runtime copies are byte-identical:

```text
553f27c302772277b5617107fa4c2744534b065688d1367791c0a62f9a5b9cf4
```

## Allowed Diff Summary

The runtime copy differs from the parser-accepted source only by:

- header comments changing `NOT_AUTHORIZED_TO_RUN` / `RUNTIME_NO_RUN_BOUNDARY` into residual-only
  authorization labels;
- forbidden-command comments updated to preserve `NO_STEADY`, `NO_CHECK`, `NO_SOLVER_RUN`,
  `NO_SIMULATION`, `NO_LIKELIHOOD_OR_POSTERIOR`, `NO_MCMC_OR_HMC`, `NO_EMPIRICAL_CODE`, and
  `NO_BGS_CORRECTNESS_CLAIM`;
- explicit zero `initval` assignments for all 75 endogenous variables and all 11 exogenous
  innovations;
- one active diagnostic command:

```text
resid(1);
```

## Forbidden Diff Status

| forbidden change | status |
| --- | --- |
| equation edits | none |
| parameter edits | none |
| YAML edits | none |
| branch-choice edits | none |
| source-row edits | none |
| `steady` | absent |
| `check` | absent |
| `stoch_simul` | absent |
| simulation/solver/estimation/likelihood/posterior/MCMC/HMC | absent |

## Diff Verdict

```text
ISOLATED_RUNTIME_COPY_DIFF_ALLOWED_RESIDUAL_ONLY_PACKAGING_DELTA
```
