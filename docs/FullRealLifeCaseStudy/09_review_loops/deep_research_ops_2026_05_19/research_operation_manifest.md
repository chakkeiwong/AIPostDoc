# Research Operation Manifest: Deep Research Operations 2026-05-19

Date: 2026-05-19
Run label: `deep_research_ops_2026_05_19`
Declared budget: up to 150 valid research operations
Current valid research-operation count: 34
Non-counted synthesis/controller artifacts: 2

## Counting Law

This file counts operations, not rows. A row here is valid only if it records a distinct sustained
research operation and cites the artifact produced or materially expanded by that operation.

## Manifest

| operation_id | selected_node | primary_node | operation_type | research_question | sources_or_tools_used | artifact_paths | tick_rows_supported | delta summary | review_target | packet_row_substitution_check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `OP-001` | `CH-BANK-C71-PROOF-01` | `BANK-DEEP-01` | `proposition_proof_operation` | Does C.71's capital-side coefficient grouping follow from first-order expansion? | YAML line 56; Trial-2 banking package; MathDevMCP `check_equality` | `nodes/BANK_DEEP_01_proof_packet.md` | none | C.71 coefficient grouping upgraded to `proved_under_linearization_convention`; chapter readiness delta recorded. | `chapter_package` | Distinct proof operation; no UCB150 packet row counted. |
| `OP-002` | `CH-BANK-C76-OLD-BANKER-01` | `BANK-DEEP-01` | `proposition_proof_operation` | Does C.76 excess-return structure follow from eliminating deposit-stock deviations? | YAML line 66; Trial-2 banking package; MathDevMCP `check_equality` | `nodes/BANK_DEEP_01_proof_packet.md` | none | C.76 balance-sheet substitution upgraded to `proved_under_balance_sheet_substitution`; full law remains assumption-limited. | `chapter_package` | Same artifact file as OP-001 but distinct proof question and MathDevMCP obligation. |
| `OP-003` | `CH-HH-C57-SOURCE-01` | `HH-DEEP-01` | `primitive_derivation_operation` | What does current-trend habit normalization imply for `h/gamma` versus `h gamma`? | YAML lines 27, 29, 30; Trial-2 household package; hand derivation; MathDevMCP attempted check | `nodes/HH_DEEP_01_habit_sdf_packet.md` | none | Habit normalization proof strengthened; C.57 same-variable `h gamma` world rejected generically; SDF sign dependency promoted. | `chapter_package` | Distinct household derivation operation; not packet slicing. |
| `OP-004` | `CH-REAL-INVESTMENT-FOC-01` | `REAL-DEEP-01` | `proposition_proof_operation` | Which real-side coefficient identities can be certified and which remain primitive debt? | YAML lines 20-45, 174-185; Trial-2 real package; MathDevMCP checks | `nodes/REAL_DEEP_01_investment_calvo_packet.md` | none | Capital `k_1` identity certified; investment grouping hand-derived with tool gap; Calvo debt made explicit. | `chapter_package` | Distinct real-side proof operation; not a scorecard or summary. |
| `OP-005` | `TOOL-PROOF-BACKEND-GAP-01` | `REAL-DEEP-01` | `tool_design_harvesting_operation` | What tool capability is needed after rational-expression proof checks fail to encode assumptions? | MathDevMCP check results from OP-003 and OP-004 | `nodes/TOOL_PROOF_BACKEND_GAP_01.md` | none | New MathDevMCP requirement for rational-expression assumption handling and acceptance tests. | `postdoc_substance` | Distinct tool-design operation caused by actual proof attempts. |
| `OP-006` | `CH-DYN-SS-01a-PARAMFUNC-PARITY` | `DYN-DEEP-01` | `mod_badge_operation` | Does the lead broad diagnostic `.mod` branch preserve YAML source calibration, or only text-source parity? | YAML `parafunc` and parameters lines 160-295; `bgs-branch-iter07-b` branch report and `.mod`; bounded source calculation | `nodes/DYN_DEEP_01_paramfunc_badge_packet.md` | none | `iter07-b` remains lead text-source diagnostic but is demoted from source-calibrated status; parameter-function materialization becomes explicit child. | `mod_candidate_promotion` | Distinct badge operation with new source-implied parameter comparison; no UCB150 packet row counted. |
| `OP-007` | `CH-DATA-COV-IMPLEMENT-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | Do YAML shock covariances supply the measurement covariance needed for likelihood readiness? | Final CSV header; MATLAB data script; YAML observables/covariances; Trial-2 data package | `nodes/DATA_OBC_DEEP_01_covariance_contract_packet.md` | none | Structural shock covariance admitted; measurement covariance and likelihood readiness remain blocked with a sharper contract. | `chapter_package` | Distinct contract operation; not a summary of existing data package because it separates shock covariance from measurement covariance. |
| `OP-008` | `CH-OBC-INSPECTOR-01` | `DATA-OBC-DEEP-01` | `diagnostic_mod_operation` | What do existing OBC fixtures prove, and how does the OBC gap affect QE feedback semantics? | YAML constrained metadata, policy/QE equations, `x_bar`; iter09 OBC fixture reports | `nodes/DATA_OBC_DEEP_02_obc_runtime_packet.md` | none | OBC runtime remains blocked, but QE gap dependency is made explicit and OBC fixture worlds are ranked by what they prove. | `mod_candidate_promotion` | Distinct OBC semantic operation; no new `.mod` because fixture coverage exists and runtime semantics are the blocker. |
| `OP-009` | `CH-BANK-C77-BRANCH-PRUNE-01` | `BANK-DEEP-01` | `hypothesis_world_pruning_operation` | Are YAML aggregate C.77 and paper bank-held C.77 generically equivalent under market clearing? | YAML lines 68, 76-77; Trial-2 banking package; prior banking proposition packet; MathDevMCP `check_equality` | `nodes/BANK_DEEP_02_c77_branch_pruning_packet.md` | none | C.77 aggregate-minus-bank-held residual certified; generic alias world rejected unless extra restrictions are admitted. | `chapter_package` | Distinct certified pruning operation; not a restatement of prior C.77 concern. |
| `OP-010` | `TOOL-ASSUMPTION-REWRITE-GAP-02` | `DYN-DEEP-01` | `tool_design_harvesting_operation` | What tool capability is needed when equality assumptions are not applied as proof rewrites? | MathDevMCP checks for SDF rewrite and parameter alias rewrite; certified adjacent identities | `nodes/TOOL_ASSUMPTION_REWRITE_GAP_02.md` | none | Adds MathDevMCP requirement for equality-assumption rewriting and parameter-formula substitution. | `postdoc_substance` | Distinct tool-design operation caused by actual proof attempts; not the same as rational denominator handling. |
| `OP-011` | `CH-HH-EULER-01` | `HH-DEEP-01` | `primitive_derivation_operation` | Can the C.52 recursion be derived from a local marginal-utility recursion, and which return sign is rejected? | YAML line 27; Trial-2 household package; MathDevMCP sign checks | `nodes/HH_DEEP_02_euler_recursion_packet.md` | none | C.52 local Euler recursion upgraded to `proved_under_marginal_utility_proxy_and_return_sign`; opposite return sign rejected with residual `2*rr*(1-a)`. | `chapter_package` | Distinct household derivation operation; it adds a certified Euler proposition rather than repeating habit normalization. |
| `OP-012` | `CH-REAL-CALVO-PRICE-01` / `CH-REAL-CALVO-WAGE-01` | `REAL-DEEP-01` | `proposition_proof_operation` | Which C.67/C.68 Calvo coefficient groupings can be certified without claiming primitive Calvo derivations? | YAML lines 37, 41, 43; Trial-2 real package; MathDevMCP grouping checks | `nodes/REAL_DEEP_02_calvo_grouping_packet.md` | none | C.67 and C.68 local groupings upgraded to certified algebra; resource alias remains blocked by substitution-proof tooling and steady-share debt. | `chapter_package` | Distinct real-side proof operation; adds two certified groupings and preserves primitive Calvo proof debt. |
| `OP-013` | `CH-DYN-SS-01a-PARAMFUNC-PARITY` | `DYN-DEEP-01` | `mod_badge_operation` | How extensive is the parameter mismatch between YAML-implied values and the lead broad `.mod` branch? | YAML `parafunc`; `iter07-b` `.mod` assignments; bounded source calculation | `nodes/DYN_DEEP_02_full_paramfunc_ledger.md` | none | Full parameter ledger shows most branch-required parameters differ from YAML-implied values; zero-placeholder residual demoted to placeholder-only. | `mod_candidate_promotion` | Distinct expansion of OP-006: full parameter inventory, not sample comparison. |
| `OP-014` | `CH-DATA-TRANSFORM-CONTRACT-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | What transformation semantics does the MATLAB script assign to each final CSV variable? | MATLAB script lines 139-242; final CSV header; YAML observables | `nodes/DATA_DEEP_02_transformation_contract_packet.md` | none | Static transformation contract admitted; raw-source parity remains blocked and separate from final CSV observation. | `chapter_package` | Distinct data operation: maps variable semantics and units rather than covariance or shape. |
| `OP-015` | `CH-BANK-C75-SDF-SIGN-01` | `BANK-DEEP-01` | `proposition_proof_operation` | Does the primitive SDF identity imply the YAML-minus C.75 deposit-return sign, and how different is the plus world? | YAML line 64; Trial-2 banking hypothesis tree/proof ledger; MathDevMCP sign checks | `nodes/BANK_DEEP_03_c75_sdf_sign_packet.md` | none | C.75 YAML-minus branch strengthened under local SDF convention; plus-minus equivalence rejected with residual `2*OM*rd`; final typo claim still blocked. | `chapter_package` | Distinct banking operation: sign-world proof and rejected equivalence, not C.71/C.76/C.77 repetition. |
| `OP-016` | `CH-HH-PORTFOLIO-FOC-01` | `HH-DEEP-01` | `primitive_derivation_operation` | Can C.55-C.56 be locally mapped to quadratic portfolio adjustment-cost FOCs, and what still blocks the full household chapter? | YAML lines 34-35; Trial-2 household proof ledger/dictionary; MathDevMCP assumption-rewrite diagnostics | `nodes/HH_DEEP_03_portfolio_budget_boundary_packet.md` | none | Portfolio FOC mapping strengthened; full budget/multiplier derivation remains blocked; equality-assumption rewrite gap reinforced. | `chapter_package` | Distinct household operation: portfolio FOC boundary, not C.52 or habit repetition. |
| `OP-017` | `CH-REAL-MARGINAL-COST-01` | `REAL-DEEP-01` | `proposition_proof_operation` | What local marginal-cost algebra can be certified, and why does it not prove full firm cost minimization? | YAML lines 37-39; Trial-2 real proof ledger/tree; MathDevMCP equality check | `nodes/REAL_DEEP_03_marginal_cost_packet.md` | none | Marginal-cost algebra admitted; full cost-minimization primitive remains blocked; source-parity-implies-primitives shortcut rejected. | `chapter_package` | Distinct real-side operation: certified firm-side local algebra and primitive-boundary update. |
| `OP-018` | `CH-DYN-PARAFUNC-MATERIALIZED-BRANCH-01` | `DYN-DEEP-01` | `diagnostic_mod_operation` | Should the run create a new source-calibrated `.mod` candidate now, or issue a no-mod certificate? | OP-013 parameter ledger; Trial-2 Dynare portfolio ledgers; blocked Dynare status | `nodes/DYN_DEEP_03_materialized_branch_no_mod_certificate.md` | none | No-mod certificate issued: materialized branch child is justified, but creating it now would be local-completion risk without steady vector/closure/OBC/data badge plan. | `mod_candidate_promotion` | Distinct `.mod` governance operation: precise no-mod certificate with missing objects. |
| `OP-019` | `CH-DATA-RAW-PARITY-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | Can raw-source parity be attempted in safe scope, and what exact evidence is missing? | Local source inventory; MATLAB script raw-source reads; Trial-2 data ledgers | `nodes/DATA_DEEP_03_raw_parity_certificate.md` | none | Raw-source parity converted from vague blocker to evidence docket; final CSV witness preserved but production parity blocked. | `chapter_package` | Distinct data operation: raw-source parity certificate, not variable transformation summary. |
| `OP-020` | `CH-OBC-REGIME-INEQUALITY-01` | `DATA-OBC-DEEP-01` | `proposition_proof_operation` | Why is product-zero residual success insufficient for OBC lower-bound semantics? | Trial-2 OBC package/proof ledger; iter09 product fixture; MathDevMCP regime checks | `nodes/OBC_DEEP_03_product_zero_counterexample_packet.md` | none | Product-zero arithmetic pass certified on wrong-branch cases; inequality/regime gate made mandatory for OBC promotion. | `chapter_package` | Distinct OBC proof operation: certified counterexample and badge demotion. |
| `OP-021` | `CH-REAL-CALVO-CITATION-PACKET-01` | `REAL-DEEP-01` | `source_witness_operation` | Is local evidence sufficient to promote C.67/C.68 from grouping algebra to primitive/citation-backed Calvo derivation? | Local repo search; YAML C.67/C.68 witnesses; Trial-2 real package | `nodes/REAL_DEEP_04_calvo_source_availability_packet.md` | none | Calvo primitive/citation promotion blocked pending primary template mapping; grouping algebra remains admitted. | `chapter_package` | Distinct source-availability operation that prevents recognizable-template overclaim. |
| `OP-022` | `CH-HH-SDF-TO-BANKING-01` | `HH-DEEP-01` | `hypothesis_world_pruning_operation` | How does the household SDF convention constrain banking C.75 sign worlds? | OP-011 household Euler packet; OP-015 banking SDF packet; YAML C.75 | `nodes/HH_DEEP_04_sdf_banking_bridge_packet.md` | none | Cross-chapter SDF dependency made explicit; SDF-sign-is-local-notation-only world rejected. | `chapter_package` | Distinct cross-chapter dependency operation. |
| `OP-023` | `CH-REAL-CAPITAL-ACCUMULATION-01` | `REAL-DEEP-01` | `proposition_proof_operation` | What can be certified about normalized capital accumulation, and what remains blocked about the investment-shock coefficient? | YAML lines 45 and 174; Trial-2 real proof ledger; MathDevMCP checks | `nodes/REAL_DEEP_05_capital_accumulation_packet.md` | none | Normalized investment-share identity strengthened; investment-shock coefficient remains blocked pending adjustment-cost primitive. | `chapter_package` | Replacement substantive operation after demoting former OP-023; adds real-side proof boundary. |
| `OP-024` | `CH-DYN-PARAFUNC-DEPENDENCY-GRAPH-01` | `DYN-DEEP-01` | `mod_badge_operation` | What dependency graph must a source-calibrated diagnostic branch materialize before `.mod` generation is honest? | YAML `parafunc`/parameter blocks; OP-013 parameter ledger; OP-018 no-mod certificate | `nodes/DYN_DEEP_04_parafunc_dependency_graph_packet.md` | none | YAML parafunc dependency graph layered for future materializer; source-calibrated branch remains deferred. | `mod_candidate_promotion` | Replacement substantive operation after demoting former OP-024; adds diagnostic branch dependency graph. |
| `OP-025` | `CH-HH-BUDGET-FOC-01` | `HH-DEEP-01` | `source_witness_operation` | Which household primitive budget objects are admitted by the paper source, and what remains blocked? | Paper Appendix C.1 text; YAML household equations; prior household portfolio packet | `nodes/HH_DEEP_05_budget_source_witness_packet.md` | none | Household budget source, end-of-period asset timing, real-return convention, deposit wedge, and portfolio cost source admitted; multiplier/scaling proof remains blocked. | `chapter_package` | Distinct source-witness operation, not a summary row. |
| `OP-026` | `CH-HH-C57-SOURCE-01` | `HH-DEEP-01` | `hypothesis_world_pruning_operation` | Are the `h/gamma` and `h*gamma` C.57 worlds generically equivalent? | Paper C.57 text extraction; YAML C.57; MathDevMCP generic equivalence checks | `nodes/HH_DEEP_06_c57_growth_normalization_adjudication.md` | none | Generic equivalence rejected; final paper-typo claim remains blocked pending rendered visual witness. | `chapter_package` | Distinct C.57 adjudication operation with new proof-obligation evidence. |
| `OP-027` | `CH-REAL-INVESTMENT-PRIMITIVE-01` | `REAL-DEEP-01` | `primitive_derivation_operation` | What investment primitive source evidence and trend-adjusted beta mapping can be certified? | Paper capital-producer source; paper C.58/C.59; YAML investment equations; MathDevMCP beta mapping check | `nodes/REAL_DEEP_06_investment_primitive_source_packet.md` | none | Trend-adjusted beta mapping certified; `phiss` as adjustment-cost curvature source witness strengthened; full investment FOC remains blocked. | `chapter_package` | Distinct primitive-source and proof operation, not OP-023 repetition. |
| `OP-028` | `CH-DATA-MEASUREMENT-COV-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | Does the paper supply a measurement-error policy, and does that admit likelihood readiness? | Paper measurement-error statement; Appendix A equations; YAML observables; final CSV | `nodes/DATA_DEEP_04_measurement_error_policy_packet.md` | none | Measurement-error policy admitted; numeric covariance matrix and likelihood readiness remain blocked. | `chapter_package` | Distinct data contract operation that changes a blocker into a materialization task. |
| `OP-029` | `CH-DATA-OBSERVABLE-ALIGNMENT-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | How do paper, YAML, and final CSV observables align, and what is the auxiliary-column policy? | Paper Appendix A; YAML observables; final CSV header; MATLAB data script | `nodes/DATA_DEEP_05_observable_alignment_packet.md` | none | Paper/YAML eleven-observable match admitted at name level; extra CSV columns classified as auxiliary/index/variants. | `chapter_package` | Distinct observable-alignment operation, not the covariance policy operation. |
| `OP-030` | `CH-DYN-PARAFUNC-MATERIALIZER-01` | `DYN-DEEP-01` | `mod_badge_operation` | What preflight gates block an honest source-calibrated `.mod` candidate after the dependency graph? | `iter07-b` branch report and `.mod`; YAML `parafunc`; OP-013; OP-024 | `nodes/DYN_DEEP_05_materializer_preflight_coverage_packet.md` | none | Materializer preflight specified; no-mod continuation preserved; new `.mod` now pruned as local-completion risk. | `mod_candidate_promotion` | Distinct `.mod` badge/preflight operation, not dependency graph repetition. |
| `OP-031` | `CH-HH-CHAPTER-PACKAGE-01` | `HH-DEEP-01` | `chapter_writing_operation` | Can admitted household packets be assembled into a reader-facing partial chapter section with explicit gate failures? | OP-003, OP-011, OP-016, OP-022, OP-025, OP-026 artifacts | `nodes/HH_DEEP_07_household_partial_chapter_section.md` | none | Partial household chapter section produced; local claims organized with gate statuses; full chapter acceptance still fails. | `chapter_package` | Distinct scholarly chapter-writing operation with claim limits, not controller synthesis. |
| `OP-032` | `CH-BANK-PRIMITIVE-SOURCE-MAP-01` | `BANK-DEEP-01` | `source_witness_operation` | Which banking primitive source objects support C.69-C.77, and where are the live forks? | Paper C.22-C.31 and C.69-C.77 text; YAML banking block and steady-state parafunc | `nodes/BANK_DEEP_04_primitive_source_alignment_packet.md` | none | Banking primitive source map admitted; C.75 and C.77 isolated as live forks; whole-block-unsupported world rejected. | `chapter_package` | Distinct banking source-alignment operation, not repetition of local algebra proofs. |
| `OP-033` | `CH-REAL-CALVO-PRIMARY-SOURCE-01` | `REAL-DEEP-01` | `source_witness_operation` | Can local BGS primary text map price/wage Calvo primitives to C.67/C.68 objects? | Paper price/wage primitive text; paper C.67/C.68 explanation; YAML C.67/C.68 and `kappa` formulas | `nodes/REAL_DEEP_07_calvo_primary_source_mapping_packet.md` | none | Price/wage primary source mapped; exact coefficient derivation still blocked. | `chapter_package` | Distinct Calvo source-mapping operation; not a grouping proof or citation search. |
| `OP-034` | `CH-DATA-MEASUREMENT-COV-MATERIALIZE-01` | `DATA-OBC-DEEP-01` | `data_measurement_contract_operation` | What diagnostic measurement-covariance candidate follows from the final CSV and paper policy? | Final CSV; paper measurement-error policy; bounded `awk` diagnostic | `nodes/DATA_DEEP_06_measurement_covariance_candidate_packet.md` | none | Diagnostic diagonal measurement covariance candidate materialized for eleven observables; likelihood readiness remains blocked. | `chapter_package` | Distinct numeric data-contract operation, not a likelihood claim. |

## Detailed Operation Records

The compact table above is an index. The records below preserve the required research-operation
contract fields. `started_at_or_elapsed` is recorded as an ordered run window because this resumed
session did not inherit reliable wall-clock timestamps for the first five operations.

### OP-001

```yaml
operation_id: OP-001
selected_node: CH-BANK-C71-PROOF-01
primary_node: BANK-DEEP-01
operation_type: proposition_proof_operation
research_question: Does C.71's capital-side coefficient grouping follow from first-order expansion?
started_at_or_elapsed: inherited_run_window_001
sources_or_tools_used: YAML line 56; Trial-2 banking package; MathDevMCP check_equality
work_performed: Isolated the capital-side incentive object and certified the coefficient grouping.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_01_proof_packet.md
tick_rows_supported: []
new_evidence_or_derivation: MathDevMCP certified the C.71 grouping identity.
claim_status_delta: C.71 local grouping moved to proved_under_linearization_convention.
chapter_readiness_delta: Banking chapter gained certified local C.71 algebra.
mod_badge_delta: none
hypothesis_world_delta: BANK-C71-LINEARIZED-FOC strengthened.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It creates a proof object for a disputed banking mechanism equation.
packet_row_substitution_check: distinct proof operation, not a copied UCB150 row.
```

### OP-002

```yaml
operation_id: OP-002
selected_node: CH-BANK-C76-OLD-BANKER-01
primary_node: BANK-DEEP-01
operation_type: proposition_proof_operation
research_question: Does C.76's excess-return structure follow from balance-sheet substitution?
started_at_or_elapsed: inherited_run_window_002
sources_or_tools_used: YAML line 66; Trial-2 banking package; MathDevMCP check_equality
work_performed: Substituted deposit-stock deviations into the old-banker law and certified the residual.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_01_proof_packet.md
tick_rows_supported: []
new_evidence_or_derivation: MathDevMCP certified the C.76 balance-sheet substitution identity.
claim_status_delta: C.76 local transformation moved to proved_under_balance_sheet_substitution.
chapter_readiness_delta: Banking chapter gained certified local C.76 algebra.
mod_badge_delta: none
hypothesis_world_delta: BANK-C76-DEPOSIT-SUBSTITUTION strengthened.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It proves a nontrivial accounting substitution central to the banking chapter.
packet_row_substitution_check: distinct proof operation sharing a packet file but not a packet row.
```

### OP-003

```yaml
operation_id: OP-003
selected_node: CH-HH-C57-SOURCE-01
primary_node: HH-DEEP-01
operation_type: primitive_derivation_operation
research_question: What does current-trend normalization imply for h/gamma versus h*gamma?
started_at_or_elapsed: inherited_run_window_003
sources_or_tools_used: YAML lines 27, 29, 30; Trial-2 household package; hand derivation; MathDevMCP attempted check
work_performed: Derived lagged consumption in current-trend units and compared the two C.57 readings.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_01_habit_sdf_packet.md
tick_rows_supported: []
new_evidence_or_derivation: Current-trend habit normalization supports h/gamma; h*gamma world rejected generically.
claim_status_delta: HH-HABIT-CURRENT-TREND-H/GAMMA strengthened; HH-C57-HGAMMA-SAME-VARIABLE rejected generically.
chapter_readiness_delta: Household chapter gained habit-normalization proof.
mod_badge_delta: none
hypothesis_world_delta: C.57 same-variable h*gamma world pruned except special cases.
tool_requirement_delta: Rational-expression assumption handling need discovered.
review_target: chapter_package
why_this_is_sustained_research: It derives a disputed normalization from primitives rather than copying source text.
packet_row_substitution_check: distinct derivation operation.
```

### OP-004

```yaml
operation_id: OP-004
selected_node: CH-REAL-INVESTMENT-FOC-01
primary_node: REAL-DEEP-01
operation_type: proposition_proof_operation
research_question: Which real-side coefficient identities can be certified and which remain primitive debt?
started_at_or_elapsed: inherited_run_window_004
sources_or_tools_used: YAML lines 20-45, 174-185; Trial-2 real package; MathDevMCP checks
work_performed: Certified the normalized capital k_1 identity and separated investment/Calvo primitive debt.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_01_investment_calvo_packet.md
tick_rows_supported: []
new_evidence_or_derivation: k_1 identity certified; investment grouping derived with tool gap.
claim_status_delta: REAL-CAPITAL-K1 certified; Calvo claims kept as template candidates.
chapter_readiness_delta: Real-side chapter gained certified capital identity.
mod_badge_delta: none
hypothesis_world_delta: Real investment primitive FOC remains child node; Calvo standard-template worlds survive.
tool_requirement_delta: Rational-expression assumption handling need reinforced.
review_target: chapter_package
why_this_is_sustained_research: It adds proof evidence and claim demotions to the real-side chapter.
packet_row_substitution_check: distinct proof operation.
```

### OP-005

```yaml
operation_id: OP-005
selected_node: TOOL-PROOF-BACKEND-GAP-01
primary_node: REAL-DEEP-01
operation_type: tool_design_harvesting_operation
research_question: What tool capability is needed after rational-expression proof checks fail to encode assumptions?
started_at_or_elapsed: inherited_run_window_005
sources_or_tools_used: MathDevMCP check results from OP-003 and OP-004
work_performed: Converted proof-backend assumption failures into an executable MathDevMCP requirement.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/TOOL_PROOF_BACKEND_GAP_01.md
tick_rows_supported: []
new_evidence_or_derivation: none
claim_status_delta: backend failures classified as tool limitations rather than mathematical refutations.
chapter_readiness_delta: none
mod_badge_delta: none
hypothesis_world_delta: none
tool_requirement_delta: Added rational-expression side-condition handling requirement.
review_target: postdoc_substance
why_this_is_sustained_research: It turns actual failed proof attempts into a testable tool-design requirement.
packet_row_substitution_check: distinct tool-design operation generated by proof attempts.
```

### OP-006

```yaml
operation_id: OP-006
selected_node: CH-DYN-SS-01a-PARAMFUNC-PARITY
primary_node: DYN-DEEP-01
operation_type: mod_badge_operation
research_question: Does the lead broad diagnostic .mod branch preserve YAML source calibration, or only text-source parity?
started_at_or_elapsed: resumed_run_window_006
sources_or_tools_used: YAML parafunc and parameter lines 160-295; iter07-b branch report and .mod; bounded source calculation
work_performed: Evaluated source-implied parameter-function values and compared them to iter07-b placeholders.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_01_paramfunc_badge_packet.md
tick_rows_supported: []
new_evidence_or_derivation: Source-implied parameter values differ materially from iter07-b placeholder assignments.
claim_status_delta: iter07-b demoted from possible source-calibrated branch to text-source diagnostic branch.
chapter_readiness_delta: Dynare chapter gained explicit parameter-function promotion gate.
mod_badge_delta: source_calibration_parity set to fail_for_iter07b_placeholders; parameter_function_materialization set to partial_source_evaluated.
hypothesis_world_delta: DYN-W2-ITER07B-SOURCE-CALIBRATED rejected for current branch file.
tool_requirement_delta: Full parameter-function materialization ledger identified as child requirement.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It performs a new source-parameter comparison and changes .mod badge status.
packet_row_substitution_check: not a UCB150 row; new bounded calculation and badge delta.
```

### OP-007

```yaml
operation_id: OP-007
selected_node: CH-DATA-COV-IMPLEMENT-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: Do YAML shock covariances supply the measurement covariance needed for likelihood readiness?
started_at_or_elapsed: resumed_run_window_007
sources_or_tools_used: Final CSV header; MATLAB data script; YAML observables/covariances; Trial-2 data package
work_performed: Separated CSV observables, YAML observables, and structural shock covariance declarations.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_OBC_DEEP_01_covariance_contract_packet.md
tick_rows_supported: []
new_evidence_or_derivation: Structural shock covariance admitted while measurement covariance remains absent.
claim_status_delta: likelihood readiness rejected for current evidence under contract separation.
chapter_readiness_delta: Data chapter gained shock-vs-measurement covariance distinction.
mod_badge_delta: data_contract remains blocked_child_open with sharper reason.
hypothesis_world_delta: DATA-W3 admitted; DATA-W4 blocked.
tool_requirement_delta: measurement_contract_builder requirement added.
review_target: chapter_package
why_this_is_sustained_research: It creates a concrete measurement contract and prevents covariance overclaim.
packet_row_substitution_check: distinct contract operation, not a prior packet row.
```

### OP-008

```yaml
operation_id: OP-008
selected_node: CH-OBC-INSPECTOR-01
primary_node: DATA-OBC-DEEP-01
operation_type: diagnostic_mod_operation
research_question: What do existing OBC fixtures prove, and how does the OBC gap affect QE feedback semantics?
started_at_or_elapsed: resumed_run_window_008
sources_or_tools_used: YAML constrained metadata; policy/QE equations; x_bar; iter09 OBC fixture reports
work_performed: Ranked placeholder/product/max OBC fixtures and tied r-rn to QE feedback.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_OBC_DEEP_02_obc_runtime_packet.md
tick_rows_supported: []
new_evidence_or_derivation: QE feedback depends on the OBC gap in nonzero phi_qe worlds.
claim_status_delta: global r=rn shortcut rejected for constrained-QE semantics.
chapter_readiness_delta: OBC chapter gained QE-gap dependency.
mod_badge_delta: OBC runtime remains blocked; fixture badges separated.
hypothesis_world_delta: OBC-W4-NONZERO-QE-FEEDBACK-GAP expanded as child.
tool_requirement_delta: typed_obc_runtime_inspector requirement added.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It changes OBC branch ranking and downstream mechanism interpretation.
packet_row_substitution_check: distinct semantic operation; no new .mod counted as progress.
```

### OP-009

```yaml
operation_id: OP-009
selected_node: CH-BANK-C77-BRANCH-PRUNE-01
primary_node: BANK-DEEP-01
operation_type: hypothesis_world_pruning_operation
research_question: Are YAML aggregate C.77 and paper bank-held C.77 generically equivalent under market clearing?
started_at_or_elapsed: resumed_run_window_009
sources_or_tools_used: YAML lines 68, 76-77; Trial-2 banking package; prior proposition packet; MathDevMCP check_equality
work_performed: Substituted market-clearing decompositions and certified the aggregate-minus-bank-held residual.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_02_c77_branch_pruning_packet.md
tick_rows_supported: []
new_evidence_or_derivation: MathDevMCP certified the C.77 residual form.
claim_status_delta: generic C.77 alias world rejected unless extra restrictions are admitted.
chapter_readiness_delta: Banking chapter gained certified C.77 non-equivalence.
mod_badge_delta: none
hypothesis_world_delta: BANK-C77-ALIAS-SPECIAL-CASE expanded; generic alias pruned.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It prunes a live banking hypothesis world with a certified symbolic residual.
packet_row_substitution_check: distinct pruning operation.
```

### OP-010

```yaml
operation_id: OP-010
selected_node: TOOL-ASSUMPTION-REWRITE-GAP-02
primary_node: DYN-DEEP-01
operation_type: tool_design_harvesting_operation
research_question: What tool capability is needed when equality assumptions are not applied as proof rewrites?
started_at_or_elapsed: resumed_run_window_010
sources_or_tools_used: MathDevMCP SDF and parameter-alias checks; adjacent certified identities
work_performed: Converted equality-assumption rewrite failures into a separate MathDevMCP requirement.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/TOOL_ASSUMPTION_REWRITE_GAP_02.md
tick_rows_supported: []
new_evidence_or_derivation: none
claim_status_delta: equality-assumption failures classified as tool-encoding gaps.
chapter_readiness_delta: none
mod_badge_delta: none
hypothesis_world_delta: none
tool_requirement_delta: Added assumption-rewrite and parameter-formula substitution requirement.
review_target: postdoc_substance
why_this_is_sustained_research: It harvests a concrete tool gap from proof attempts and supplies acceptance tests.
packet_row_substitution_check: distinct from rational-expression denominator gap.
```

### OP-011

```yaml
operation_id: OP-011
selected_node: CH-HH-EULER-01
primary_node: HH-DEEP-01
operation_type: primitive_derivation_operation
research_question: Can C.52 be derived from a local marginal-utility recursion, and which return sign is rejected?
started_at_or_elapsed: resumed_run_window_011
sources_or_tools_used: YAML line 27; Trial-2 household package; MathDevMCP sign checks
work_performed: Derived the C.52 recursion from a marginal-utility proxy and tested the opposite sign world.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_02_euler_recursion_packet.md
tick_rows_supported: []
new_evidence_or_derivation: Correct-sign recursion certified; opposite sign produces residual 2*rr*(1-a).
claim_status_delta: HH-C52-LOCAL-RECURSION admitted locally; HH-C52-OPPOSITE-RETURN-SIGN rejected except special cases.
chapter_readiness_delta: Household chapter gained certified C.52 local Euler proposition.
mod_badge_delta: none
hypothesis_world_delta: Return-sign branch pruned for C.52.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It adds a new derivation and rejected world, not just a restatement of habit normalization.
packet_row_substitution_check: distinct derivation operation.
```

### OP-012

```yaml
operation_id: OP-012
selected_node: CH-REAL-CALVO-PRICE-01 / CH-REAL-CALVO-WAGE-01
primary_node: REAL-DEEP-01
operation_type: proposition_proof_operation
research_question: Which C.67/C.68 coefficient groupings can be certified without claiming primitive Calvo derivations?
started_at_or_elapsed: resumed_run_window_012
sources_or_tools_used: YAML lines 37, 41, 43; Trial-2 real package; MathDevMCP grouping checks
work_performed: Certified price and wage Phillips-curve coefficient groupings and tested resource-alias proof boundary.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_02_calvo_grouping_packet.md
tick_rows_supported: []
new_evidence_or_derivation: C.67 and C.68 groupings certified; resource alias remains proof-tool/steady-share debt.
claim_status_delta: REAL-C67-LOCAL-GROUPING and REAL-C68-LOCAL-GROUPING admitted locally.
chapter_readiness_delta: Real-side chapter gained two certified local algebraic subclaims.
mod_badge_delta: none
hypothesis_world_delta: primitive Calvo worlds remain blocked; grouping worlds admitted.
tool_requirement_delta: equality-assumption rewrite gap reinforced for resource aliases.
review_target: chapter_package
why_this_is_sustained_research: It adds certified algebra and preserves the primitive derivation boundary.
packet_row_substitution_check: distinct proof operation.
```

### OP-013

```yaml
operation_id: OP-013
selected_node: CH-DYN-SS-01a-PARAMFUNC-PARITY
primary_node: DYN-DEEP-01
operation_type: mod_badge_operation
research_question: How extensive is the parameter mismatch between YAML-implied values and the lead broad .mod branch?
started_at_or_elapsed: resumed_run_window_013
sources_or_tools_used: YAML parafunc; iter07-b .mod assignments; bounded source calculation
work_performed: Compared branch-required parameters against source-implied YAML values.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_02_full_paramfunc_ledger.md
tick_rows_supported: []
new_evidence_or_derivation: Full parameter mismatch ledger produced; most branch values differ from YAML source values.
claim_status_delta: iter07-b source-calibrated world rejected more strongly.
chapter_readiness_delta: Dynare chapter gained full materialized-branch child requirement.
mod_badge_delta: source_calibration_parity fail; residual demoted to placeholder-only.
hypothesis_world_delta: DYN-W3-YAML-PARAFUNC-MATERIALIZED-BRANCH expanded.
tool_requirement_delta: yaml_parafunc_materializer requirement added.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It creates a full parameter comparison artifact and changes promotion badge evidence.
packet_row_substitution_check: full inventory expansion, not sample-row atomization.
```

### OP-014

```yaml
operation_id: OP-014
selected_node: CH-DATA-TRANSFORM-CONTRACT-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: What transformation semantics does the MATLAB script assign to each final CSV variable?
started_at_or_elapsed: resumed_run_window_014
sources_or_tools_used: MATLAB script lines 139-242; final CSV header; YAML observables
work_performed: Built a static transformation contract mapping CSV variables to script transformations and YAML statuses.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_02_transformation_contract_packet.md
tick_rows_supported: []
new_evidence_or_derivation: Variable-level transformation classes and units/scales identified from script witnesses.
claim_status_delta: static script contract admitted; raw-source parity still blocked.
chapter_readiness_delta: Data chapter gained reader-facing transformation semantics.
mod_badge_delta: data_contract strengthened but likelihood readiness still blocked.
hypothesis_world_delta: raw parity separated from final CSV witness and static script contract.
tool_requirement_delta: script_to_measurement_contract_extractor requirement added.
review_target: chapter_package
why_this_is_sustained_research: It adds new source semantics for every final variable rather than reshuffling prior data facts.
packet_row_substitution_check: one coherent contract operation, not one row per variable.
```

### OP-015

```yaml
operation_id: OP-015
selected_node: CH-BANK-C75-SDF-SIGN-01
primary_node: BANK-DEEP-01
operation_type: proposition_proof_operation
research_question: Does the primitive SDF identity imply the YAML-minus C.75 deposit-return sign, and how different is the plus world?
started_at_or_elapsed: resumed_run_window_015
sources_or_tools_used: YAML line 64; Trial-2 banking hypothesis tree/proof ledger; MathDevMCP sign checks
work_performed: Certified the direct negative SDF contribution and the plus-minus residual.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_03_c75_sdf_sign_packet.md
tick_rows_supported: []
new_evidence_or_derivation: OM*(-rd) = -OM*rd and plus-minus residual 2*OM*rd certified.
claim_status_delta: C.75 YAML-minus branch strengthened; plus-equals-minus world rejected generically.
chapter_readiness_delta: Banking chapter gained stronger C.75 sign branch evidence.
mod_badge_delta: none
hypothesis_world_delta: BANK-C75-PLUS-EQUALS-MINUS rejected; final typo claim still blocked.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It adds certified sign-world pruning for a core banking equation.
packet_row_substitution_check: distinct proof operation, not a repetition of prior banking packets.
```

### OP-016

```yaml
operation_id: OP-016
selected_node: CH-HH-PORTFOLIO-FOC-01
primary_node: HH-DEEP-01
operation_type: primitive_derivation_operation
research_question: Can C.55-C.56 be locally mapped to quadratic portfolio adjustment-cost FOCs, and what still blocks the full household chapter?
started_at_or_elapsed: resumed_run_window_016
sources_or_tools_used: YAML lines 34-35; Trial-2 household proof ledger/dictionary; MathDevMCP assumption-rewrite diagnostics
work_performed: Built local portfolio-cost FOC mapping and recorded the primitive-budget boundary.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_03_portfolio_budget_boundary_packet.md
tick_rows_supported: []
new_evidence_or_derivation: C.55-C.56 mapped to marginal portfolio-cost equations; proof backend limitation recorded.
claim_status_delta: HH-PORTFOLIO-COST-MAPPED strengthened; full HH budget FOC remains blocked.
chapter_readiness_delta: Household chapter gained local portfolio FOC subclaims.
mod_badge_delta: none
hypothesis_world_delta: HH-C55-C56-NO-YAML-COUNTERPART remains rejected under YAML mapping.
tool_requirement_delta: equality-assumption rewrite requirement reinforced.
review_target: chapter_package
why_this_is_sustained_research: It adds a new household subclaim and explicitly preserves the primitive derivation boundary.
packet_row_substitution_check: distinct household FOC boundary operation.
```

### OP-017

```yaml
operation_id: OP-017
selected_node: CH-REAL-MARGINAL-COST-01
primary_node: REAL-DEEP-01
operation_type: proposition_proof_operation
research_question: What local marginal-cost algebra can be certified, and why does it not prove full firm cost minimization?
started_at_or_elapsed: resumed_run_window_017
sources_or_tools_used: YAML lines 37-39; Trial-2 real proof ledger/tree; MathDevMCP equality check
work_performed: Certified a marginal-cost algebraic rewrite and stated the firm cost-minimization boundary.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_03_marginal_cost_packet.md
tick_rows_supported: []
new_evidence_or_derivation: MathDevMCP certified local marginal-cost algebra.
claim_status_delta: REAL-MC-YAML-LOCAL-ALGEBRA admitted; full cost-minimization primitive remains blocked.
chapter_readiness_delta: Real-side chapter gained another local firm-side proposition.
mod_badge_delta: none
hypothesis_world_delta: REAL-SOURCE-PARITY-IMPLIES-PRIMITIVES rejected.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It adds certified algebra and rejects a source-parity shortcut.
packet_row_substitution_check: distinct real-side proof operation.
```

### OP-018

```yaml
operation_id: OP-018
selected_node: CH-DYN-PARAFUNC-MATERIALIZED-BRANCH-01
primary_node: DYN-DEEP-01
operation_type: diagnostic_mod_operation
research_question: Should the run create a new source-calibrated .mod candidate now, or issue a no-mod certificate?
started_at_or_elapsed: resumed_run_window_018
sources_or_tools_used: OP-013 parameter ledger; Trial-2 Dynare portfolio ledgers; blocked Dynare status
work_performed: Wrote no-mod certificate with exact missing objects before a source-calibrated branch would be honest.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_03_materialized_branch_no_mod_certificate.md
tick_rows_supported: []
new_evidence_or_derivation: no-mod certificate identifies dependency graph, steady vector, closure, OBC, data, and badge-plan prerequisites.
claim_status_delta: create-now materialized branch rejected as local-completion risk.
chapter_readiness_delta: Dynare chapter gained explicit next-branch gate.
mod_badge_delta: implementation-ready remains rejected; materialized-branch child expanded.
hypothesis_world_delta: DYN-W3A-CREATE-NOW-WITHOUT-STEADY-VECTOR rejected.
tool_requirement_delta: diagnostic_mod_candidate_planner requirement added.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It makes the `.mod` candidate decision auditable and prevents false progress.
packet_row_substitution_check: coherent no-mod certificate, not a summary row.
```

### OP-019

```yaml
operation_id: OP-019
selected_node: CH-DATA-RAW-PARITY-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: Can raw-source parity be attempted in safe scope, and what exact evidence is missing?
started_at_or_elapsed: resumed_run_window_019
sources_or_tools_used: local source inventory; MATLAB script raw-source reads; Trial-2 data ledgers
work_performed: Audited local source availability against script raw-source requirements and wrote a parity certificate.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_03_raw_parity_certificate.md
tick_rows_supported: []
new_evidence_or_derivation: exact missing raw files and live/vintage FRED requirements identified.
claim_status_delta: raw-source parity blocked_not_attempted_in_safe_scope; final CSV witness remains admitted.
chapter_readiness_delta: data chapter gained raw-parity evidence docket.
mod_badge_delta: likelihood readiness remains blocked.
hypothesis_world_delta: DATA-W5-PRODUCTION-RAW-PARITY blocked with requirements.
tool_requirement_delta: raw_source_parity_harness requirement added.
review_target: chapter_package
why_this_is_sustained_research: It transforms a data blocker into a precise reproducibility docket.
packet_row_substitution_check: distinct data-contract operation.
```

### OP-020

```yaml
operation_id: OP-020
selected_node: CH-OBC-REGIME-INEQUALITY-01
primary_node: DATA-OBC-DEEP-01
operation_type: proposition_proof_operation
research_question: Why is product-zero residual success insufficient for OBC lower-bound semantics?
started_at_or_elapsed: resumed_run_window_020
sources_or_tools_used: Trial-2 OBC package/proof ledger; iter09 product fixture; MathDevMCP regime checks
work_performed: Certified product-zero branch assignments and recorded wrong-branch counterexample logic.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/OBC_DEEP_03_product_zero_counterexample_packet.md
tick_rows_supported: []
new_evidence_or_derivation: product-zero residual pass shown under branch assignments that can violate max-rule inequality.
claim_status_delta: product-zero residual success cannot promote OBC runtime.
chapter_readiness_delta: OBC chapter gained certified counterexample for inequality gate.
mod_badge_delta: product_zero_arithmetic pass_static; inequality_semantics and OBC_runtime remain blocked.
hypothesis_world_delta: product-only OBC world remains diagnostic only.
tool_requirement_delta: complementarity_counterexample_checker requirement added.
review_target: chapter_package
why_this_is_sustained_research: It adds certified arithmetic explaining an implementation promotion veto.
packet_row_substitution_check: distinct OBC proof/counterexample operation.
```

### OP-021

```yaml
operation_id: OP-021
selected_node: CH-REAL-CALVO-CITATION-PACKET-01
primary_node: REAL-DEEP-01
operation_type: source_witness_operation
research_question: Is local evidence sufficient to promote C.67/C.68 from grouping algebra to primitive/citation-backed Calvo derivation?
started_at_or_elapsed: resumed_run_window_021
sources_or_tools_used: local repo search; YAML C.67/C.68 witnesses; Trial-2 real package
work_performed: Audited local evidence for primary Calvo template mapping and wrote promotion boundary.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_04_calvo_source_availability_packet.md
tick_rows_supported: []
new_evidence_or_derivation: local evidence lacks primary coefficient template mapping for BGS C.67/C.68.
claim_status_delta: Calvo primitive/citation promotion blocked_pending_primary_template_mapping.
chapter_readiness_delta: Real-side chapter gains exact Calvo evidence requirement.
mod_badge_delta: none
hypothesis_world_delta: recognizable-Calvo-implies-admission shortcut rejected.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It audits source availability and prevents a template-label overclaim.
packet_row_substitution_check: distinct source-witness operation, not another grouping proof.
```

### OP-022

```yaml
operation_id: OP-022
selected_node: CH-HH-SDF-TO-BANKING-01
primary_node: HH-DEEP-01
operation_type: hypothesis_world_pruning_operation
research_question: How does the household SDF convention constrain banking C.75 sign worlds?
started_at_or_elapsed: resumed_run_window_022
sources_or_tools_used: OP-011 household Euler packet; OP-015 banking SDF packet; YAML C.75
work_performed: Built a cross-chapter SDF dependency bridge.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_04_sdf_banking_bridge_packet.md
tick_rows_supported: []
new_evidence_or_derivation: household return-sign sensitivity and banking C.75 sign sensitivity are linked.
claim_status_delta: SDF-sign-is-local-notation-only rejected.
chapter_readiness_delta: Household and banking chapters gain explicit dependency map.
mod_badge_delta: none
hypothesis_world_delta: HH-SDF-RATIO-MINUS-DEPOSIT strengthened; paper-plus C.75 remains source debt.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It creates a new cross-block dependency rather than another local proof.
packet_row_substitution_check: distinct cross-chapter operation.
```

### OP-023

```yaml
operation_id: OP-023
selected_node: CH-REAL-CAPITAL-ACCUMULATION-01
primary_node: REAL-DEEP-01
operation_type: proposition_proof_operation
research_question: What can be certified about normalized capital accumulation, and what remains blocked about the investment-shock coefficient?
started_at_or_elapsed: resumed_run_window_023_replacement
sources_or_tools_used: YAML lines 45 and 174; Trial-2 real proof ledger; MathDevMCP checks
work_performed: Certified normalized investment-share identity and recorded capital-law rewrite boundary.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_05_capital_accumulation_packet.md
tick_rows_supported: []
new_evidence_or_derivation: k_1*gamma = gamma-(1-delta) certified under YAML definition.
claim_status_delta: normalized investment share strengthened; investment-shock coefficient remains blocked.
chapter_readiness_delta: Real-side chapter gains stronger capital accumulation subclaim.
mod_badge_delta: none
hypothesis_world_delta: full investment-shock coefficient branch remains child node.
tool_requirement_delta: equality-assumption rewrite gap reinforced.
review_target: chapter_package
why_this_is_sustained_research: It adds a certified capital-law subclaim and preserves the primitive boundary.
packet_row_substitution_check: replacement substantive operation, not synthesis artifact.
```

### OP-024

```yaml
operation_id: OP-024
selected_node: CH-DYN-PARAFUNC-DEPENDENCY-GRAPH-01
primary_node: DYN-DEEP-01
operation_type: mod_badge_operation
research_question: What dependency graph must a source-calibrated diagnostic branch materialize before .mod generation is honest?
started_at_or_elapsed: resumed_run_window_024_replacement
sources_or_tools_used: YAML parafunc/parameter blocks; OP-013 parameter ledger; OP-018 no-mod certificate
work_performed: Built layered dependency graph for YAML parameter-function materialization.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_04_parafunc_dependency_graph_packet.md
tick_rows_supported: []
new_evidence_or_derivation: dependency layers for monetary/growth, real-side, banking, and OBC/QE objects specified.
claim_status_delta: source-calibrated branch remains deferred until dependency graph can be materialized.
chapter_readiness_delta: Dynare chapter gains materializer-ready dependency graph.
mod_badge_delta: parameter_function_materialization upgraded from partial values to dependency-graph-ready.
hypothesis_world_delta: DYN-W3B-CREATE-AFTER-DEPENDENCY-GRAPH strengthened.
tool_requirement_delta: yaml_parafunc_materializer behavior specified.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It adds concrete branch-building structure without creating a misleading .mod.
packet_row_substitution_check: replacement substantive operation, not synthesis artifact.
```

### OP-025

```yaml
operation_id: OP-025
selected_node: CH-HH-BUDGET-FOC-01
primary_node: HH-DEEP-01
operation_type: source_witness_operation
research_question: Which household primitive budget objects are admitted by the paper source, and what remains blocked?
started_at_or_elapsed: resumed_run_window_025
sources_or_tools_used: paper Appendix C.1 text lines 2268-2325; YAML household equations; prior household portfolio packet
work_performed: Built household budget source witness packet and separated admitted timing/return/cost objects from multiplier/scaling blockers.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_05_budget_source_witness_packet.md
tick_rows_supported: []
new_evidence_or_derivation: source witness for household budget, end-of-period stocks, real returns, deposit wedge, and quadratic portfolio costs admitted.
claim_status_delta: HH-BUDGET-SOURCE-EXISTS and HH-ASSET-TIMING-END-OF-PERIOD admitted; HH-FULL-MULTIPLIER-DERIVATION remains blocked.
chapter_readiness_delta: Household chapter gains primitive budget source and asset timing evidence.
mod_badge_delta: none
hypothesis_world_delta: HH-C55-C56-PORTFOLIO-COST-ORIGIN strengthened; full scaling proof remains child node.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It reads the primitive source and converts a vague budget blocker into admitted and blocked components.
packet_row_substitution_check: distinct source-witness operation.
```

### OP-026

```yaml
operation_id: OP-026
selected_node: CH-HH-C57-SOURCE-01
primary_node: HH-DEEP-01
operation_type: hypothesis_world_pruning_operation
research_question: Are the h/gamma and h*gamma C.57 worlds generically equivalent?
started_at_or_elapsed: resumed_run_window_026
sources_or_tools_used: paper C.57 text extraction; YAML C.57; MathDevMCP generic equivalence checks
work_performed: Compared source worlds and recorded generic non-equivalence while blocking final typo certainty.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_06_c57_growth_normalization_adjudication.md
tick_rows_supported: []
new_evidence_or_derivation: MathDevMCP did not certify h/gamma == h*gamma or reciprocal coefficient equivalence under generic assumptions.
claim_status_delta: generic equivalence rejected; paper-typo certainty remains blocked pending rendered equation review.
chapter_readiness_delta: Household chapter gains sharper C.57 claim limits.
mod_badge_delta: none
hypothesis_world_delta: HH-C57-EQUIVALENT-NORMALIZATIONS rejected generically.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It prunes a hypothesis world with proof-obligation evidence while preserving visual-source uncertainty.
packet_row_substitution_check: distinct C.57 adjudication operation.
```

### OP-027

```yaml
operation_id: OP-027
selected_node: CH-REAL-INVESTMENT-PRIMITIVE-01
primary_node: REAL-DEEP-01
operation_type: primitive_derivation_operation
research_question: What investment primitive source evidence and trend-adjusted beta mapping can be certified?
started_at_or_elapsed: resumed_run_window_027
sources_or_tools_used: paper capital-producer source; paper C.58/C.59; YAML investment equations; MathDevMCP beta mapping check
work_performed: Built source packet tying capital-producer adjustment-cost primitive to YAML coefficient form and certified betabar*gamma mapping.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_06_investment_primitive_source_packet.md
tick_rows_supported: []
new_evidence_or_derivation: beta*gamma^(-sig_c)*gamma = beta*gamma^(1-sig_c) certified under gamma != 0.
claim_status_delta: trend-adjusted beta mapping certified; phiss/S'' source witness strengthened; full investment FOC remains blocked.
chapter_readiness_delta: Real-side chapter gains primitive investment source link and exact remaining derivation debt.
mod_badge_delta: none
hypothesis_world_delta: source-parity-implies-full-investment-primitive remains rejected.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It adds primitive-source evidence plus certified algebra rather than repeating capital accumulation.
packet_row_substitution_check: distinct real-side derivation operation.
```

### OP-028

```yaml
operation_id: OP-028
selected_node: CH-DATA-MEASUREMENT-COV-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: Does the paper supply a measurement-error policy, and does that admit likelihood readiness?
started_at_or_elapsed: resumed_run_window_028
sources_or_tools_used: paper measurement-error statement lines 780-783; Appendix A measurement equations; YAML observables; final CSV
work_performed: Converted absent-measurement-covariance blocker into paper-sourced policy witness plus numeric matrix blockers.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_04_measurement_error_policy_packet.md
tick_rows_supported: []
new_evidence_or_derivation: measurement-error policy admitted for non-FFR observables and scaled FFR exception.
claim_status_delta: DATA-MEASUREMENT-ERROR-POLICY-ABSENT rejected; numeric covariance matrix remains blocked.
chapter_readiness_delta: Data chapter gains executable measurement-covariance materialization task.
mod_badge_delta: none
hypothesis_world_delta: DATA-LIKELIHOOD-READY remains rejected under current evidence.
tool_requirement_delta: measurement_contract_builder needs policy-to-matrix step.
review_target: chapter_package
why_this_is_sustained_research: It changes a major likelihood blocker from missing policy to precise materialization debt.
packet_row_substitution_check: distinct data contract operation.
```

### OP-029

```yaml
operation_id: OP-029
selected_node: CH-DATA-OBSERVABLE-ALIGNMENT-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: How do paper, YAML, and final CSV observables align, and what is the auxiliary-column policy?
started_at_or_elapsed: resumed_run_window_029
sources_or_tools_used: paper Appendix A; YAML observables; final CSV header; MATLAB data construction script
work_performed: Built observable alignment packet and classified final CSV extras as auxiliary/index/variants rather than model observables.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_05_observable_alignment_packet.md
tick_rows_supported: []
new_evidence_or_derivation: paper/YAML eleven-observable count admitted at name level; final CSV auxiliary columns classified.
claim_status_delta: final CSV extra columns rejected as silent model observables without additional contract.
chapter_readiness_delta: Data chapter gains paper-YAML-CSV observable alignment.
mod_badge_delta: none
hypothesis_world_delta: DATA-FINAL-CSV-ALL-COLUMNS-OBSERVABLES rejected.
tool_requirement_delta: measurement_contract_builder needs observable_role field.
review_target: chapter_package
why_this_is_sustained_research: It produces a new observable contract needed for reader-facing data exposition.
packet_row_substitution_check: distinct observable-alignment operation.
```

### OP-030

```yaml
operation_id: OP-030
selected_node: CH-DYN-PARAFUNC-MATERIALIZER-01
primary_node: DYN-DEEP-01
operation_type: mod_badge_operation
research_question: What preflight gates block an honest source-calibrated .mod candidate after the dependency graph?
started_at_or_elapsed: resumed_run_window_030
sources_or_tools_used: iter07-b branch report and .mod; YAML parafunc; OP-013; OP-024
work_performed: Built materializer preflight coverage packet and reaffirmed no-mod continuation.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DYN_DEEP_05_materializer_preflight_coverage_packet.md
tick_rows_supported: []
new_evidence_or_derivation: materializer preflight table links syntax/count/timing, source parameters, dependency order, steady vector, OBC, data, and likelihood gates.
claim_status_delta: new .mod candidate now pruned as local-completion risk; materializer-first path strengthened.
chapter_readiness_delta: Dynare chapter gains preflight coverage and no-mod continuation.
mod_badge_delta: source_calibrated_mod remains failed/blocked; materializer_preflight_ready admitted.
hypothesis_world_delta: DYN-NEW-MOD-CANDIDATE-NOW pruned.
tool_requirement_delta: diagnostic_mod_candidate_planner preflight schema added.
review_target: mod_candidate_promotion
why_this_is_sustained_research: It prevents premature .mod creation while specifying the next honest branch-building gate.
packet_row_substitution_check: distinct mod-badge/preflight operation.
```

### OP-031

```yaml
operation_id: OP-031
selected_node: CH-HH-CHAPTER-PACKAGE-01
primary_node: HH-DEEP-01
operation_type: chapter_writing_operation
research_question: Can admitted household packets be assembled into a reader-facing partial chapter section with explicit gate failures?
started_at_or_elapsed: resumed_run_window_031
sources_or_tools_used: OP-003, OP-011, OP-016, OP-022, OP-025, OP-026 artifacts
work_performed: Wrote partial household chapter section with admitted claims, blocked claims, economic interpretation, and chapter-gate table.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/HH_DEEP_07_household_partial_chapter_section.md
tick_rows_supported: []
new_evidence_or_derivation: no new primitive proof; new scholarly synthesis converts admitted operations into self-contained chapter prose with claim gates.
claim_status_delta: household section promoted to partial_chapter_section_candidate, not full chapter acceptance.
chapter_readiness_delta: Household chapter gains reader-facing partial exposition and explicit thesis-gate failures.
mod_badge_delta: none
hypothesis_world_delta: none
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It creates thesis-useful exposition from admitted operations and records why the full chapter still fails.
packet_row_substitution_check: distinct chapter-writing operation; not a controller log or stop certificate.
```

### OP-032

```yaml
operation_id: OP-032
selected_node: CH-BANK-PRIMITIVE-SOURCE-MAP-01
primary_node: BANK-DEEP-01
operation_type: source_witness_operation
research_question: Which banking primitive source objects support C.69-C.77, and where are the live forks?
started_at_or_elapsed: resumed_run_window_032
sources_or_tools_used: paper C.22-C.31 and C.69-C.77 text; YAML banking block and steady-state parafunc
work_performed: Built primitive-source alignment table for banking equations and isolated live C.75/C.77 forks.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/BANK_DEEP_04_primitive_source_alignment_packet.md
tick_rows_supported: []
new_evidence_or_derivation: source map from bank balance sheet, incentive constraint, value recursion, old-bank law, and new-bank law to YAML/linearized objects.
claim_status_delta: BANK-C69-C76-HAVE-PRIMITIVE-ROOTS admitted; BANK-WHOLE-BLOCK-UNSUPPORTED rejected.
chapter_readiness_delta: Banking chapter gains primitive source map with C.75/C.77 forks isolated.
mod_badge_delta: none
hypothesis_world_delta: BANK-C77-PAPER-BANK-HELD-SOURCE strengthened; BANK-C77-YAML-AGGREGATE-RUNTIME-CHOICE remains live.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It reads source primitive sections and maps them to the banking chapter, reducing unresolved forks.
packet_row_substitution_check: distinct source-alignment operation.
```

### OP-033

```yaml
operation_id: OP-033
selected_node: CH-REAL-CALVO-PRIMARY-SOURCE-01
primary_node: REAL-DEEP-01
operation_type: source_witness_operation
research_question: Can local BGS primary text map price/wage Calvo primitives to C.67/C.68 objects?
started_at_or_elapsed: resumed_run_window_033
sources_or_tools_used: paper price/wage primitive text; paper C.67/C.68 explanation; YAML C.67/C.68 and kappa formulas
work_performed: Built local primary-source map from Calvo price/wage primitives to YAML and linearized objects.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/REAL_DEEP_07_calvo_primary_source_mapping_packet.md
tick_rows_supported: []
new_evidence_or_derivation: BGS price/wage primary source mapped to zeta, indexation, Kimball/markup, MRS, and kappa objects.
claim_status_delta: primary source existence admitted; exact kappa/kappa_w derivation remains blocked.
chapter_readiness_delta: Real-side chapter moves from primary source missing to coefficient derivation blocked.
mod_badge_delta: none
hypothesis_world_delta: recognizable-Calvo shortcut remains rejected.
tool_requirement_delta: none
review_target: chapter_package
why_this_is_sustained_research: It uses local source text to refine the Calvo frontier from source search to coefficient derivation.
packet_row_substitution_check: distinct source-mapping operation.
```

### OP-034

```yaml
operation_id: OP-034
selected_node: CH-DATA-MEASUREMENT-COV-MATERIALIZE-01
primary_node: DATA-OBC-DEEP-01
operation_type: data_measurement_contract_operation
research_question: What diagnostic measurement-covariance candidate follows from the final CSV and paper policy?
started_at_or_elapsed: resumed_run_window_034
sources_or_tools_used: final CSV; paper measurement-error policy; bounded awk diagnostic
work_performed: Computed sample variances for eleven paper/YAML observables and applied the paper policy including FFR extra scaling.
artifact_paths:
  - docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/DATA_DEEP_06_measurement_covariance_candidate_packet.md
