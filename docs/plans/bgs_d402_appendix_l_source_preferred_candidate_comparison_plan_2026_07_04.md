# BGS D402 Appendix L Source-Preferred Candidate Comparison Plan

Date: 2026-07-04 HKT

## Objective

Continue from D401. D401 found two package-local Appendix L approximation
candidates that pass pydsge setup and finite `get_ll` mechanics:

```text
d401_v2_forward_rp_qp
d401_v5_forward_bbp
```

D402 compares these candidates against Appendix L's printed source equations,
the D391--D401 evidence trail, and pydsge timing semantics. The goal is to
nominate a source-preferred mechanics candidate for the next bounded diagnostic
or write a tie/blocker certificate. The goal is not to pick the highest
likelihood mechanically.

## Evidence Contract

Question: Which of the two finite Appendix L candidates is more source-faithful
and scientifically defensible as the next package-local mechanics candidate?

Baseline/comparator:

- Candidate A: D401/D400 v2 `forward_rp_qp`, which retimes the private-loan
  price-yield relation.
- Candidate B: D401/D400 v5 `forward_bbp`, which retimes bank private-loan
  market clearing.

Primary criterion: source and timing defensibility relative to Appendix L.1,
L.7, L.8, L.14, and L.21, with exact row-level edits. Finite `get_ll` is
explanatory only, not the promotion criterion.

Veto diagnostics:

- candidate path does not resolve to a D401 finite-mechanics artifact;
- source comparison ignores the exact changed equation;
- likelihood ranking is treated as source truth;
- the selected candidate is described as exact Appendix L, posterior-valid,
  Table L/Figure L.21 replication, or final BGS evidence.

Explanatory diagnostics: source comparison matrix, changed-equation diff, finite
mechanics summary, and next-node recommendation.

Nonclaims: D402 cannot establish exact Appendix L replication, posterior
convergence, Table L/Figure L.21 replication, paper error, or final committee
submission.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Source-faithfulness outranks finite likelihood | forensic reconstruction standard | likelihood values at prior means are not posterior evidence | may keep lower-likelihood source candidate | matrix separates primary/explanatory columns | reviewed |
| Compare only D401 finite candidates | D401 gate | setup-only or BK-failing candidates are not next-stage candidates | might exclude a theoretically prettier but non-runnable variant | record nonclaim and fallback | reviewed |
| Use printed Appendix L as primary source | D391 source-led contract | no author Appendix L YAML is captured | printed source may omit runtime closure | tie/blocker certificate allowed | reviewed |

## Skeptical Plan Audit

| risk | audit response |
| --- | --- |
| wrong baseline | PASS: D401 finite candidates are the exact comparator set. |
| proxy promotion | PASS: finite `get_ll` is explanatory only. |
| hidden assumptions | PASS: source/timing criteria are explicit. |
| artifact irrelevance | PASS: comparison directly chooses the next mechanics candidate. |
| stale context | PASS: starts from D401, D400, D399, and D391 source contracts. |

Audit verdict:

```text
D402_PLAN_AUDIT_PASS_APPENDIX_L_SOURCE_CANDIDATE_COMPARISON
```

## Work Order

1. Copy/read D401 candidate YAMLs and D401 mechanics table.
2. Diff D401 candidates against the D400 dynamic baseline.
3. Build source comparison matrix for Appendix L.1/L.7/L.8/L.14/L.21.
4. Decide source-preferred candidate or tie/blocker certificate.
5. Write D402 phase result and next-node recommendation.

## Allowed

- Read-only source/YAML/table inspection.
- Package-local comparison artifacts.
- No new model variants unless D402 explicitly opens D403.

## Forbidden

- Source YAML/data/model edits.
- Parameter search, optimizer, posterior, MCMC, counterfactuals, or unbounded
  runtime.
- Exact Appendix L, published-result replication, paper-error, or final BGS
  truth claims.
