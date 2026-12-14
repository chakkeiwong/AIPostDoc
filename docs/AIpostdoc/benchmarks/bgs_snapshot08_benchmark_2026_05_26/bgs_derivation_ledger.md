# BGS Snapshot 08 Benchmark Derivation Ledger

Date: 2026-05-27

Benchmark lane: BGS failed-case benchmark

Derivation substrate inherited from:

```text
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/derivation_obligation_ledger.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/derivation_obligation_review.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/baseline_derivation_notes.md
docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/bgs_extension_derivation_notes.md
```

Authority status: audit substrate only. This ledger does not authorize model reconstruction,
foundation prose, Snapshot 08 prose, BGS correctness claims, local execution claims,
executable-alignment claims, BGS benchmark success, or AI-PostDoc product-capability acceptance.

Benchmark primary foundation:

```text
BGS-PF-001 = Guerrieri-Iacoviello OccBin New Keynesian ZLB/OBC spine
```

## Benchmark Derivation Rows

| derivation_obligation_id | benchmark_source_equation_id | inherited_source_equation_id | foundation_equation_id | benchmark_role | notation_ids | code_alignment_id_or_certificate | derivation_type | required_steps | status | completed_derivation_location | blocker_if_incomplete | transformation_or_terms_dropped |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| DER-001 | BGS-SEQ-001 | SEQ-001 | FEQ-NK-001 | primary-core | NOT-001, NOT-002, NOT-003 | no direct code block in inspected `model_dnk`; preference shock caveat via BGS-CB-001/BGS-CODE-001 | direct_transcription | Explain AR(1) discount/preference shock and distinguish from BGS/SW risk-premium shock. | pending | N/A | No accepted benchmark prose or derivation display yet; row may not be displayed until closed. | None. |
| DER-002 | BGS-SEQ-002 | SEQ-002 | FEQ-NK-002 | primary-core | NOT-001, NOT-004, NOT-005, NOT-006 | BGS-CB-001 | notation_change | Derive/read Euler in gross and code-log forms; state expectation timing and inflation conversion. | complete | `baseline_derivation_notes.md#der-002--feq-nk-002-euler-condition` | N/A | Code expression is log/exponential representation of source condition. |
| DER-003 | BGS-SEQ-003 | SEQ-003 | FEQ-NK-003 | primary-core | NOT-007, NOT-008, NOT-009, NOT-010 | BGS-CB-002 | notation_change | Map `Equations.tex` Phillips curve to code equation 8 and define price markup sign. | complete | `baseline_derivation_notes.md#der-003--feq-nk-003-price-phillips-curve` | N/A | Shock term omitted in code equation as inspected; must be stated. |
| DER-004 | BGS-SEQ-004 | SEQ-004 | FEQ-NK-004 | primary-core | NOT-005, NOT-007, NOT-011, NOT-012, NOT-013 | BGS-CB-003 | notation_change | Reconcile GI gross Taylor rule, `Equations.tex` rule, and `dnk.mod` smoothed `rnot` rule. | complete | `baseline_derivation_notes.md#der-004--feq-nk-004-notional-taylor-rule` | N/A | GI Section 5 paper rule is simpler than companion code. |
| DER-005 | BGS-SEQ-005 | SEQ-005 | FEQ-NK-005 | primary-core | NOT-005, NOT-012 | BGS-CB-004 | direct_transcription | Explain slack-regime equality between actual and notional rates. | complete | `baseline_derivation_notes.md#der-005--feq-nk-005-slack-regime-equality` | N/A | None. |
| DER-006 | BGS-SEQ-006 | SEQ-006 | FEQ-NK-006 | primary-core | NOT-005, NOT-012, NOT-014 | BGS-CB-005 | simplification | Explain why gross lower bound `R_t=max(Z_t,1)` appears as net/log `r=0` in constrained code. | complete | `baseline_derivation_notes.md#der-006--feq-nk-006-binding-lower-bound` | N/A | Gross-to-net/log transformation. |
| DER-007 | BGS-SEQ-007 | SEQ-007 | FEQ-NK-007 | primary-core | NOT-005, NOT-012, NOT-014, NOT-015 | BGS-CB-006 | extension | Explain OccBin M1/M2 switch conditions and why this is not the same as an unconstrained linear rule. | complete | `baseline_derivation_notes.md#der-007--feq-nk-007-obc-regime-switch` | N/A | Code threshold caveat retained. |
| DER-008 | BGS-SEQ-008 | SEQ-008 | FEQ-NK-008 | primary-core | NOT-016, NOT-017, NOT-018, NOT-019 | BGS-CB-007 | notation_change | Map resource constraint in `Equations.tex` to `dnk.mod` equation 1; define level/log variables. | complete | `baseline_derivation_notes.md#der-008--feq-nk-008-resource-constraint` | N/A | Simplified textbook equation remains blocked. |
| DER-009 | BGS-SEQ-009 | SEQ-009 | FEQ-NK-009 | primary-core | NOT-011, NOT-018, NOT-020, NOT-021 | BGS-CB-008 | notation_change | Map production/factor-price equations to code equations 5-7. | complete | `baseline_derivation_notes.md#der-009--feq-nk-009-production-and-factor-prices` | N/A | None. |
| DER-010 | BGS-SEQ-010 | SEQ-010 | FEQ-QE-001 | extension | NOT-005, NOT-007, NOT-011, NOT-013, NOT-022 | no benchmark code-block witness; cited-source-only Sims-Wu row; no-code/no-run/cited-not-run caveat | extension | Show Sims-Wu policy rule as extension of primary notional-rate rule; identify added output-growth response. | pending | N/A | No Sims-Wu code inspected; not baseline. | Extension-only; not baseline. |
| DER-011 | BGS-SEQ-011 | SEQ-011 | FEQ-QE-002 | extension | NOT-005, NOT-012, NOT-014, NOT-023 | no benchmark code-block witness; cited-source-only Sims-Wu row; no-code/no-run/cited-not-run caveat | extension | Map Sims-Wu ZLB Eq. (3.3) to primary lower-bound object and identify reserves/deposit distinction. | pending | N/A | No Sims-Wu code inspected; reserves/deposit split remains extension-only. | Adds reserves/deposit split absent from primary. |
| DER-012 | BGS-SEQ-012 | SEQ-012 | FEQ-QE-003 | extension | NOT-024, NOT-025, NOT-026, NOT-027 | no benchmark code-block witness; cited-source-only Sims-Wu row; no-code/no-run/cited-not-run caveat | extension | Explain central bank balance sheet and why it is absent from primary NK/OBC baseline. | pending | N/A | Need asset-pricing notation reconciliation before prose. | Adds central bank reserves and bond holdings. |
| DER-013 | BGS-SEQ-013 | SEQ-013 | FEQ-QE-004 | extension | NOT-025, NOT-026, NOT-028 | no benchmark code-block witness; cited-source-only Sims-Wu row; no-code/no-run/cited-not-run caveat | extension | Explain exogenous QE AR(1) process and relation to BGS AR(2) processes. | pending | N/A | No code alignment for Sims-Wu. | AR(1) vs AR(2) difference. |
| DER-014 | BGS-SEQ-014 | SEQ-014 | FEQ-QE-005 | extension | NOT-007, NOT-011, NOT-025, NOT-028, NOT-029 | no benchmark code-block witness; cited-source-only Sims-Wu row; no-code/no-run/cited-not-run caveat | extension | Derive/compare endogenous QE feedback rule to Taylor-rule bracket and BGS Appendix I. | pending | N/A | Need exact citation in BGS Appendix I and no code. | Extension active only at ZLB. |
| DER-015 | BGS-SEQ-015 | SEQ-015 | FEQ-SW-001 | extension | NOT-011, NOT-016, NOT-030 | no benchmark code-block witness; cited-source-only Smets-Wouters row; no-code/no-run/cited-not-run caveat | extension | Explain SW resource constraint as medium-scale extension beyond primary simple NK baseline. | pending | N/A | No executable SW code inspected. | SW has utilization/exogenous spending terms. |
| DER-016 | BGS-SEQ-016 | SEQ-016 | FEQ-SW-002 | extension | NOT-001, NOT-004, NOT-005, NOT-007, NOT-031 | no benchmark code-block witness; cited-source-only Smets-Wouters row; no-code/no-run/cited-not-run caveat | extension | Explain habit Euler coefficients and map to BGS C.52; avoid deriving from memory. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-016--der-019-habitgrowth-normalization` | Full primitive growth-normalized habit derivation remains open; C.52 source witness alone is not enough. | Habit/growth normalization must be explicit. |
| DER-017 | BGS-SEQ-017 | SEQ-017 | FEQ-SW-003 | extension | NOT-017, NOT-032, NOT-033 | no benchmark code-block witness; cited-source-only Smets-Wouters row; no-code/no-run/cited-not-run caveat | extension | Explain investment Euler and Tobin-Q role. | pending | N/A | No executable SW code inspected. | Medium-scale extension. |
| DER-018 | BGS-SEQ-018 | SEQ-018 | FEQ-SW-004 | extension | NOT-005, NOT-007, NOT-011, NOT-034, NOT-035 | no benchmark code-block witness; cited-source-only Smets-Wouters row; no-code/no-run/cited-not-run caveat | extension | Explain SW price/wage/policy block and map to BGS real/nominal equations. | pending | N/A | Need source-specific sign/timing audit. | Medium-scale extension. |
| DER-019 | BGS-SEQ-019 | SEQ-019 | FEQ-BGS-001 | project-mapping | NOT-001, NOT-004, NOT-031, NOT-036 | BGS-CODE-003 partial YAML consumption Euler witness; cited-not-run/no-run caveat | extension | Map BGS utility/C.52 to SW habit Euler and primary Euler baseline. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-016--der-019-habitgrowth-normalization` | C.52 is source-grounded, but utility-to-linearized-equation growth normalization and RANK/H2M split remain unproved. | BGS RANK/H2M code split and habit scaling. |
| DER-020 | BGS-SEQ-020 | SEQ-020 | FEQ-BGS-002 | project-mapping | NOT-005, NOT-007, NOT-011, NOT-012, NOT-014, NOT-037 | BGS-CB-009, BGS-CB-010; cited-not-run/no-run caveat | extension | Map BGS policy rule and OBC representation to primary GI lower-bound regime. | complete_for_source_to_foundation_mapping | `bgs_extension_derivation_notes.md#der-020--feq-bgs-002--seq-020-policy-and-obc-mapping` | N/A | Adds smoothing, output-gap level/growth, spread feedback, and source/YAML lower-bound representation; no pydsge runtime semantics certified. |
| DER-021 | BGS-SEQ-021 | SEQ-021 | FEQ-BGS-003 | project-mapping | NOT-038, NOT-039 | BGS-CB-011; cited-not-run/no-run caveat | extension | Explain CBL AR(1) and relation to bank constraint easing. | pending | N/A | Needs banking extension context. | Project-specific liquidity. |
| DER-022 | BGS-SEQ-022 | SEQ-022 | FEQ-BGS-004 | project-mapping | NOT-025, NOT-026, NOT-028 | BGS-CB-012; cited-not-run/no-run caveat | extension | Explain BGS exogenous QE AR(2) rules and code mappings. | complete_for_source_to_code_mapping | `bgs_extension_derivation_notes.md#der-022--feq-bgs-004--seq-022-exogenous-qe-ar2-mapping` | N/A | AR(2), GDP share scaling; no runtime or posterior claim certified. |
| DER-023 | BGS-SEQ-023 | SEQ-023 | FEQ-BGS-005 | project-mapping | NOT-005, NOT-012, NOT-025, NOT-026, NOT-028, NOT-029 | BGS-CB-012; cited-not-run/no-run caveat | extension | Map BGS endogenous QE rules to Sims-Wu Eq. (5.1) and primary ZLB/notional gap. | complete_for_source_to_foundation_mapping_with_code_caveat | `bgs_extension_derivation_notes.md#der-023--feq-bgs-005--seq-023-endogenous-qe-mapping` | N/A | Uses `((r-rn)-rho(r(-1)-rn(-1)))/(1-rho)` notional gap; YAML coefficient normalization caveat remains. |
| DER-024 | BGS-SEQ-024 | SEQ-024 | FEQ-BGS-006 | project-mapping | NOT-024, NOT-026, NOT-040, NOT-041, NOT-042 | BGS-CODE-003 banking block; cited-not-run/no-run caveat | extension | Derive BGS balance sheet and incentive-constraint objects from BGS Appendix C primitives and GK-style logic. | blocked_after_source_reinspection | `bgs_extension_derivation_notes.md#der-024-banking-primitive-derivation` | Banking source/YAML witnesses exist, but full primitive/page/timing/domain derivation remains missing. | Banking extension, not baseline. |

