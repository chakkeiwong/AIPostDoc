# D121 Supervised Timed Worker Work Order

Date: 2026-06-27

Work order ID: `D121_RESTRICTED_POSTERIOR_TAU_BUDGET_CONTINUATION`

Supervisor: Codex

Worker: package-local D121 scripts

## Objective

Use D119's completed restricted posterior backends to decide the next bounded
same-lane posterior action. D119 was blocked only by the integrated-time report
gate, so D121 must not drift into source edits or active-`lamb_cbl` redesign.

## Allowed Work

- Read D119 HDF/JSON/TSV artifacts.
- Write package-local D121 JSON/TSV/node-card/close/readout artifacts.
- Launch additional bounded same-lane pydsge/emcee/DIME diagnostics only after
  D121-A1 shows the action can answer the tau/report question.

## Forbidden Work

- Source YAML/data/model edits.
- Branch deletion or destructive cleanup.
- Unbounded posterior/MCMC.
- Active `lamb_cbl` ordinary-main-lane restoration.
- Shock extraction or counterfactuals.
- Final active-54, QE/CBL headline, or unique BGS truth claims.

## Checkpoint Cadence

| checkpoint | artifact |
| --- | --- |
| A1 forecast | `run/d121_a1_d119_tau_budget_forecast_result.json` |
| node close | `node_cards/d121_node_a1_d119_tau_budget_forecast.md` |
| phase close | `d121_phase_close_record.md` and `senior_pi_readout_d121.md` |
