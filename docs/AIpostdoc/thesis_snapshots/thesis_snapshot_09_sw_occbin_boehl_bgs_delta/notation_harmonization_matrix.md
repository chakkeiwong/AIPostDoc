# Notation Harmonization Matrix

Date: 2026-06-15

The reader-facing notation harmonization table is included in the PDF chapter `BGS Delta And Ambiguity Ledger`.

## Key Harmonizations

| object | harmonized decision |
| --- | --- |
| SW Tobin's q versus GK bond price | Use `q_t` for SW/Tobin's q and `Q^b_t`/`q^b_t` for BGS government bond price. |
| bank-held versus total assets | Use `K_b,B_b` for bank-held assets and keep them distinct from total `K,B`. |
| household direct holdings | Use `K_h,B_h`; treat as arbitrage limits, not bank balance-sheet assets. |
| liquidity | Use `L^q_t` as absolute-deviation source object when steady state is zero; `\widetilde L_t` for GDP-scaled observable. |
| notional versus constrained rate | Keep `R^s_t`/`r^s_t` distinct from actual constrained `R^n_t`/`r^n_t`. |
