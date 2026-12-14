# BGS Derivation Obligation Ledger

Date: 2026-05-30
Micro-step: `MS06 derivation obligation ledger`
Corpus: `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`

## Authority Boundary

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

This ledger records derivation obligations for the current 68-unit Step 0 foundation substrate. It
does not certify a full foundation model, a literature review, prose readiness, executable
validation, or the serious DSGE 100-200 displayed source-grounded equation/derivation-unit target.
Rows marked `summary_obligation_recorded_expand_before_prose`, `extension_mapping_obligation_recorded`,
or `method_mapping_obligation_recorded_no_run` are intentionally not promoted to reader-facing
derivations.

## Metadata

| Field | Value |
| --- | --- |
| Project | AI-PostDoc BGS foundation substrate |
| Foundation package path | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/` |
| Date | 2026-05-30 |
| Primary foundation id | `PF-BGS-001` |
| Review artifact | `09_reviews/ms06_derivation_obligation_ledger_gate.md` |
| Review target | `bgs_step0_ms06_derivation_obligation_ledger_review` |
| Prior local prerequisites | `MS01_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS02_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS03_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS04_ACCEPTED_LOCAL_PREREQUISITE_ONLY`; `MS05_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| Source-equation basis | `source_equation_inventory.md` |
| Notation basis | `source_grounded_notation_contract.md` |
| Step 0 derivation basis | `08_foundation_model/derivation_unit_ledger.md`; `08_foundation_model/foundation_derivation_notes.md` |
| Obligation count recorded here | 68 |
| Serious foundation target status | `not_full_100_200_unit_foundation_package` |

## Status Vocabulary

| status | meaning |
| --- | --- |
| `derived_for_step0_local` | The Step 0 derivation notes derive or reconstruct the source equation enough for the local benchmark substrate. |
| `summary_obligation_recorded_expand_before_prose` | The source equation is inventoried and necessary, but only summarized in Step 0; reader-facing foundation prose requires expanded derivation. |
| `source_argument_obligation_recorded` | The row records a source claim/condition rather than a derivable equation; prose must cite the exact source and cannot count it as algebra. |
| `extension_mapping_obligation_recorded` | The row maps SW, GK2011, or BGS extension equations to the primary GK2013 foundation; it is not the primary economic derivation. |
| `method_mapping_obligation_recorded_no_run` | The row maps OBC/filtering/computation method sources and remains no-run. |
| `blocked_no_run_obligation_recorded` | The row records a forbidden executable/posterior path and cannot be used as executable validation. |

## Derivation Obligation Rows

Reserved `foundation_equation_id` values are audit IDs only. They do not authorize displayed
equations in reader-facing prose until this ledger, the notation contract, and the
`foundation_substrate_block_gate` are accepted.

