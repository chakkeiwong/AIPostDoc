# BGS Extension Derivation Obligation Ledger

Date: 2026-06-06

Authority boundary:

```text
This ledger records obligations for a future BGS extension derivation. It does not certify that
the obligations are closed.
```

## Status Vocabulary

| status | meaning |
| --- | --- |
| `mapped_static` | source and static code anchors are identified, but no full derivation is claimed |
| `blocked_pending_primitive_derivation` | source/code anchors exist, but primitive-to-displayed-equation derivation is not closed |
| `blocked_pending_linearization_derivation` | nonlinear source equations and linearized rows/code exist, but the linearization path is not shown |
| `blocked_no_run` | source/code path is method or empirical and requires a separate authorized run |
| `optional_extension_blocked_pending_scope_decision` | block may be outside the baseline package and needs a scope decision |
| `blocked_pending_primitive_derivation_and_run_evidence` | a composite research claim needs both source derivations and later authorized executable or posterior evidence |

## Obligation Rows

| bgs_ext_derivation_id | gap_id | source anchors | required derivation | current status | code/no-run anchor | anti-padding verdict |
| --- | --- | --- | --- | --- | --- | --- |
| `BGS-EXT-DER-001` | `BGS-EXT-GAP-01` | `SEQ-BGS-001`; `SEQ-BGS-002` | State BGS as target extension of GK2013 and SW, not as primary foundation. | `mapped_static` | `ALIGN-001` | `NOT_PADDING_BOUNDARY_CONTROL` |
| `BGS-EXT-DER-002` | `BGS-EXT-GAP-02` | BGS C.52; SW eq. (2); `SEQ-SW2007-002` | Derive or explicitly import the habit Euler equation with growth normalization and RANK/H2M split. | `blocked_pending_primitive_derivation` | `ALIGN-008` | `NOT_PADDING_REQUIRED_FOR_BGS_MACRO_BACKBONE` |
| `BGS-EXT-DER-003` | `BGS-EXT-GAP-03` | BGS C.58-C.64; SW eqs. (3)-(8) | Derive investment q equation, capital accumulation, utilization, marginal cost, and return-on-capital mapping. | `blocked_pending_primitive_derivation` | `ALIGN-014`; `ALIGN-015`; `ALIGN-016` | `NOT_PADDING_REQUIRED_FOR_QE_COST_CHANNEL` |
| `BGS-EXT-DER-004` | `BGS-EXT-GAP-04` | BGS C.67-C.68; SW eqs. (10), (13); CEE2005 anchors | Derive price and wage Phillips curves or cite SW transformations with parameter mapping to YAML. | `blocked_pending_primitive_derivation` | `ALIGN-017`; `ALIGN-021` | `NOT_PADDING_REQUIRED_FOR_INFLATION_CHANNEL` |
| `BGS-EXT-DER-005` | `BGS-EXT-GAP-05` | BGS C.22-C.26; GK2013 bank balance-sheet rows; `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | Show how BGS adds `Ltq` to bank funding and net-worth timing relative to GK2013, including static C.24-C.26 scaling. | `partial_pass_balance_sheet_and_networth_scaling_advanced` | `ALIGN-002`; `ALIGN-010`; `ALIGN-023`; YAML lines 66-68 | `NOT_PADDING_EXTENSION_DIFF_FROM_GK2013` |
| `BGS-EXT-DER-006` | `BGS-EXT-GAP-06` | BGS C.27-C.33, C.71; GK2013 incentive/spread rows; `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | Derive BGS incentive constraint with `-lambda_cbl Ltq`, FOCs C.29-C.31, capital-demand relation C.32, value expression C.33, and static C.71/YAML line-56 scaling. | `partial_pass_C29_C33_C71_scaling_derived_static` | `ALIGN-003`; `ALIGN-023`; YAML line 56 | `NOT_PADDING_CORE_BGS_LIQUIDITY_EXTENSION` |
| `BGS-EXT-DER-007` | `BGS-EXT-GAP-07` | BGS C.34-C.38; C.69-C.77; `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | Derive bank SDF, shadow values, net-worth law, new-bankers law, and their static C.69-C.77/YAML scaling counterparts. | `partial_pass_C34_C38_C69_C77_scaling_static_line68_issue` | `ALIGN-009`; `ALIGN-010`; YAML lines 57-68 and 186-204 | `NOT_PADDING_CORE_BGS_BANK_DERIVATION` |
| `BGS-EXT-DER-008` | `BGS-EXT-GAP-08` | BGS C.41, C.81, C.96; text lines 539-544 | Distinguish central-bank liquidity from capital-asset QE and government-bond QE, including scaling and zero nominal rate assumption. | `mapped_static` | `ALIGN-023`; YAML lines 133, 155, 168, 203-204, 230 | `NOT_PADDING_PREVENTS_LIQUIDITY_QE_CONFLATION` |
| `BGS-EXT-DER-009` | `BGS-EXT-GAP-09` | BGS C.42-C.43; C.82-C.85; C.94-C.95; Appendix I | Separate exogenous QE AR(2), endogenous ZLB-contingent QE rule, market-clearing quantities, and observable scaling. | `mapped_static` | `ALIGN-012`; `ALIGN-022`; YAML lines 75-77, 131-132, 140-141, 146-157 | `NOT_PADDING_REQUIRED_FOR_QE_OBSERVABLES` |
| `BGS-EXT-DER-010` | `BGS-EXT-GAP-10` | BGS C.39-C.40; C.80; GI/Boehl method rows | Map notional policy rule, lower-bound max operator, and pydsge constrained-rate hook. | `blocked_no_run` | `ALIGN-019`; `ALIGN-024`; `ALIGN-026`; `ALIGN-027` | `NOT_PADDING_METHOD_BOUNDARY` |
| `BGS-EXT-DER-011` | `BGS-EXT-GAP-11` | BGS C.84-C.96; SW measurement eq. (15) | Map observables and shock processes to YAML and explain that measurement rows are not empirical validation. | `mapped_static` | `ALIGN-022`; `ALIGN-025` | `NOT_PADDING_OBSERVABLE_CONTRACT` |
| `BGS-EXT-DER-012` | `BGS-EXT-GAP-12` | BGS Appendix L lines 5637-6067 | Decide whether borrowing-household extension enters the thesis; if yes, derive impatient-household and loan-asset bank extension. | `optional_extension_blocked_pending_scope_decision` | no baseline YAML witness in `bgs_rnk_exo.yaml` | `NOT_PADDING_SCOPE_BOUNDARY` |
| `BGS-EXT-DER-013` | `BGS-EXT-GAP-13` | Boehl-Strobel/Boehl method rows; projectlib script | Record EnKF, posterior, MCMC, shock extraction, and no-run blockers. | `blocked_no_run` | `ALIGN-028`; `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | `NOT_PADDING_BLOCKS_EMPIRICAL_OVERCLAIM` |
| `BGS-EXT-DER-014` | `BGS-EXT-GAP-14` | BGS headline claims and mechanism discussion | Decompose headline disinflation claim into demand, investment/cost, price/wage, ZLB, and observable/posterior requirements. | `blocked_pending_primitive_derivation_and_run_evidence` | static YAML only; posterior blocked | `NOT_PADDING_PREVENTS_RESEARCH_CLAIM_OVERPROMOTION` |

Ledger verdict:

```text
BGS_DERIVATION_OBLIGATIONS_RECORDED
BGS_EXT_DER_005_AND_006_FIRST_SLICE_PARTIAL_PASS
BGS_EXT_DER_006_AND_007_SECOND_SLICE_PARTIAL_PASS
BGS_EXT_DER_005_006_007_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
CANDIDATE_YAML_LINE_68_SOURCE_CODE_MISMATCH_RECORDED
FULL_BGS_DERIVATION_CLOSURE_BLOCKED
```