## Status Ledger

| status group | count | rows | interpretation |
| --- | --- | --- | --- |
| complete baseline/source-level rows | 8 | DER-002 through DER-009 | usable only within source/code caveats; not BGS correctness |
| complete project mapping with caveat | 3 | DER-020, DER-022, DER-023 | source-to-foundation/code mapping evidence only; no runtime/posterior claim |
| pending rows | 10 | DER-001, DER-010 through DER-015, DER-017, DER-018, DER-021 | do not authorize displayed equations or prose |
| blocked rows | 3 | DER-016, DER-019, DER-024 | precise blockers must be preserved before any prose/model reconstruction |

## Displayed Equation Permission

No displayed equation may enter `bgs_human_readable_foundation_exposition.tex`,
`thesis_snapshot_08.tex`, or any reader-facing thesis/foundation prose unless its derivation row is
complete for the intended claim scope and later audit-grounding and reader-facing exposition gates
accept the use.

Pending rows do not authorize prose. Blocked rows explicitly veto prose that presents the equation
as established. Complete baseline rows do not certify BGS QE, banking, pydsge runtime behavior,
likelihood, posterior, or product capability.

## Inherited Review Status

| inherited artifact | inherited verdict | benchmark use | limitation |
| --- | --- | --- | --- |
| `derivation_obligation_ledger.md` | blocking derivation substrate | row source of truth | cannot certify benchmark micro-step without MS06 review |
| `derivation_obligation_review.md` | `ACCEPT_AS_BLOCKING_SUBSTRATE` | confirms obligations are identified | does not certify derivations complete |
| `baseline_derivation_notes.md` | support artifact | closes baseline rows DER-002 through DER-009 for source-level presentation | does not close BGS/SW/QE/banking extensions |
| `bgs_extension_derivation_notes.md` | support artifact | closes or blocks named project-extension rows | no runtime, posterior, or BGS correctness certification |

