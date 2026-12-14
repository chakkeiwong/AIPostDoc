# D80 Option B Posterior Protocol

## Candidate

Use D75-D as the current posterior-protocol candidate unless a future phase
repairs active `lamb_cbl`.

Candidate facts:

| item | status |
| --- | --- |
| active key dimensions | `phi_y`, `LEV`, `pac`, `theta` |
| fixed/profiled key dimension | `lamb_cbl=0.149` |
| estimated dimensions | 45 |
| Dynare mode/covariance | finite/PD in D75 |
| pydsge restricted mapping | 45-row surface in D76 |
| objective accounting | D76 residual about 2.01 posterior units; likelihood residual about 0.24 |
| bounded mechanics | D77 MH200 finite mechanics |

## Pre-Run Gates

Before a real posterior run, verify:

1. Package-local candidate code exists:
   `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint.mod`.
2. Package-local finite/PD mode exists:
   `bgs_d75_remaining_blocker_resolution_2026_06_23/local_inputs/d75d_joint/Output/d75d_joint_mode.mat`.
3. Restricted pydsge YAML exists:
   `bgs_d76_d75d_parameter_mapping_and_objective_accounting_2026_06_23/local_inputs/bgs_rnk_exo_l68a_d75d_restricted.yaml`.
4. Objective accounting residuals remain within the D76 explanation band.
5. D80 active-`lamb_cbl` classification is acknowledged as a nonclaim boundary:
   posterior results would be for a restricted/profiled model, not a fully active
   BGS model.

## Chain Ladder

Run only after an explicit posterior-run authorization.

Stage B1: mechanics and reproducibility check

- 2 chains.
- 2,000 retained draws per chain.
- 20 percent burn-in.
- fixed seeds recorded in the run manifest.
- purpose: confirm repeatable finite chains and rough acceptance.
- stop if any chain has nonfinite `x2` or `logpo2`.

Stage B2: diagnostic posterior

- 4 chains.
- 20,000 retained draws per chain.
- 30 percent burn-in.
- seeds recorded.
- tune `mh_jscale` only within a predeclared small grid if B1 acceptance is
  outside a plausible range.
- primary diagnostics: finite draws, acceptance, split R-hat, ESS, trace
  inspection for key parameters, and between-chain mode region stability.

Stage B3: publication-grade candidate only if B2 passes

- 4 or more chains.
- chain length selected from B2 ESS and autocorrelation.
- exact budget and stop rule must be patched before runtime.

## Promotion Criteria

The restricted posterior candidate can be called posterior-diagnostic-ready only
if:

- all chain files exist and are readable;
- all sampled parameters and log posterior entries are finite;
- acceptance rates are plausible and not degenerate;
- split R-hat and ESS meet the declared thresholds for the key reported
  parameters;
- `lamb_cbl` is described as fixed/profiled, not estimated;
- pydsge/Dynare mapping nonclaims are repeated.

## Veto Criteria

Stop and do not interpret posterior draws if:

- nonfinite samples or log posteriors appear;
- chains stick at parameter bounds in a way not predeclared as a boundary
  posterior;
- R-hat/ESS fails after the declared budget;
- `pac`/`theta` unbounded prior warnings create degenerate posterior behavior;
- objective accounting drifts outside the D76/D80 evidence band;
- the run is used to claim active `lamb_cbl`, full 54-row BGS, shock/counterfactual
  readiness, or unique BGS truth.

## Nonclaims

Even if the posterior protocol passes:

- it is a restricted D75-D posterior, not a fully active BGS posterior;
- it does not estimate active `lamb_cbl`;
- it does not certify shock/counterfactual results;
- it does not prove the BGS paper's unique true model.

## Next Runtime Artifact

If authorized, create a D81 posterior-run package with:

- copied D75-D `.mod`, mode, data, and D76 restricted YAML;
- explicit seed and chain manifest;
- scripts for chain diagnostics;
- no source edits;
- final posterior diagnostic report.
