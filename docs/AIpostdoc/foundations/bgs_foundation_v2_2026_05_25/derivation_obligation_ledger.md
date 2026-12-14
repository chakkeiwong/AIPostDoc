# BGS Foundation v2 Derivation Obligation Ledger

Date: 2026-05-25

Foundation package path: `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/`

Objective-output contract: make derivation obligations explicit before foundation prose. A displayed
equation without a derivation row is blocked.

Authority status: non-authoritative by function. This file cannot certify, imply, unlock, or
indirectly support foundation/thesis/package/coverage/readiness progress by itself.

## Derivation Rows

| derivation_obligation_id | source_equation_id | foundation_equation_id | derivation_type | required_steps | status | completed_derivation_location | blocker_if_incomplete | transformation_or_terms_dropped |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DER-001 | SEQ-001 | FEQ-NK-001 | direct_transcription | Explain AR(1) discount/preference shock and distinguish from BGS/SW risk-premium shock. | pending | N/A | No foundation prose yet. | None. |
| DER-002 | SEQ-002 | FEQ-NK-002 | notation_change | Derive/read Euler in gross and code-log forms; state expectation timing and inflation conversion. | complete | `baseline_derivation_notes.md#der-002--feq-nk-002-euler-condition` | N/A | Code expression is log/exponential representation of source condition. |
| DER-003 | SEQ-003 | FEQ-NK-003 | notation_change | Map `Equations.tex` Phillips curve to code equation 8 and define price markup sign. | complete | `baseline_derivation_notes.md#der-003--feq-nk-003-price-phillips-curve` | N/A | Shock term omitted in code equation as inspected; must be stated. |
| DER-004 | SEQ-004 | FEQ-NK-004 | notation_change | Reconcile GI gross Taylor rule, `Equations.tex` rule, and `dnk.mod` smoothed `rnot` rule. | complete | `baseline_derivation_notes.md#der-004--feq-nk-004-notional-taylor-rule` | N/A | GI Section 5 paper rule is simpler than companion code. |
| DER-005 | SEQ-005 | FEQ-NK-005 | direct_transcription | Explain slack-regime equality between actual and notional rates. | complete | `baseline_derivation_notes.md#der-005--feq-nk-005-slack-regime-equality` | N/A | None. |
| DER-006 | SEQ-006 | FEQ-NK-006 | simplification | Explain why gross lower bound `R_t=max(Z_t,1)` appears as net/log `r=0` in constrained code. | complete | `baseline_derivation_notes.md#der-006--feq-nk-006-binding-lower-bound` | N/A | Gross-to-net/log transformation. |
| DER-007 | SEQ-007 | FEQ-NK-007 | extension | Explain OccBin M1/M2 switch conditions and why this is not the same as an unconstrained linear rule. | complete | `baseline_derivation_notes.md#der-007--feq-nk-007-obc-regime-switch` | N/A | Code threshold caveat retained. |
| DER-008 | SEQ-008 | FEQ-NK-008 | notation_change | Map resource constraint in `Equations.tex` to `dnk.mod` equation 1; define level/log variables. | complete | `baseline_derivation_notes.md#der-008--feq-nk-008-resource-constraint` | N/A | Simplified textbook equation remains blocked. |
| DER-009 | SEQ-009 | FEQ-NK-009 | notation_change | Map production/factor-price equations to code equations 5-7. | complete | `baseline_derivation_notes.md#der-009--feq-nk-009-production-and-factor-prices` | N/A | None. |
| DER-010 | SEQ-010 | FEQ-QE-001 | extension | Show Sims-Wu policy rule as extension of primary notional-rate rule; identify added output-growth response. | pending | N/A | No Sims-Wu code inspected. | Extension-only; not baseline. |
| DER-011 | SEQ-011 | FEQ-QE-002 | extension | Map Sims-Wu ZLB Eq. (3.3) to primary lower-bound object and identify reserves/deposit distinction. | pending | N/A | No Sims-Wu code inspected. | Adds reserves/deposit split absent from primary. |
| DER-012 | SEQ-012 | FEQ-QE-003 | extension | Explain central bank balance sheet and why it is absent from primary NK/OBC baseline. | pending | N/A | Need asset-pricing notation reconciliation before prose. | Adds central bank reserves and bond holdings. |
| DER-013 | SEQ-013 | FEQ-QE-004 | extension | Explain exogenous QE AR(1) process and relation to BGS AR(2) processes. | pending | N/A | No code alignment for Sims-Wu. | AR(1) vs AR(2) difference. |
| DER-014 | SEQ-014 | FEQ-QE-005 | extension | Derive/compare endogenous QE feedback rule to Taylor-rule bracket and BGS Appendix I. | pending | N/A | Need exact citation in BGS Appendix I and no code. | Extension active only at ZLB. |
| DER-015 | SEQ-015 | FEQ-SW-001 | extension | Explain SW resource constraint as medium-scale extension beyond primary simple NK baseline. | pending | N/A | No executable SW code inspected. | SW has utilization/exogenous spending terms. |
| DER-016 | SEQ-016 | FEQ-SW-002 | extension | Explain habit Euler coefficients and map to BGS C.52; avoid deriving from memory. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-016--der-019-habitgrowth-normalization` | Full primitive growth-normalized habit derivation remains open; C.52 source witness alone is not enough. | Habit/growth normalization must be explicit. |
| DER-017 | SEQ-017 | FEQ-SW-003 | extension | Explain investment Euler and Tobin-Q role. | pending | N/A | No executable SW code inspected. | Medium-scale extension. |
| DER-018 | SEQ-018 | FEQ-SW-004 | extension | Explain SW price/wage/policy block and map to BGS real/nominal equations. | pending | N/A | Need source-specific sign/timing audit. | Medium-scale extension. |
| DER-019 | SEQ-019 | FEQ-BGS-001 | extension | Map BGS utility/C.52 to SW habit Euler and primary Euler baseline. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-016--der-019-habitgrowth-normalization` | C.52 is source-grounded, but utility-to-linearized-equation growth normalization and RANK/H2M split remain unproved. | BGS RANK/H2M code split and habit scaling. |
| DER-020 | SEQ-020 | FEQ-BGS-002 | extension | Map BGS policy rule and OBC representation to primary GI lower-bound regime. | complete_for_source_to_foundation_mapping | `bgs_extension_derivation_notes.md#der-020--feq-bgs-002--seq-020-policy-and-obc-mapping` | N/A | Adds smoothing, output-gap level/growth, spread feedback, and source/YAML lower-bound representation; no pydsge runtime semantics certified. |
| DER-021 | SEQ-021 | FEQ-BGS-003 | extension | Explain CBL AR(1) and relation to bank constraint easing. | pending | N/A | Needs banking extension context. | Project-specific liquidity. |
| DER-022 | SEQ-022 | FEQ-BGS-004 | extension | Explain BGS exogenous QE AR(2) rules and code mappings. | complete_for_source_to_code_mapping | `bgs_extension_derivation_notes.md#der-022--feq-bgs-004--seq-022-exogenous-qe-ar2-mapping` | N/A | AR(2), GDP share scaling; no runtime or posterior claim certified. |
| DER-023 | SEQ-023 | FEQ-BGS-005 | extension | Map BGS endogenous QE rules to Sims-Wu Eq. (5.1) and primary ZLB/notional gap. | complete_for_source_to_foundation_mapping_with_code_caveat | `bgs_extension_derivation_notes.md#der-023--feq-bgs-005--seq-023-endogenous-qe-mapping` | N/A | Uses `((r-rn)-rho(r(-1)-rn(-1)))/(1-rho)` notional gap; YAML coefficient normalization caveat remains. |
| DER-024 | SEQ-024 | FEQ-BGS-006 | extension | Derive BGS balance sheet and incentive-constraint objects from BGS Appendix C primitives and GK-style logic. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-024-banking-primitive-derivation` | Banking source/YAML witnesses exist, but full primitive/page/timing/domain derivation remains missing. | Banking extension, not baseline. |

## Allowed Status Rule

`blocked` is acceptable only when the blocker is precise and prevents prose from presenting the
equation as established. `pending` does not authorize foundation prose.

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | --- | --- | --- |
| displayed equations with derivation obligations = 100% | 24/24 candidate source equations | PASS | DER-001 through DER-024 |
| completed or explicitly blocked primary-core derivation obligations >= 90% | 8 complete out of 9 primary rows; SEQ-001 pending because it will not be displayed in the first foundation chapter | PASS_FOR_LIMITED_BASELINE_PROSE | Only FEQ-NK-002 through FEQ-NK-009 may be displayed. Extension rows remain pending/blocked. |
| simplified equations without transformation row = 0 | 0 | PASS | Simplifications are listed in transformation column. |

## Not-Ready Labels

Because extension derivations are still pending or blocked, the correct status for BGS/SW/QE/banking
prose is:

```text
foundation_chapters_blocked_pending_derivation_ledger
```

Limited baseline prose may display only FEQ-NK-002 through FEQ-NK-009 with full metadata.