## Minimum Floors

| floor | measured_value | verdict | evidence |
| --- | --- | --- | --- |
| accepted MS04 derivation IDs resolved | 24/24 | PASS | DER-001 through DER-024 |
| accepted MS04 source equations mapped | 24/24 | PASS | BGS-SEQ-001 through BGS-SEQ-024 |
| accepted MS05 notation IDs present on derivation rows | 24/24 rows | PASS | notation column |
| code alignment or no-code/no-run caveat present | 24/24 | PASS_WITH_CAVEATS | code/certificate column |
| incomplete rows with blockers or pending explanations | 13/13 | PASS | pending and blocked row fields |
| blocked derivations preserved | 3/3 | PASS | DER-016, DER-019, DER-024 |
| prose/Snapshot authorization claims | 0 | PASS | authority boundary and displayed-equation permission |

## Prose And Model-Reconstruction Scope Control

This ledger does not authorize foundation chapters, Snapshot 08, or unconstrained model
reconstruction. MS07 may proceed only as a scoped reconstruction micro-step that preserves the
row-level statuses and blockers recorded here. Reasons:

- derivation rows include pending and blocked extension/project obligations;
- complete rows are scoped to source-level or mapping claims, not runtime correctness;
- code rows retain cited-not-run/no-run caveats;
- BGS habit/growth and banking primitive derivations remain blocked;
- reader-facing prose and model reconstruction require later gates.

Correct status before model reconstruction:

```text
model_reconstruction_requires_MS07_scope_control
snapshot08_blocked_pending_micro_step_sequence
```

## Next Safe Frontier

If MS06 review accepts, proceed to:

```text
MS07 model reconstruction
```

Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
