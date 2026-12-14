# DCM-DATA-ELEVEN-OBS-DIAGNOSTIC-CONTRACT-V5

Status: `documented_candidate_model_ACCEPT_branch_local_pending_refresh_review`
Source operations: OP-021 to OP-025, OP-041 to OP-045, OP-067 to OP-071, OP-092 to OP-096,
OP-117 to OP-120, OP-146 to OP-150, OP-163 to OP-177
Target chapter: Data, measurement, and likelihood boundary

## Scope

This candidate documents a diagnostic BGS observation contract:

- eleven YAML observable names and formulas;
- final CSV fixture compatibility at the observable-name level;
- helper/lag/lead dependency classes;
- pydsge data-load versus observation-function boundaries;
- covariance inventory and promotion limits.

## Equation And Data Inventory

The YAML observation block has eleven observables:

`GDP`, `Cons`, `Inv`, `Lab`, `Infl`, `Wage`, `FFR`, `CB_Bonds_10Y`, `CBL`, `CB_Loans`,
`GZSpread`.

The final CSV has these columns and additional auxiliary columns. Auxiliary columns are fixture
information, not default likelihood-vector members unless a future explicit contract admits them.

## Assumptions

- The candidate is diagnostic and documentation-facing.
- Helper rows must be evaluated by an explicit state/lag/lead policy before production use.
- `GZSpread` is lead-dependent through `rk(+1)-rb(+1)`.
- pydsge `get_data`/`load_data` evidence does not replace `obs`/`o_func` evidence.

## Known Blockers

- no solved-state manifest;
- no observation-function matrix;
- no measurement covariance contract;
- no OBC runtime evidence;
- no raw-data reproducibility parity for all original sources;
- no likelihood/filter target.

## `.mod` Disposition

This candidate supplies a partial diagnostic data badge only. It does not promote a `.mod` file to
implementation-ready status.

## Next-Test Ladder

1. Emit solved-state manifest.
2. Run `oix` name-index check.
3. Inspect/generate `obs`/`o_func` mapping.
4. Separate structural shock covariance from measurement/filter covariance.
5. Run OBC runtime inspector.
6. Only then evaluate likelihood readiness.

## Falsification Rule

Revise or demote if an implemented pydsge inspection contradicts the documented observable order,
helper dependency classes, or data-loading boundary.