tick_rows_supported: []
new_evidence_or_derivation: diagnostic diagonal measurement covariance entries materialized from 187 final-CSV observations.
claim_status_delta: DATA-MEASUREMENT-COVARIANCE-DIAGNOSTIC-CANDIDATE admitted; likelihood readiness remains rejected.
chapter_readiness_delta: Data chapter gains numeric candidate with explicit non-production limits.
mod_badge_delta: none
hypothesis_world_delta: DATA-POLICY-BUT-NO-NUMERIC-COVARIANCE pruned for diagnostic final CSV scope.
tool_requirement_delta: measurement_policy_to_covariance_builder gets concrete expected output.
review_target: chapter_package
why_this_is_sustained_research: It performs a bounded diagnostic calculation and records exact claim limits.
packet_row_substitution_check: distinct numeric data-contract operation.
```

## Non-Counted Synthesis / Controller Artifacts

Claude review round 2 rejected counting the following artifacts as deep research operations. They
remain useful synthesis/controller artifacts, but they do not increase the valid operation count.

### NC-001

```yaml
artifact_id: NC-001
former_operation_id: OP-023
artifact_type: synthesis_controller_artifact
artifact_path: docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/ATLAS_DEEP_01_cross_block_dependency_packet.md
reason_not_counted: aggregates and organizes prior operation results; does not add new source evidence, derivation, proof, diagnostic badge, or tool-design acceptance test beyond synthesis.
use: may guide Phase 10 partial/frontier synthesis.
```

### NC-002

```yaml
artifact_id: NC-002
former_operation_id: OP-024
artifact_type: synthesis_controller_artifact
artifact_path: docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_2026_05_19/nodes/TOOL_DEEP_01_acceptance_test_synthesis.md
reason_not_counted: consolidates harvested tool requirements; useful backlog but not a new substantive research/tool operation.
use: may guide future MCP subplans.
```
