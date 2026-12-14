# D56D-NODE-001 Boundary Prior Hessian Repair

Date: 2026-06-20

Work order ID: `BGS-D56D-D57-SUPERVISED-PRIOR-IDENTIFICATION-MATCHING-REPORT`

Node proposal ID: `D56D-NODE-001`

Worker: Codex local bounded worker

## Discovery Source

| field | value |
| --- | --- |
| artifact/source inspected | D56-C `_mode.mat`, D56-C result note, D56D-A matching harness |
| exact line/equation/code anchor | `run/prior_boundary_issue_ledger.tsv`, `run/hessian_nonfinite_pairs.tsv`, D56-C `estimated_params` rows for `rho_g` and `lamb_cbl` |
| command or reading step that found it | `python3 .../run/d56d_matching_harness.py` |

## Proposed Node

| field | value |
| --- | --- |
| node title | `rho_g` and `lamb_cbl` boundary rows drive D56-C nonfinite Hessian |
| affected model/equation/code area | Government-spending shock persistence `rho_g`; CBL liquidity scale parameter `lamb_cbl`; Dynare estimated-parameter support and Hessian computation |
| why it matters for the current endpoint | D56-C cannot produce a usable real covariance because the `rho_g` and `lamb_cbl` rows/columns are nonfinite; no real-mode MH, posterior, or final report promotion is possible until this is repaired or localized. |
| branch options or hypotheses | `H1`: freeze `rho_g` at its YAML calibration to see if covariance failure localizes; `H2`: freeze `lamb_cbl` at calibration to see if covariance failure localizes; `H3`: freeze both to test whether the remaining surface can produce finite covariance; `H4`: if all fail, boundary problem is broader than these two rows or bridge semantics are wrong. |
| current evidence for each branch | D56-C mode values: `rho_g=0.9978989869` near upper bound `0.999`, `lamb_cbl=0.1000000002` at lower bound `0.1`; both have `0/52` finite Hessian row/column entries. |
| smallest diagnostic or derivation needed | Package-local `.mod` variants that remove one or both rows from `estimated_params`, parse them, run bounded Dynare `mode_compute=5`, and inspect `_mode.mat` finiteness/Cholesky status. |

## Relevance Gate

| gate question | answer |
| --- | --- |
| directly blocks current work-order objective? | `yes` |
| affects L64/L68/EQ8/OBC/QE/CBL or other named live branch/guard? | `yes`: CBL and estimation surface |
| can falsify or repair the current active branch? | `yes`: can localize the covariance blocker or show it is broader |
| requires source/model edit, external disclosure, or PI judgment? | `no`: package-local diagnostics only; no production prior-policy change |

## Worker Recommendation

```text
EXPAND_NOW
```

Worker rationale: the variants are directly inside the user-authorized D56D
scope and do not change source files. They only test whether D56-C's Hessian
blocker is local to the two boundary rows.

## Supervisor Disposition

```text
APPROVE_EXPAND_NOW
```

Supervisor rationale: approve three package-local diagnostic variants:
`freeze_rho_g`, `freeze_lamb_cbl`, and `freeze_both`. The result may support
debugging/localization only. It cannot certify production priors, posterior
validity, convergence, pydsge-Dynare equivalence, or final BGS truth.

## Non-Claims

This node card does not establish branch truth, final-model status, posterior
validity, model correctness, or permission to edit source/model files.
