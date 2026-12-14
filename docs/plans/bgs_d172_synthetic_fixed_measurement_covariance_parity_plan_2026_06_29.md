# BGS D172 Synthetic Fixed-Measurement-Covariance Parity Plan

Date: 2026-06-29

## Objective

Test the D171 diagnosis that D170's synthetic pydsge-Dynare likelihood
residual is a likelihood-object mismatch caused by pydsge rebuilding
measurement-error covariance from a constant zero-shock synthetic sample while
Dynare keeps the fixed D139A/Dynare measurement-error standard deviations.

D172 must evaluate the D170 synthetic CSV at the known B16 vector with pydsge
using the fixed D139A/Dynare measurement covariance. It must compare that
likelihood to the bounded Dynare synthetic replay and decide whether the
synthetic known-truth gate is now a same-object parity pass or remains blocked.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does fixing pydsge synthetic measurement covariance to the D139A/Dynare covariance collapse the D170/D171 synthetic likelihood residual to bridge scale? |
| baseline/comparator | D171 residual table, D170 synthetic CSV/mode/mod, D139A real-data bridge residual of about `0.0535` log units. |
| primary pass criterion | Same synthetic CSV and same B16 vector, pydsge fixed-R likelihood vs Dynare implied likelihood residual `abs < 1` log unit. |
| veto diagnostics | Rebuilding pydsge `R` from synthetic data; silently changing Dynare measurement errors; changing source YAML/data/model; calling this posterior recovery or publication-grade validation. |
| explanatory diagnostics | pydsge default-R vs fixed-R likelihoods, Dynare replay objective/prior/likelihood, covariance table, residual classification. |
| nonclaims | No parameter recovery, no posterior/MCMC, no economic effect-size validation, no committee readiness, no final BGS truth. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d172_synthetic_fixed_measurement_covariance_parity_2026_06_29/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D171 identified measurement covariance as the live mismatch; D172 tests only that. |
| proxy promoted | PASS WITH GUARD: a parity pass only unlocks later recovery tests; it does not certify posterior recovery or committee readiness. |
| unfair comparison | PASS: pydsge and Dynare must use identical synthetic CSV, B16 vector, observables, and fixed measurement-error covariance. |
| hidden assumptions | PASS WITH GUARD: the fixed covariance is the D139A/Dynare bridge covariance, not a newly tuned covariance. |
| stale context | PASS: D172 follows D171 and D170. |
| artifact mismatch | PASS: output tables directly answer the residual question. |

Verdict:

```text
D172_PLAN_AUDIT_PASS_FOR_FIXED_R_SYNTHETIC_PARITY_REPAIR
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| D139A/Dynare measurement covariance | D139A `.mod`, D171 covariance ledger | same covariance used in the real-data bridge | covariance copied incorrectly or in wrong observable order | write covariance comparison table | reviewed default |
| D170 zero-shock synthetic CSV | D170 | smallest known-truth object already preserved | constant data cannot support recovery | parity only, no recovery claim | baseline |
| Dynare objective replay | D171/D170/D139A | bounded no-MCMC objective is enough for likelihood accounting | objective includes different constants | compare to D139A bridge-scale residual | reviewed default |

## Execution

1. Copy no source files except package-local inputs.
2. Load B16 pydsge via the D139A setup path.
3. Load D170 synthetic rows `2..187` as the matching Dynare window.
4. Evaluate pydsge at B16 with:
   - default synthetic-data `R` rebuilt from the sample;
   - fixed D139A/Dynare measurement-error `R`.
5. Reuse or rerun the D171 bounded Dynare synthetic replay.
6. Compare likelihood residuals and write a phase result.

## Allowed

- Package-local scripts, tables, `.mod` copies, logs, and reports.
- Bounded pydsge/Dynare objective diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Upstream library edits.
- Posterior/MCMC/recovery runs.
- Committee-ready or final-BGS claims.

## Closure Rule

Close D172 as one of:

```text
D172_SYNTHETIC_FIXED_R_PARITY_PASS_RECOVERY_LADDER_NOMINATED
D172_SYNTHETIC_FIXED_R_PARITY_FAILS_WITH_EXACT_NEXT_NODE
```

The first is still only a parity preflight. It does not by itself satisfy
publication-grade synthetic recovery or committee submission.
