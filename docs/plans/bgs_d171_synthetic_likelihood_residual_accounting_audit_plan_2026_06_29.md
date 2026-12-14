# BGS D171 Synthetic Likelihood Residual Accounting Audit Plan

Date: 2026-06-29

## Objective

Debug the D170 independent synthetic-data blocker by explaining the
`291.9455` log-unit residual between pydsge and Dynare on the same
package-local B16 synthetic known-truth CSV.

D171 is not a posterior recovery run and not a committee-submission report
refresh. It is a source/code/accounting audit whose job is to decide whether
the D170 residual is caused by data-window handling, measurement constants,
observation-error covariance, likelihood constants, prior/objective parsing, or
a real pydsge-Dynare model mismatch under synthetic data.

## Evidence Contract

| field | contract |
| --- | --- |
| scientific question | Why does the D170 pydsge synthetic likelihood at the known B16 vector differ from the D170 Dynare implied likelihood by about `291.9455` log units when the D139A real-data B16 surface differed by only about `0.0535` log units? |
| baseline/comparator | D170-B synthetic known-truth preflight, D139A same-surface real-data bridge, D139A package-local Dynare replay, D132/D139A pydsge setup helpers. |
| primary pass criterion | Residual source is identified with executable evidence, and either a corrected same-object synthetic replay reaches D139A bridge scale (`abs(llike residual) < 1`) or the remaining residual is tied to an exact unresolved code/model blocker. |
| veto diagnostics | Treating Dynare initial objective as the same likelihood without checking prior/objective sign; treating pydsge-generated observables as Dynare one-step prediction residuals without checking window/initial-state semantics; hiding the Dynare `-11` exit; changing source YAML/data/model files; running posterior/MCMC. |
| explanatory diagnostics | Window variants, D132-vs-D139A pydsge setup comparison, covariance and measurement-error ledger, Dynare objective/prior decomposition, synthetic CSV exactness checks. |
| nonclaims | No posterior recovery, no publication-grade validation, no final BGS truth, no committee readiness, no source YAML/data/model edits. |
| preserving artifact | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d171_synthetic_likelihood_residual_accounting_audit_2026_06_29/` |

## Skeptical Plan Audit

| risk | audit verdict |
| --- | --- |
| wrong baseline | PASS: baseline is D170 synthetic residual plus D139A real-data near-parity, not older broad debugging state. |
| proxy metric promoted | PASS WITH GUARD: short replay variants can identify accounting causes only; they cannot certify synthetic validation unless the exact same-object residual closes. |
| hidden assumptions | PASS WITH GUARD: D171 explicitly tests setup path, window, and likelihood-object assumptions. |
| unfair comparison | PASS WITH GUARD: all comparisons must state data rows, first observation, pydsge setup path, prior source, measurement-error covariance, and likelihood object. |
| stale context | PASS: D170 is the current committee blocker ledger. |
| artifact mismatch | PASS: artifacts are decomposition tables and replay variants directly tied to the D170 residual. |

Verdict:

```text
D171_PLAN_AUDIT_PASS_FOR_SYNTHETIC_RESIDUAL_ACCOUNTING_DEBUG
```

## Default And Assumption Audit

| default | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| restricted B16 mode vector | D115/D139A/D170 | current best same-surface bridge and D170 known-truth vector | residual might be candidate-specific | preserve vector table and no candidate promotion | baseline |
| Dynare D139A replay as comparator | D139A | already near-passes real-data likelihood parity | synthetic CSV may violate Dynare initial-condition assumptions | same replay with synthetic variants | reviewed default |
| pydsge D132 setup used by D170 | D170/D132 | convenient generation path | not identical to D139A setup | D132-vs-D139A same synthetic evaluation comparison | hypothesis |
| Dynare `initial value` as objective | Dynare output/D139A | D139A accounting used this object successfully | may include conventions or fail before result save under synthetic data | parse prior separately and inspect logs/variants | hypothesis |
| zero-shock synthetic path | D170 | smallest known-truth mechanics test | deterministic path may trigger likelihood initialization edge case | compare window/constant/covariance ledgers | baseline smoke |

## Execution Phases

### D171-A Setup And Window Audit

Compare D132-style and D139A-style pydsge evaluations on the D170 synthetic
CSV. Record loaded row counts, date windows, observation means, pydsge
likelihood/prior/lprob, and whether the same pydsge object is being compared.

### D171-B Dynare Replay Variant Audit

Run bounded package-local Dynare replay variants on the D170 synthetic CSV:

- D170 inherited `first_obs=2,nobs=186`;
- `first_obs=1,nobs=186`;
- optionally a shifted or trimmed synthetic CSV if the first two variants
  identify an off-by-one window issue.

Each variant must record parser return code, Dynare return code, printed
objective, separate prior density, implied likelihood, and residual against the
matching pydsge likelihood.

### D171-C Measurement/Covariance Object Ledger

Write a compact table comparing pydsge observation covariance, Dynare
measurement-error standard deviations, observables, measurement constants, and
CSV means. This is explanatory unless it exactly explains the residual.

### D171-D Phase Result And Next Node

Write a phase result and gap-ledger update. If same-object residual closes to
bridge scale, nominate synthetic recovery ladder. If not, preserve the exact
blocker and next source/code node.

## Allowed

- Package-local copies, scripts, `.mod` variants, logs, tables, and reports.
- Bounded Dynare/pydsge diagnostics using existing environments.
- Source/code inspection.
- Claude read-only review if useful and available.

## Forbidden

- Source YAML/data/model edits.
- Upstream library edits.
- Branch deletion.
- Unbounded posterior/MCMC.
- Treating D171 as publication-grade posterior or synthetic recovery.
- Committee-ready/final-BGS claims.

## Closure Rule

Close D171 as one of:

```text
D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_EXPLAINED_AND_CORRECTED_TO_BRIDGE_SCALE
D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_EXPLAINED_BUT_VALIDATION_STILL_BLOCKED
D171_SYNTHETIC_LIKELIHOOD_RESIDUAL_STILL_BLOCKED_WITH_EXACT_NEXT_NODE
```

Only the first can unlock a later synthetic recovery test. None of the three
is an overall BGS completion claim.