| derivation_obligation_id | source_equation_id | foundation_equation_id | source_unit_id | derivation_type | required_steps | current_status | completed_or_pointer | blocker_if_full_foundation | notation_link_status | code_alignment_or_certificate | anti_padding_verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `DER-DU-001` | `SEQ-BGS-001` | `FND-EQ-DU-001` | `DU-001` | `extension_mapping` | Confirm BGS composition claim and map BGS to GK/SW boundary. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Expand only in extension map, not primary foundation. | resolved by `NOT-BGS-001` | `ALIGN-001` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-002` | `SEQ-BGS-002` | `FND-EQ-DU-002` | `DU-002` | `extension_mapping` | Confirm Appendix C composition and map target model components. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Expand only in extension map, not primary foundation. | resolved by `NOT-BGS-001` | `ALIGN-001` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-003` | `SEQ-GK2013-001` | `FND-EQ-DU-003` | `DU-003` | `benchmark_primitive` | State utility, identify marginal utility objects, preserve habit and labor curvature. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block A | Needs full TeX derivation before foundation prose. | resolved by MS05 | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-004` | `SEQ-GK2013-002` | `FND-EQ-DU-004` | `DU-004` | `constraint_or_budget_identity` | Transcribe budget constraint and preserve timing for deposits/transfers. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block A | Needs full TeX derivation before foundation prose. | resolved by MS05 | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-005` | `SEQ-GK2013-003` | `FND-EQ-DU-005` | `DU-005` | `first_order_condition` | Derive labor FOC from utility and budget wedge. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block A | Needs full TeX derivation before foundation prose. | resolved by MS05 | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-006` | `SEQ-GK2013-004` | `FND-EQ-DU-006` | `DU-006` | `first_order_condition` | Derive saving Euler and define household SDF timing. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block A | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-007` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-007` | `SEQ-GK2013-005` | `FND-EQ-DU-007` | `DU-007` | `equilibrium_condition` | Map private-security payoff, price, quality shock, and depreciation terms. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block B | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-008` | `SEQ-GK2013-006` | `FND-EQ-DU-008` | `DU-008` | `equilibrium_condition` | Map consol/long-bond payoff to bond return. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block B | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-006` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-009` | `SEQ-GK2013-007` | `FND-EQ-DU-009` | `DU-009` | `constraint_or_budget_identity` | Derive bank balance sheet from asset holdings, net worth, and deposits. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block B | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-002` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-010` | `SEQ-GK2013-008` | `FND-EQ-DU-010` | `DU-010` | `equilibrium_condition` | Derive net-worth law from risky asset returns and deposit repayment. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block B | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-010` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-011` | `SEQ-GK2013-009` | `FND-EQ-DU-011` | `DU-011` | `benchmark_primitive` | Define banker objective and link continuation value to net worth. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block C | Expand objective recursion before reader-facing foundation prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-012` | `SEQ-GK2013-010` | `FND-EQ-DU-012` | `DU-012` | `constraint_or_budget_identity` | Derive incentive constraint from divertible private and government-bond assets. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-013` | `SEQ-GK2013-011` | `FND-EQ-DU-013` | `DU-013` | `transformation_or_normalization` | Define augmented bank discount factor from household SDF and shadow net-worth value. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-009` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-014` | `SEQ-GK2013-012` | `FND-EQ-DU-014` | `DU-014` | `first_order_condition` | Derive private-security excess-return FOC under incentive constraint. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-015` | `SEQ-GK2013-013` | `FND-EQ-DU-015` | `DU-015` | `first_order_condition` | Derive government-bond excess-return FOC under weaker divertibility. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-005` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-016` | `SEQ-GK2013-014` | `FND-EQ-DU-016` | `DU-016` | `transformation_or_normalization` | Divide/compare GK2013 FOCs to obtain relative excess-return relation. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-005` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-017` | `SEQ-GK2013-015` | `FND-EQ-DU-017` | `DU-017` | `constraint_or_budget_identity` | Derive binding adjusted portfolio/leverage restriction. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block D | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-018` | `SEQ-GK2013-016` | `FND-EQ-DU-018` | `DU-018` | `transformation_or_normalization` | Derive leverage elasticity expression for `phi_t`. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block D | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-019` | `SEQ-GK2013-017` | `FND-EQ-DU-019` | `DU-019` | `transformation_or_normalization` | Link marginal value of net worth to banker value recursion. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block D | Expand value-recursion derivation before prose. | resolved by MS05 | `ALIGN-009` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-020` | `SEQ-GK2013-018` | `FND-EQ-DU-020` | `DU-020` | `equilibrium_condition` | Aggregate individual bank restriction into aggregate bank constraint. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block D | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-021` | `SEQ-GK2013-019` | `FND-EQ-DU-021` | `DU-021` | `equilibrium_condition` | Derive aggregate net-worth motion from survivor returns and entrant transfers. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block D | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-010` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-022` | `SEQ-GK2013-020` | `FND-EQ-DU-022` | `DU-022` | `constraint_or_budget_identity` | State central-bank balance sheet for private securities and bonds. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block E | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-023` | `SEQ-GK2013-021` | `FND-EQ-DU-023` | `DU-023` | `equilibrium_condition` | Derive private-security market clearing with central-bank purchases. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block E | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-024` | `SEQ-GK2013-022` | `FND-EQ-DU-024` | `DU-024` | `equilibrium_condition` | Derive bond market clearing with central-bank purchases. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block E | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-025` | `SEQ-GK2013-023` | `FND-EQ-DU-025` | `DU-025` | `equilibrium_condition` | Combine market clearing and bank constraint to obtain QE purchase-effect inequality. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block E | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-026` | `SEQ-GK2013-024` | `FND-EQ-DU-026` | `DU-026` | `transformation_or_normalization` | Use relative excess-return relation to compare private versus government-bond purchases. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block C/E | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-005` | `NOT_PADDING_DERIVES_TRANSFORMATION` |
| `DER-DU-027` | `SEQ-GK2013-025` | `FND-EQ-DU-027` | `DU-027` | `source_argument` | Record slack-versus-binding LSAP neutrality claim and required citation. | `source_argument_obligation_recorded` | `foundation_derivation_notes.md` Block E | Cannot be counted as algebra; prose must cite source argument directly. | resolved by MS05 | `NO_DIRECT_GK2013_CODE_LOCAL_BGS_STATIC_ALIGNMENT_ONLY` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-028` | `SEQ-GK2013-026` | `FND-EQ-DU-028` | `DU-028` | `first_order_condition` | Derive household direct security-holding FOCs from transaction-cost budget. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block F | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-013` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-029` | `SEQ-GK2013-027` | `FND-EQ-DU-029` | `DU-029` | `equilibrium_condition` | Derive total private-security and bond market clearing with household holdings. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block F | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-030` | `SEQ-GK2013-028` | `FND-EQ-DU-030` | `DU-030` | `constraint_or_budget_identity` | Explain household-holding modification to bank constraint/purchase effect. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block F | Expand algebra before reader-facing prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-031` | `SEQ-GK2013-029` | `FND-EQ-DU-031` | `DU-031` | `benchmark_primitive` | State production function and source timing. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block G | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-014` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-032` | `SEQ-GK2013-030` | `FND-EQ-DU-032` | `DU-032` | `first_order_condition` | Derive labor demand/marginal product wage relation. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block G | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-014` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-033` | `SEQ-GK2013-031` | `FND-EQ-DU-033` | `DU-033` | `equilibrium_condition` | Derive profit/capital payoff entering private-security return. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block G | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-034` | `SEQ-GK2013-032` | `FND-EQ-DU-034` | `DU-034` | `equilibrium_condition` | State capital accumulation with quality shock and depreciation. | `derived_for_step0_local` | `foundation_derivation_notes.md` Block G | Needs full TeX derivation before foundation prose. | resolved by MS05 | `ALIGN-015` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-035` | `SEQ-GK2013-033` | `FND-EQ-DU-035` | `DU-035` | `benchmark_primitive` | Record capital-producer objective and adjustment-cost primitive. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand objective and FOC before prose. | resolved by MS05 | `ALIGN-016` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-036` | `SEQ-GK2013-034` | `FND-EQ-DU-036` | `DU-036` | `first_order_condition` | Derive investment/Tobin-Q relation from capital-producer problem. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand FOC before reader-facing prose. | resolved by MS05 | `ALIGN-016` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-037` | `SEQ-GK2013-035` | `FND-EQ-DU-037` | `DU-037` | `benchmark_primitive` | Record Calvo retail pricing equations and price-dispersion objects. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand pricing recursion before prose. | resolved by MS05 | `ALIGN-017` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-038` | `SEQ-GK2013-036` | `FND-EQ-DU-038` | `DU-038` | `constraint_or_budget_identity` | Record government budget with debt and intermediation costs. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand fiscal timing before prose. | resolved by MS05 | `ALIGN-018` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-039` | `SEQ-GK2013-037` | `FND-EQ-DU-039` | `DU-039` | `policy_rule` | Record Taylor rule baseline and policy-rate timing. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand policy-rule notation before prose. | resolved by MS05 | `ALIGN-019` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-040` | `SEQ-GK2013-038` | `FND-EQ-DU-040` | `DU-040` | `equilibrium_condition` | Record Fisher relation linking nominal and real rates. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand timing before prose. | resolved by MS05 | `ALIGN-007` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-041` | `SEQ-GK2013-039` | `FND-EQ-DU-041` | `DU-041` | `policy_rule` | Record LSAP fraction rule for crisis asset purchases. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand policy process before prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-042` | `SEQ-GK2013-040` | `FND-EQ-DU-042` | `DU-042` | `constraint_or_budget_identity` | Record resource constraint and resource-cost term. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand closure before prose. | resolved by MS05 | `ALIGN-020` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-043` | `SEQ-GK2013-041` | `FND-EQ-DU-043` | `DU-043` | `equilibrium_condition` | Record private-security supply relation. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand source mapping before prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-044` | `SEQ-GK2013-042` | `FND-EQ-DU-044` | `DU-044` | `equilibrium_condition` | Record fixed long-term government bond supply condition. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand source mapping before prose. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-045` | `SEQ-GK2013-043` | `FND-EQ-DU-045` | `DU-045` | `equilibrium_condition` | Record labor market clearing condition. | `summary_obligation_recorded_expand_before_prose` | `foundation_derivation_notes.md` Block G | Expand source mapping before prose. | resolved by MS05 | `ALIGN-014` | `NOT_PADDING_RECONSTRUCTS_BENCHMARK` |
| `DER-DU-046` | `SEQ-SW2007-001` | `FND-EQ-DU-046` | `DU-046` | `extension_mapping` | Map SW resource constraint to BGS macro backbone. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-020` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-047` | `SEQ-SW2007-002` | `FND-EQ-DU-047` | `DU-047` | `extension_mapping` | Map SW consumption Euler to BGS household/macro block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-008` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-048` | `SEQ-SW2007-003` | `FND-EQ-DU-048` | `DU-048` | `extension_mapping` | Map SW investment equation to BGS investment block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-016` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-049` | `SEQ-SW2007-004` | `FND-EQ-DU-049` | `DU-049` | `extension_mapping` | Map SW capital value relation to BGS return/Q block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-004` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-050` | `SEQ-SW2007-005` | `FND-EQ-DU-050` | `DU-050` | `extension_mapping` | Map SW production/utilization/capital block to BGS nonfinancial block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-014`; `ALIGN-015` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-051` | `SEQ-SW2007-006` | `FND-EQ-DU-051` | `DU-051` | `extension_mapping` | Map SW price Phillips curve to BGS price-setting block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-017` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-052` | `SEQ-SW2007-007` | `FND-EQ-DU-052` | `DU-052` | `extension_mapping` | Map SW wage Phillips curve to BGS wage block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-021` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-053` | `SEQ-SW2007-008` | `FND-EQ-DU-053` | `DU-053` | `policy_rule_extension_mapping` | Map SW Taylor rule to BGS notional rule extension. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-019` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-054` | `SEQ-SW2007-009` | `FND-EQ-DU-054` | `DU-054` | `measurement_mapping` | Map SW measurement equations to BGS observable system. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Not primary foundation; expand only in extension map. | resolved by MS05 | `ALIGN-022` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-055` | `SEQ-GK2011-001` | `FND-EQ-DU-055` | `DU-055` | `lineage_mapping` | Map GK2011 bank-leverage equations as mechanism ancestry. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block C/D | Lineage only; cannot displace GK2013 primary. | resolved by MS05 | `ALIGN-003` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-056` | `SEQ-GK2011-002` | `FND-EQ-DU-056` | `DU-056` | `lineage_mapping` | Map GK2011 credit-policy equations as central-bank intermediation ancestry. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block E | Lineage only; cannot displace GK2013 primary. | resolved by MS05 | `ALIGN-012` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-057` | `SEQ-BGS-003` | `FND-EQ-DU-057` | `DU-057` | `code_alignment_witness` | Map BGS bank block to GK-style bank mechanism and YAML static witness. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-003-ALIGN-010` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-058` | `SEQ-BGS-004` | `FND-EQ-DU-058` | `DU-058` | `policy_rule_extension_mapping` | Map BGS policy/ZLB/QE/liquidity block to primary and method sources. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-019`; `ALIGN-012`; `ALIGN-023` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-059` | `SEQ-BGS-005` | `FND-EQ-DU-059` | `DU-059` | `extension_mapping` | Map BGS nonfinancial linearized block to SW backbone. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-008`; `ALIGN-016`; `ALIGN-017`; `ALIGN-021` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-060` | `SEQ-BGS-006` | `FND-EQ-DU-060` | `DU-060` | `extension_mapping` | Map BGS financial linearized block to GK bank block. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-003-ALIGN-010` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-061` | `SEQ-BGS-007` | `FND-EQ-DU-061` | `DU-061` | `policy_rule_extension_mapping` | Map BGS ZLB max/constrained-rate operator to YAML OBC hook. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension/no-run method only. | resolved by MS05 | `ALIGN-024` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-062` | `SEQ-BGS-008` | `FND-EQ-DU-062` | `DU-062` | `measurement_mapping` | Map BGS QE-to-GDP scaling and observables to YAML witness. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-012`; `ALIGN-022` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-063` | `SEQ-BGS-009` | `FND-EQ-DU-063` | `DU-063` | `shock_process_mapping` | Map BGS shock/process block to YAML shock witness. | `extension_mapping_obligation_recorded` | `foundation_derivation_notes.md` Block H | Project extension only; not primary derivation. | resolved by MS05 | `ALIGN-025` | `NOT_PADDING_ALIGNS_CODE` |
| `DER-DU-064` | `SEQ-GI2015-001` | `FND-EQ-DU-064` | `DU-064` | `solution_method_condition` | Record GI2015 OBC M1/M2 method relation as comparator, not economic foundation. | `method_mapping_obligation_recorded_no_run` | `08_foundation_model/derivation_unit_ledger.md` method row | No Dynare/OccBin run; method layer only. | resolved by MS05 | `ALIGN-026` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-065` | `SEQ-BS2020-001` | `FND-EQ-DU-065` | `DU-065` | `solution_method_condition` | Record Boehl-Strobel ZLB spell representation as method lineage. | `method_mapping_obligation_recorded_no_run` | `08_foundation_model/derivation_unit_ledger.md` method row | No pydsge/ZLB solve or likelihood run. | resolved by MS05 | `ALIGN-027` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-066` | `SEQ-BS2020-002` | `FND-EQ-DU-066` | `DU-066` | `estimation_or_likelihood_component` | Record EnKF update as likelihood/filter method lineage. | `method_mapping_obligation_recorded_no_run` | `08_foundation_model/derivation_unit_ledger.md` method row | No likelihood/filter execution. | resolved by MS05 | `ALIGN-028` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-067` | `SEQ-BOEHL2021-001` | `FND-EQ-DU-067` | `DU-067` | `solution_method_condition` | Record closed-form OBC computation as pydsge method lineage. | `method_mapping_obligation_recorded_no_run` | `08_foundation_model/derivation_unit_ledger.md` method row | No pydsge/OBC computation run. | resolved by MS05 | `ALIGN-027` | `NOT_PADDING_MAPS_SOURCE_EQUATION` |
| `DER-DU-068` | `SEQ-CODE-001` | `FND-EQ-DU-068` | `DU-068` | `estimation_or_likelihood_component` | Record forbidden MCMC/posterior/extraction path as no-run alignment witness. | `blocked_no_run_obligation_recorded` | `executable_code_registry.md`; `foundation_to_code_alignment.md` | Cannot certify executable validation or posterior/likelihood claims. | resolved by MS05 | `ALIGN-029`; `NO_RUN_BGS_MS02_2026_05_30` | `NOT_PADDING_ALIGNS_CODE` |

