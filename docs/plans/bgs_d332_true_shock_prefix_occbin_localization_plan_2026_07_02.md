# BGS D332 True Shock-Prefix OccBin Localization Plan

Date: 2026-07-02

## Phase Objective

Repair D331's prefix-ladder diagnostic error by truncating the Dynare
`M_.surprise_shocks` sequence itself, not merely `options_.occbin.simul.periods`.
D332 must localize whether the same-parameter active-lambda Dynare OccBin
failure is present for the first D286 shock, or arises only after a longer
prefix of the D286 shock path.

This phase is package-local and diagnostic only.

## Entry Conditions

- D330 patched all 66 pydsge active-lambda primitives into the Dynare adapter.
- D331 pre-solver audit found zero material primitive and derived-constant
  mismatches.
- D331 prefix ladder is posthoc invalid for prefix localization because it did
  not truncate `M_.surprise_shocks`.

## Evidence Contract

Question: After truncating the actual Dynare surprise-shock rows to prefixes of
the D286 residual path, which prefixes converge or fail under Dynare/OccBin on
the active-lambda same-parameter surface?

Baseline/comparator:

- D330 generated same-parameter driver scripts;
- zero-init and lag-aware nonzero-init branches;
- D331 correction note.

Primary criteria:

- for each tested horizon, remove all `M_.surprise_shocks` rows with
  `periods > horizon`;
- set both `options_.occbin.simul.periods` and `check_ahead_periods`
  consistently with the horizon;
- write an audit table proving retained shock-row counts and maximum retained
  period for each branch/horizon;
- run a bounded ladder for horizons 1, 2, 4, 8, 16, 32, 64, 96, 128, and 185
  for zero-init and lag-aware branches;
- classify first failing true shock-prefix and last passing true shock-prefix.

Veto diagnostics:

- prefix driver still contains retained shock periods beyond the requested
  horizon;
- prefix driver contains zero shock rows when the D286 prefix has nonzero
  shocks;
- branch run cannot be attributed to a package-local D332 output directory;
- a result claims prefix localization while the shock audit failed.

Explanatory diagnostics:

- shock-retention audit table;
- prefix ladder run summary;
- prefix boundary summary;
- per-branch first fail/last pass classification;
- phase result and senior-PI readout.

Nonclaims:

- no final BGS replication;
- no exact OBC validation;
- no published-paper error accusation;
- no posterior/convergence claim;
- no structural QE/CBL effect-size validation;
- no proof that pydsge and Dynare implement identical OBC algorithms.

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: uses D330 same-parameter driver, not stale D319 artifacts. |
| proxy promotion | PASS: prefix convergence is diagnostic only, not final replication. |
| hidden assumption | PASS: retained shock-row counts and max retained period are audited per generated driver. |
| stale context | PASS: D332 directly repairs the D331 posthoc correction. |
| unfair comparison | PASS: zero and lag-aware branches are kept separate. |
| artifact irrelevance | PASS: truncating `M_.surprise_shocks` is exactly the missing evidence. |
| stop condition | PASS: close as shock-prefix localized, first-shock failure, full-path reopened, or truncation-audit blocked. |

Audit verdict:

```text
D332_PLAN_AUDIT_PASS_TRUE_SHOCK_PREFIX_LOCALIZATION
```

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D330 generated driver | D330 | proven primitive patch and preprocessor success | OccBin full path fails | true-prefix ladder | baseline |
| horizons 1..185 ladder | D331 attempted ladder | bounded localization across short to full paths | may miss exact boundary between coarse points | follow-up binary refinement if needed | diagnostic baseline |
| zero and lag-aware branches | D319/D330 | separates shock-path from nonzero-init mapping effect | exact-name omitted in first pass | nonclaim; add if branch split matters | hypothesis |
| row removal by `periods > horizon` | Dynare generated driver structure | directly controls `opts_simul_.SHOCKS` length | regex misses multi-line form | retained-row audit veto | reviewed default |

## Command

```bash
/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d332_true_shock_prefix_occbin_localization_2026_07_02/run/d332_true_shock_prefix_occbin_localization.py
```

## Stop Conditions

- Stop if generated prefix drivers cannot prove shock truncation.
- Stop if no package-local branch can be run.
- Close with exact next action; do not claim final project completion.
