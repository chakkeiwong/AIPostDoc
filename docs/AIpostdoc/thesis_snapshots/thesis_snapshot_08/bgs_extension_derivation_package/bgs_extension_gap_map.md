# BGS Extension Gap Map

Date: 2026-06-06

Rule:

```text
No BGS extension row counts unless it maps to a GK2013 foundation anchor, an SW extension anchor,
a BGS source-equation anchor, and, where code-relevant, a static code alignment or no-run reason.
```

| gap_id | extension block | source anchors | foundation anchor | code/static anchor | current status | next required derivation action |
| --- | --- | --- | --- | --- | --- | --- |
| `BGS-EXT-GAP-01` | BGS composition: SW + GK + BGS target additions | BGS lines 208-233; Appendix C lines 2235-2240; `SEQ-BGS-001`; `SEQ-BGS-002` | `PF-BGS-001`; GK2013 remains primary | `ALIGN-001`; YAML declaration lines 1-10 | `mapped_not_derived` | preserve as framing boundary, not a derivation claim |
| `BGS-EXT-GAP-02` | SW/BGS habit consumption Euler and growth normalization | BGS C.52; SW eq. (2); `SEQ-SW2007-002`; `SEQ-BGS-005` | Snapshot 08 household SDF/Euler bridge; GK `SEQ-GK2013-004` | `ALIGN-008`; YAML consumption lines 26-32 | `blocked_pending_primitive_derivation` | derive C.52 from utility, habit, growth normalization, and RANK/H2M split or label as source-linearized import |
| `BGS-EXT-GAP-03` | investment, Tobin's q, capital accumulation, utilization | BGS C.58-C.64; SW eqs. (3)-(8); `SEQ-SW2007-003` to `SEQ-SW2007-005`; `SEQ-BGS-005` | Snapshot 08 Tobin-Q bridge; GK `SEQ-GK2013-033`; `SEQ-GK2013-034` | `ALIGN-014`; `ALIGN-015`; `ALIGN-016`; YAML lines 14-25, 44-45, 88-104 | `mapped_static_partially_derived_in_snapshot_for_gk_only` | derive SW/BGS linearized q and utilization equations from SW primitives |
| `BGS-EXT-GAP-04` | price and wage Calvo/Kimball block | BGS C.67-C.68; SW eqs. (10), (13); CEE2005 Calvo/wage-price anchors | Snapshot 08 CES/Calvo bridge; GK `SEQ-GK2013-035` | `ALIGN-017`; `ALIGN-021`; YAML lines 40-43 | `mapped_static_not_fully_derived` | derive or cite SW price and wage Phillips curves with parameter mapping to YAML |
| `BGS-EXT-GAP-05` | BGS bank balance sheet with liquidity injection | BGS C.22-C.26; `SEQ-BGS-003`; `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | GK bank balance sheet and net worth `SEQ-GK2013-007` to `SEQ-GK2013-009` | `ALIGN-002`; `ALIGN-010`; `ALIGN-023`; YAML lines 51-68 | `partial_pass_balance_sheet_and_networth_scaling_advanced` | liquidity level/GDP convention and executable residual behavior still require separate runtime gate |
| `BGS-EXT-GAP-06` | BGS incentive constraint and liquidity relaxation | BGS C.27-C.33; `SEQ-BGS-003`; `bgs_bank_liquidity_first_derivation_slice.md`; `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | GK incentive constraint, multiplier, leverage rows `SEQ-GK2013-010` to `SEQ-GK2013-018` | `ALIGN-003`; `ALIGN-023`; YAML lines 51-56 | `partial_pass_C29_C33_C71_scaling_derived_static` | C.29-C.33 source algebra and C.71 scaling explained; runtime/parser behavior still not claimed |
| `BGS-EXT-GAP-07` | BGS bank SDF, shadow values, and net-worth law | BGS C.34-C.38, C.69-C.77; `SEQ-BGS-003`; `SEQ-BGS-006`; `bgs_bank_shadow_value_linearization_second_slice.md`; `bgs_bank_scaling_and_runtime_readiness_bundle.md` | GK bank SDF/Omega and net worth rows `SEQ-GK2013-011`, `SEQ-GK2013-017`, `SEQ-GK2013-019` | `ALIGN-009`; `ALIGN-010`; YAML lines 57-68 | `partial_pass_C34_C38_C69_C77_scaling_static_line68_issue` | candidate YAML line-68 total-vs-bank-holdings mismatch, liquidity scaling convention, pydsge semantics, and runtime evidence still blocked |
| `BGS-EXT-GAP-08` | central-bank liquidity process and scaling | BGS C.41, C.81, C.96; BGS text lines 539-544 and 2897-2916 | GK central-bank intermediation and bank-constraint channel; GK2011 credit-policy lineage | `ALIGN-023`; YAML lines 133, 155, 168, 203-204, 230, 274, 293, 307 | `mapped_static_extension_gap` | distinguish liquidity from private-security QE and government-bond QE; derive how it relaxes bank constraint |
| `BGS-EXT-GAP-09` | QE quantity rules and observables | BGS C.42-C.43, C.82-C.85, C.94-C.95; Appendix I I.1-I.2 | GK central-bank LSAP rows `SEQ-GK2013-020` to `SEQ-GK2013-024` | `ALIGN-012`; `ALIGN-022`; YAML lines 75-77, 131-132, 136, 140-141, 146-157 | `mapped_static_not_runtime_validated` | separate exogenous QE AR(2), endogenous ZLB QE rule, and observable scaling |
| `BGS-EXT-GAP-10` | ZLB/OBC notional policy rule | BGS C.39-C.40, C.80; method sources GI2015, BS2020, Boehl2021 | Snapshot/GK policy-rate closure only as economic boundary; method layer is separate | `ALIGN-019`; `ALIGN-024`; `ALIGN-026`; `ALIGN-027`; YAML lines 7-10, 138-144 | `blocked_no_run_method_boundary` | write no-run OBC alignment note; executable semantics require separate authorized run |
| `BGS-EXT-GAP-11` | observables and shocks | BGS C.84-C.96; SW measurement eq. (15) | SW measurement source; GK closure only indirectly | `ALIGN-022`; `ALIGN-025`; YAML lines 122-157 and covariance/calibration blocks | `mapped_static_not_empirical_validation` | map observables and shock names; do not claim likelihood/posterior evidence |
| `BGS-EXT-GAP-12` | borrower-household extension | BGS Appendix L lines 5637-6067 | outside baseline GK2013/Snapshot 08 foundation | no baseline YAML witness in `bgs_rnk_exo.yaml` | `optional_extension_blocked_pending_scope_decision` | decide whether borrower appendix is in thesis scope; if yes, create separate borrower extension ledger |
| `BGS-EXT-GAP-13` | likelihood, EnKF, posterior/MCMC, shock extraction | BGS method text; projectlib readme/script; `SEQ-BS2020-002`; `SEQ-CODE-001` | method/no-run boundary, not foundation mechanism | `ALIGN-028`; `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | `blocked_no_run` | require separate PI-authorized executable replication plan before any empirical claim |
| `BGS-EXT-GAP-14` | headline disinflationary QE mechanism | BGS paper claims lines 14-19, 69-83, 1560-1666, 1705-1727 | composite of GK bank/QE channel plus SW/BGS production, investment, price, ZLB, and observable layers | static YAML only; posterior and counterfactual code blocked | `research_claim_not_derivation_closed` | after primitive and executable gates, test whether demand, cost, ZLB, and observable channels support the sign claim |

Gap-map verdict:

```text
BGS_EXTENSION_GAPS_MAPPED_TO_FOUNDATION_AND_CODE_WITNESSES
BGS_BANK_LIQUIDITY_FIRST_SLICE_PARTIAL_PASS
BGS_BANK_SHADOW_VALUE_LINEARIZATION_SECOND_SLICE_PARTIAL_PASS
BGS_BANK_SCALING_RUNTIME_READINESS_BUNDLE_PARTIAL_PASS
CANDIDATE_YAML_LINE_68_SOURCE_CODE_MISMATCH_RECORDED
FULL_BGS_EXTENSION_DERIVATION_NOT_CLOSED
NO_EXECUTABLE_OR_EMPIRICAL_VALIDATION
```