## Minimum Floors

| floor | measured_value | pass_fail | evidence |
| --- | ---: | --- | --- |
| current MS04 source-equation rows with derivation obligations | 68/68 | PASS_FOR_MS06_LOCAL | `DER-DU-001` through `DER-DU-068`. |
| obligations linked to source-equation IDs | 68/68 | PASS | Each row resolves to `source_equation_inventory.md`. |
| obligations linked to notation contract | 68/68 | PASS | Each row uses source-equation notation resolved by MS05. |
| obligations with code alignment or no-code/no-run reason | 68/68 | PASS | `ALIGN-*` or no-run/static certificate recorded. |
| obligations with explicit anti-padding verdict | 68/68 | PASS | Imported from `08_foundation_model/derivation_unit_ledger.md`. |
| obligations fully reader-facing-derivable today | 28/68 | BLOCKED_FOR_FOUNDATION_PROSE | Only `derived_for_step0_local` rows are derivation-ready locally; summarized/extension/method rows need expansion or must stay out of primary prose. |
| serious DSGE 100-200 unit target | 68/100 minimum | BLOCKED_FOR_FULL_FOUNDATION | Current substrate cannot certify full foundation readiness. |

## Anti-Padding Control

The 68 rows are counted only because each maps a source equation, reconstructs a benchmark element,
records a necessary transformation, maps an extension/source lineage, or blocks a forbidden
executable path. This ledger must not be expanded by algebraic splitting, repeated restatement, or
method/procedure padding. New rows require a source ID, exact source equation/location, notation
IDs, derivation role, code alignment or no-run reason, necessity explanation, and anti-padding
verdict.

