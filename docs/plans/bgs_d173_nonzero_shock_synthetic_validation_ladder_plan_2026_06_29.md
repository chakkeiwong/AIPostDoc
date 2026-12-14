# BGS D173 Nonzero-Shock Synthetic Validation Ladder Plan

Date: 2026-06-29

## Objective

Advance the independent synthetic-data blocker after D172 by running a bounded
nonzero-shock known-truth ladder on the selected restricted B16 surface. The
ladder must keep the D172 fixed-measurement-covariance contract so pydsge and
Dynare evaluate the same likelihood object.

D173 is not publication-grade posterior recovery. It is the next finite
validation rung: nonzero synthetic generation, cross-implementation likelihood
parity, and a local perturbation objective diagnostic around the known vector.

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D172 fixed-R pydsge-Dynare parity persist for nonzero synthetic B16 data, and what does a small local perturbation diagnostic say about finite-sample objective shape? |
| baseline/comparator | D172 zero-shock fixed-R synthetic parity residual `4.96e-05`, D139A real-data bridge scale, D170 synthetic generation path. |
| primary pass criterion | For at least two bounded nonzero synthetic seeds, finite pydsge generation/evaluation, Dynare ingest, and `abs(pydsge fixed-R likelihood - Dynare implied likelihood) < 1`. The local perturbation check is explanatory because a finite noisy synthetic sample need not have its realized likelihood/posterior maximized exactly at the data-generating vector. |
| veto diagnostics | Degenerate covariance rebuilt from synthetic data; all-zero shocks; posterior/MCMC; perturbations that violate priors/support; treating a local perturbation check as posterior recovery; source YAML/data/model edits. |
| explanatory diagnostics | Synthetic shock manifest, observable summaries, pydsge/Dynare objective table, perturbation table, covariance table. |
| nonclaims | No publication-grade synthetic recovery, no posterior convergence, no official effect-size validation, no committee readiness, no final BGS truth. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d173_nonzero_shock_synthetic_validation_ladder_2026_06_29/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: D173 starts from D172 fixed-R parity, not from the failed D170 default-R object. |
| proxy promoted | PASS WITH GUARD: local perturbation checks can support mechanics validation only; publication-grade recovery requires later posterior/recovery ladder. |
| unfair comparison | PASS: pydsge and Dynare must use same synthetic CSV, B16 vector, observables, fixed measurement covariance, and objective decomposition. |
| hidden assumptions | PASS WITH GUARD: random-shock scale and seeds are recorded; perturbation sizes are diagnostic, not promoted defaults. |
| stale context | PASS: D173 follows the current six-blocker ledger and D172 result. |
| artifact mismatch | PASS: generated artifacts directly answer the D173 pass/fail criteria. |

Verdict:

```text
D173_PLAN_AUDIT_PASS_FOR_BOUNDED_NONZERO_SYNTHETIC_VALIDATION_LADDER
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| fixed D139A/Dynare measurement covariance | D172 | required for same likelihood object | wrong observable order | write covariance table and compare to D172 | reviewed default |
| seeds `17301`, `17302` | D173 design | two small independent nonzero paths within budget | seed-specific false positive | preserve shock manifests and treat as bounded ladder only | hypothesis |
| shock-scale ladder `0.25,0.10,0.05,0.02,0.01` times B16 shock stdev parameters | D173 repair after first nonzero path produced NaNs | finds finite nonzero paths without pretending the first scale is safe | too small for local discrimination or all scales fail | finite-path scale table and nonzero shock summary | hypothesis |
| perturbations | local `+/-2%` on selected support-safe parameters | minimal local objective sanity check | not enough to prove recovery | nonclaim and later posterior ladder | diagnostic only |

## Execution

1. Generate two nonzero-shock synthetic CSVs from B16 with known seeds using a
   descending finite-path shock-scale ladder.
2. Load each CSV in pydsge with fixed D139A/Dynare measurement covariance.
3. Run bounded Dynare no-MCMC objective replay for each CSV.
4. Compare pydsge fixed-R likelihood to Dynare implied likelihood.
5. Evaluate a small support-safe perturbation set in pydsge.
6. Write phase result, gap-ledger update, and next-frontier readout.

## Allowed

- Package-local scripts, CSVs, `.mod` variants, tables, logs, and reports.
- Bounded pydsge/Dynare objective diagnostics.

## Forbidden

- Source YAML/data/model edits.
- Upstream library edits.
- Posterior/MCMC.
- Committee-ready or final-BGS claims.

## Closure Rule

Close D173 as one of:

```text
D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_PASS_WITH_PUBLICATION_GRADE_RECOVERY_STILL_OPEN
D173_NONZERO_SYNTHETIC_VALIDATION_LADDER_BLOCKED_WITH_EXACT_NEXT_NODE
```

Even a pass only narrows the independent synthetic-data blocker; it does not
close the publication-grade posterior/recovery requirement.
