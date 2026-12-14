# SW2007 `.mod` Header Discrepancy And Warning Log

Date: 2026-06-07

Purpose:

```text
preserve paper/code warnings that constrain any SW-derived BGS candidate
```

The Pfeifer `Smets_Wouters_2007_45.mod` header is unusually useful because it names several
paper/code and prior-table discrepancies. For BGS reconstruction, these are not side comments.
They are active forensic constraints.

## Discrepancy Ledger

| warning_id | `.mod` line anchor | issue | BGS relevance | required handling |
| --- | --- | --- | --- | --- |
| `SWDISC-001` | lines 2-7 | the file is compatible with Dynare 4.5+ but full replication requires original AEA replication files, mode files, and estimation commands | prevents treating the stored `.mod` as a full SW2007 empirical replication package | record `stored_not_run`; do not claim posterior or likelihood replication |
| `SWDISC-002` | lines 10-17 | risk-premium process `b` is rescaled in code relative to paper equation (2), and equation (4) compensates for that scaling | BGS uses `u`, `rr`, and `rd` for rate wedges; blind token mapping from SW `b` would be wrong | create a risk-premium/rate interface contract before candidate model generation |
| `SWDISC-003` | lines 18-28 | equation (8) capital law in the code omits a factor relative to the paper expression, according to the header note | BGS YAML capital accumulation lines 44-45 and 103-104 include the factor; this may mean BGS follows the paper-corrected coefficient rather than the SW code coefficient | carry as an explicit candidate-world break only after source derivation, not as a YAML bug claim |
| `SWDISC-004` | lines 29-31 | the original reported mode is not actually the mode according to Chib/Ramamurthy | no empirical SW or BGS posterior result should be inferred from this file | keep estimation and posterior layers deferred |
| `SWDISC-005` | lines 32-34 | prior-mean identification can show local collinearity for price/wage markup MA and persistence pairs | future Dynare estimation diagnostics may warn for reasons unrelated to model reconstruction | do not use local identification warnings as early model-failure evidence without the planned run contract |
| `SWDISC-006` | lines 35-37 | prior Table 1A label warnings for habit and fixed-cost parameters | BGS/GK notation already has many `lambda`, `h`, `Phi`, and markup objects | require notation ID resolution when copying coefficients into prose or candidate code |
| `SWDISC-007` | lines 38-39 | prior Table 1B distribution warning for `rho_ga` | future estimation prior mapping must check code against paper tables | no prior-table copying without code/source side-by-side |
| `SWDISC-008` | line 150 | `crhoqs` has TeX `rho_i` but long-name text says risk-premium persistence | likely code-label typo in metadata, not a model equation | use TeX token and equation line 302-303 for investment-shock persistence |
| `SWDISC-009` | lines 315-329 and 402 | observation equations and `varobs` encode seven macro observables only | BGS adds QE and spread observables at YAML lines 154-157 | SW observation spine is partial; BGS observable deltas remain open |
| `SWDISC-010` | line 416 | estimation command depends on `usmodel_data` and `usmodel_mode` | these files were not acquired/run in this block | no Dynare or empirical claim; runtime package is a later separate plan |

## Candidate-Search Consequences

| issue | consequence |
| --- | --- |
| risk-premium scaling | BGS rate wedge `u`, deposit rate `rd`, and SW `b` need an explicit algebraic mapping |
| equation (8) factor | at least two plausible capital-law candidates may later be needed: SW code-faithful and SW paper/BGS-faithful |
| mode/prior warnings | empirical replication must remain separate from structural reconstruction |
| notation warnings | reusable foundation chapter must not use generic names like `lambda`, `Phi`, `b`, or `k` without source IDs |

## Warning Verdict

```text
SW2007_HEADER_WARNINGS_RECORDED
SW_MOD_IS_STRONG_WITNESS_NOT_ORACLE
CAPITAL_LAW_EQ8_AND_RISK_PREMIUM_SCALING_ARE_ACTIVE_BREAK_CANDIDATES
NO_RUNTIME_OR_EMPIRICAL_VALIDATION_AUTHORIZED
```