## Displayed Equation Permission

No displayed equation may enter `foundation_chapters.tex`, thesis foundation prose, literature
review prose, model reconstruction, or Snapshot prose unless it resolves to:

- an accepted `source_equation_id` in MS04;
- accepted notation rows in MS05;
- a derivation obligation row here;
- accepted `foundation_substrate_block_gate`;
- and later audit-grounding and scholarly-exposition reviews.

Rows with `summary_obligation_recorded_expand_before_prose`, `extension_mapping_obligation_recorded`,
`method_mapping_obligation_recorded_no_run`, `source_argument_obligation_recorded`, or
`blocked_no_run_obligation_recorded` may not be presented as fully derived primary benchmark
equations without expansion or explicit non-primary/no-run framing.

## MS06 Verdict

```text
MS06_DERIVATION_OBLIGATION_LEDGER_LOCAL_PREREQUISITE_READY_FOR_REVIEW
```

This local verdict does not authorize the foundation substrate block gate until Claude review
accepts this micro-step. Even if review accepts, the certification scope remains:

```text
Certification scope: local prerequisite only.
Blocked downstream targets: literature-review prose, foundation prose, model reconstruction,
thesis synthesis, Snapshot authorization, executable validation, benchmark-completion claims,
product-capability claims.
Required next frontier: continue within MS01-MS06 substrate block.
```

