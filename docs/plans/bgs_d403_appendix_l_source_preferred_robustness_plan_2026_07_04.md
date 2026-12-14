# BGS D403 Appendix L Source-Preferred Robustness Plan

Date: 2026-07-04 HKT

## Objective

Continue from D402. D402 selected `d401_v2_forward_rp_qp` as the
source-preferred Appendix L mechanics candidate, with `d401_v5_forward_bbp`
retained as a timing witness. D403 runs bounded package-local robustness and
pre-posterior readiness diagnostics for the selected candidate.

The objective is to decide whether `d401_v2_forward_rp_qp` is ready for the
next bounded mode/readiness frontier, or whether it has a specific mechanics
blocker that must be repaired before any posterior or committee-report upgrade.

## Evidence Contract

Question: Does the D402 source-preferred Appendix L candidate remain finite and
locally coherent under small bounded parameter/mechanics perturbations needed
before mode or posterior work?

Baseline/comparator:

- Source-preferred candidate: `d401_v2_forward_rp_qp`.
- Timing witness: `d401_v5_forward_bbp`.
- Baseline no-borrower comparator: D401 baseline.

Primary criterion: bounded local robustness of finite likelihood mechanics for
the selected candidate. Required checks are finite baseline likelihood, finite
single-parameter perturbation responses for key Appendix L parameters, and no
new parse/setup/data/observation-covariance failures.

Veto diagnostics:

- selected D402 YAML cannot be loaded;
- pydsge setup fails for selected candidate;
- observation covariance is non-positive or missing;
- all small perturbations in a key Appendix L dimension fail;
- a bounded diagnostic result is promoted to posterior convergence, Table L.8
  replication, Figure L.16--L.17 replication, exact author code, or paper error.

Explanatory diagnostics: finite likelihood table, perturbation table for
`ppremium`, `chi`, `theta_debt`, `gamma_debt`, and private-loan spread
measurement status; comparison to D401 baseline and D402 timing witness.

Nonclaims: D403 cannot establish posterior convergence, exact Appendix L author
implementation, Table L.8 replication, Figure L.16--L.17 replication, paper
error, or final BGS committee submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Focus on `d401_v2_forward_rp_qp` | D402 source selection | source/timing preferred candidate should be tested first | may ignore numerical clue from `d401_v5_forward_bbp` | keep v5 as witness only | reviewed |
| Small perturbation ladder only | pre-posterior readiness | enough to expose local finite/probability failures without optimizer/MCMC | cannot establish global mode or posterior | explicit nonclaim | reviewed |
| Key Appendix L parameters `ppremium`, `chi`, `theta_debt`, `gamma_debt` | D391/D394 contracts | these govern private-loan return, borrower share, and debt-stability approximation | misses hidden macro-block fragility | include setup and finite-likelihood veto | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: starts from D402 source-preferred candidate plus D401 baseline/witness. |
| proxy promotion | PASS: finite perturbation is a pre-posterior diagnostic only. |
| hidden assumptions | PASS: approximation status and private-loan stabilizer choices remain labeled. |
| artifact irrelevance | PASS: perturbation robustness directly decides whether bounded mode/readiness is next. |
| stale context | PASS: D403 inherits D401 finite mechanics and D402 source comparison. |

Audit verdict:

```text
D403_PLAN_AUDIT_PASS_APPENDIX_L_SOURCE_PREFERRED_ROBUSTNESS
```

## Work Order

1. Copy/read D402 selected YAML and D401 baseline/witness YAMLs.
2. Run bounded pydsge setup and finite likelihood replay.
3. Run small single-parameter perturbation diagnostics for Appendix L-specific
   parameters.
4. Write robustness table, phase result, and next frontier.
5. Apply the no phase-final stop audit; continue if a safe D404 frontier is
   named and no true blocker exists.

## Allowed

- Package-local copies/variants/scripts.
- Bounded pydsge parse/setup/finite likelihood diagnostics.
- No optimizer, posterior, MCMC, counterfactual, or source model edits.

## Forbidden

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Unbounded posterior/MCMC/optimizer.
- Exact Appendix L, Table L.8, Figure L.16--L.17, paper-error, or final BGS
  truth claims.
