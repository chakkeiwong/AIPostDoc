# Addendum To Partial Thesis Candidate v1: Overnight MCTS Frontier Update

Date: 2026-05-18
Artifact label: `partial_thesis_candidate_addendum`
Parent artifact: `docs/FullRealLifeCaseStudy/10_final_latex/partial_thesis_candidate_v1.tex`

## Status And Non-Claims

This addendum does not upgrade the parent artifact to `thesis_grade_candidate`. It records one
accepted overnight MCTS-style research-frontier execution after the parent `partial_thesis_candidate`
was assembled. The correct label remains:

```text
partial_thesis_candidate_with_mcts_frontier_addendum
```

This addendum does not claim:

- a corrected BGS model;
- a definitive paper typo or code bug;
- a production Dynare implementation;
- an implementation-ready `.mod`;
- validated OBC runtime behavior;
- production data or likelihood readiness;
- TFP readiness.

## What The Overnight Run Added

The run did not try to solve the BGS model. It selected six high-value unresolved nodes from the
Phase 10 stop certificate, gave each exactly three research-review rounds, and converted unresolved
issues into child nodes rather than terminal blockers.

The accepted node outputs are:

- `ON-HH-01_household_primitive_and_c57.md`;
- `ON-BANK-01_banking_c75_c77.md`;
- `ON-REAL-01_real_side_investment_calvo.md`;
- `ON-OBC-01_typed_obc_runtime_fixture.md`;
- `ON-DATA-01_data_measurement_contract.md`;
- `ON-DYN-01_dynare_candidate_gate_portfolio.md`.

Claude Code reviewed the actual controller and node files and returned `ACCEPT` for the
role-scoped execution target.

## Mathematical And Research Updates

### Household C.57

The household node strengthened the exposition around the growth-normalized habit fork. With
current-trend normalization, the habit stock satisfies:

```text
(C_t - h C_{t-1})/A_t = c_t - (h/gamma)c_{t-1}.
```

Under the same normalized consumption definition, the lag coefficient implied by `h*gamma` is not
generically equivalent to the coefficient implied by `h/gamma`. Equality would require
`gamma^2=1` for positive nonzero habit outside denominator singularities. This supports the
`h/gamma` world as locally dominant, but it still does not authorize a final paper-typo claim
because source-layer and hidden-normalization worlds remain alive.

### Banking C.75 And C.77

The banking node clarified two central branches.

For C.75, the primitive identity:

```text
(Lambda_t/Lambda_{t-1}) R^d_t = 1
```

implies in log deviations:

```text
hat X_t = -rd_t.
```

Thus the local banker-SDF contribution from the deposit return is negative under this mapping.
The positive-sign paper witness remains a settlement/source-layer child node, not a final typo
claim.

For C.77, the paper-bank-held entry law and YAML aggregate-entry law differ by terms involving
household holdings and QE/central-bank residuals. Market clearing does not generically identify
aggregate `k,b` with bank-held `kb,bb`. The aggregate YAML branch survives as a shortcut,
source-generation, or implementation branch; it is not automatically a bug.

### Real Side

The real-side node separated admitted identities from coefficient debt. Effective capital,
Cobb-Douglas production, the normalized capital-share identity, and the algebraic investment
lag/lead/q grouping are useful local inputs. Full investment-adjustment and Calvo price/wage
coefficient proofs are still required before a thesis-grade real-side chapter can be admitted.

### OBC Semantics

The OBC node specified the typed fixture contract:

```text
r = max(x_bar, rn)
```

is equivalent to:

```text
r >= x_bar,
r >= rn,
(r-x_bar)(r-rn)=0.
```

Product-zero alone is not enough. A pydsge/YAML `r=rn` constraint-block expression must be carried
as a source/runtime placeholder, not as an unconstrained Taylor rule. Runtime validation remains
unperformed.

### Data And Measurement

The data node admitted final-data facts:

```text
file: docs/FullRealLifeCaseStudy/00_sources/BGS_est_data.csv
sha256: bd2a9936859b6106d4aca0b678cd7b34b856be293163022b94513a5344b55346
rows_including_header: 188
first_data_date: 1-apr-73
last_data_date: 01-Oct-2019
```

It also made the empirical fence explicit: YAML observables are only a subset of final CSV columns,
static script inspection is not raw-source parity, zero final blanks do not prove no missing-data
policy, and no likelihood/filter claim is justified.

### Diagnostic Dynare Portfolio

The Dynare node confirmed:

```text
branch_reports: 17
diagnostic_mod_files: 14
implementation_ready_mod_files: 0
```

The leading broad branch remains `bgs-branch-iter07-b`, but its status is diagnostic-only. Future
promotion requires explicit branch-specific steady-state, determinacy, OBC runtime, data contract,
and likelihood gates.

## Current Scholarly Artifact Label

The strongest honest artifact after this run is:

```text
partial_thesis_candidate_with_mcts_frontier_addendum
```

The run improves the parent artifact by adding a cleaner frontier tree, stronger local exposition,
and better `.mod` portfolio governance. It still does not meet thesis-grade final-monograph gates.

## Next Thesis-Chapter Work

The next writing/research loop should build full chapter packages for:

1. the household SDF/budget/RANK-H2M block;
2. the C.75 settlement/sign and C.77 source-runtime banking branch;
3. investment-adjustment and Calvo price/wage coefficient derivations;
4. typed OBC runtime or translation semantics;
5. raw-source data parity and extra-column observable policy;
6. branch-specific steady-state and determinacy gates for `bgs-branch-iter07-b` and one narrower
   banking branch.

Until those are completed, the report should continue to teach a reader how the model frontier is
being reconstructed, not pretend the reconstruction is finished.
