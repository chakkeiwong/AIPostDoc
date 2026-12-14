# D307 Appendix L No-Run Constructibility Certificate

Date: 2026-07-02

Verdict: `D307_APPENDIX_L_NO_RUN_CONSTRUCTIBILITY_CERTIFICATE`

The official Appendix L is source-rich but not executable from the captured
benchmark YAML by a small patch. It adds impatient households, private loans,
a new bank asset, borrower debt disutility, the borrower share `chi`, a
private-loan premium `ppremium`, private-loan coupon/decay parameters, and new
bank value-function/shadow-value equations. The captured public code does not
contain a borrower-household YAML/model, posterior object, table script, or
counterfactual output route.

## Source Inventory

- Appendix L equation/anchor rows inventoried: `25`.
- Table/Figure anchors: Table L.8 and Figures L.16--L.17 are present in the
  official appendix text.

## Benchmark YAML Delta Summary

- borrower_consumption: missing (required for L.1--L.6).
- borrower_labor: missing (required for L.1/L.5/L.6).
- private_loan_quantity_household: missing (required for borrower debt and aggregate private loans).
- private_loan_quantity_bank: missing (required for L.7/L.8/L.15/L.16).
- private_loan_price: missing (required for private-loan return).
- private_loan_return: missing (required for L.4/L.8/L.21).
- private_loan_shadow_value: missing (required for L.11/L.14/L.21).
- borrower_share_chi: missing (Table L.8 estimated borrower share).
- private_loan_premium: missing (Table L.8 estimated private-loan premium).
- private_loan_coupon: missing (Appendix L says quarterly coupon xi=0.04).
- private_loan_decay: missing (Appendix L says kappa_p=0.975).
- private_loan_observable: missing (Appendix L says loan spread uses Moody's BAA spread).

## Appendix L Parameter Anchors

- chi: beta prior/value 0.300, role: share of impatient households.
- ppremium: gamma prior/value 0.100, role: steady-state excess return of private loans over government bonds.
- xi: calibrated prior/value 0.04, role: quarterly private-loan coupon.
- kappa_p: calibrated prior/value 0.975, role: private-loan decay factor.

## Missing Contracts Before Runtime

- closed_variable_state_control_set: missing. captured benchmark YAML lacks borrower consumption/labor/debt/private-loan price-return/shadow-value objects Next: write source-led level-to-linear mapping and add borrower/private-loan variables only after equation count closes
- steady_state_and_parafunc: missing. Appendix L reports chi, ppremium, xi, and kappa_p, but the captured YAML has no private-loan steady-state shares or parafunc equations for QP, RP, BBP_Y, borrower debt, or aggregate consumption/labor split Next: derive private-loan steady state from Appendix L and benchmark bank-balance-sheet algebra
- observable_data_contract: missing. Appendix L says the loan spread uses Moody's BAA spread, while the captured benchmark observable GZSpread already uses mean_spread plus excessreturnkb; no distinct private-loan spread column/measurement equation is captured Next: decide whether BAA spread is the same data column as GZSpread or requires a separate loan-spread series and measurement equation
- prior_and_test_vector_contract: missing. Table L.8 adds chi and ppremium priors, but a full prior vector also depends on closed private-loan steady-state parameters and symbols Next: create a Table L.8 prior map only after the equation and steady-state contracts close
- posterior_output_route: missing. D292/D304 found no borrower-household sampler/meta/res object or Table L.8/Figures L.16-L.17 script/output in the public route Next: after executable model exists, run bounded mode/posterior plan; do not claim published output route absent privately

## Route Matrix

| gate | status | evidence | nonclaim | next action |
| --- | --- | --- | --- | --- |
| official_appendix_l_source_anchor | pass | inventory rows=25; official Appendix L contains L.1--L.23, Table L.8, and Figures L.16--L.17 anchors | source anchors are not executable code or posterior output | use inventory to drive source-led model derivation |
| benchmark_yaml_delta_closure | blocked | missing/underdetermined contracts=5; benchmark YAML lacks private-loan and borrower-household state/control/steady-state machinery | does not prove Appendix L is impossible or false | derive missing contracts before authoring an executable seed |
| runtime_seed_nomination | not_nominated | D307_APPENDIX_L_NO_RUN_CONSTRUCTIBILITY_CERTIFICATE | no pydsge parse/setup/finite-probability Appendix L seed | build source-led derivation and steady-state contract first |

D307 therefore does not nominate a pydsge runtime seed. The next legitimate
step is a source-led Appendix L derivation package: transcribe L.1--L.23 into
the report notation, derive the linear equations and steady state objects,
define the private-loan observable/data contract, and only then author a
package-local YAML variant for parse/setup testing.