## MS06D Accepted Explanatory Delta Overlay

Date: 2026-05-31

This base MS06 derivation-obligation ledger contains the original 68 accepted obligations. The
accepted MS06D explanatory delta adds 38 GK2013 derivation obligations without rewriting the
historical 68-row close record:

```text
ms06_derivation_obligation_ledger_delta_2026_05_31.md
```

Accepted delta review:

```text
09_reviews/explanatory_derivation_delta_review.md
09_reviews/explanatory_derivation_delta_round_01_accept.md
```

For the MS06G substrate-gate rerun, the accepted derivation-obligation substrate is:

| component | rows | status |
| --- | ---: | --- |
| base MS06 derivation-obligation ledger | 68 | `MS06_ACCEPTED_LOCAL_PREREQUISITE_ONLY` |
| accepted MS06D GK2013 explanatory delta | 38 | `EXPLANATORY_DERIVATION_DELTA_ACCEPTED_AS_SUBSTRATE_ONLY` |
| candidate MS06G derivation-obligation substrate | 106 | `READY_FOR_FOUNDATION_SUBSTRATE_BLOCK_GATE_RERUN` |

The delta obligations are `DER-DU-069` through `DER-DU-106`. They remain substrate only until the
MS06G foundation substrate block gate rerun accepts or blocks the aggregate package.
