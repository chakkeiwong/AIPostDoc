# D117 Phase Close Record

Date: 2026-06-27

## Verdict

```text
D117_REPAIRED_DIAGNOSTIC_CONTRACT_CLOSED_WITH_ACTIVE_LAMBCBL_MODEL_DESIGN_BLOCKER
```

D117 closes a diagnostic-contract bug, not the overall BGS project. The prior
D115/D116 blocker treated walker-wise split R-hat as a primary convergence gate
for emcee/DIME ensemble backends. That gate is now demoted to explanatory-only
for these artifacts because local `pydsge`/`emcwrap` reports integrated
autocorrelation time, and `DIMEMove` couples walkers through ensemble proposal
statistics and differential-evolution moves.

## Decision Table

| decision | status |
| --- | --- |
| Old walker-wise R-hat gate | demoted to explanatory-only for these DIME ensemble backends |
| Lane A restricted candidate | passes bounded independent-replicate preflight under the repaired contract |
| Lane B B16 diagnostic surface | passes bounded independent-replicate preflight under the repaired contract |
| Longer posterior protocol | nominated for Lane A and B16, but not run or certified in D117 |
| Active `lamb_cbl` restoration | still blocked as a model-design/source-identification issue |
| Overall final code/doc | not passed |

## Key Evidence

| node | evidence | verdict |
| --- | --- | --- |
| D117-A1 | local sampler/code audit plus no-new-MCMC backend diagnostics | `D117_A1_WALKER_RHAT_GATE_DEMOTED_TO_EXPLANATORY_ONLY` |
| D117-A2 | four Lane-A independent short DIME ensembles, all finite/moving; acceptance `0.3364` to `0.3583`; worst watched median spread/pooled sd `0.6397` | `D117_A2_LANE_A_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL` |
| D117-B1 | existing B16 backend finite/moving; acceptance `0.3533`; min `nsteps/(50*tau)` `0.0921` | `D117_B1_B16_REPAIRED_CONTRACT_COMPARABLE_NOMINATES_BOUNDED_REPLICATE_PREFLIGHT` |
| D117-B2 | two B16 independent short DIME ensembles, all finite/moving; acceptance `0.3763` and `0.3604`; best log-probability spread `0.2339`; worst watched median spread/pooled sd `0.6392` | `D117_B2_B16_REPLICATE_PREFLIGHT_NOMINATES_LONGER_REPLACEMENT_PROTOCOL` |

## Remaining Blockers

| blocker | evidence | consequence |
| --- | --- | --- |
| Active `lamb_cbl` | D115-B1 source geometry, D115-B2 conditional profile, and D115-B6b shock-updated profile all point toward boundary or weak/non-identification | full-54 active restoration is not repaired |
| Posterior validity | D117 preflights are short and diagnostic; they are not long posterior protocols | cannot claim convergence, posterior moments, shock extraction, or counterfactual readiness |
| Final report/code | D117 is a phase close and not a final senior-PI report with code/doc gates | cannot claim final debugged BGS code or final BGS document |

## Next Justified Node

```text
D118_ACTIVE_LAMBCBL_MODEL_DESIGN_DECISION_PACKAGE
```

The next node should not be another blind sampler-length rung. It should decide
the active `lamb_cbl` model-design boundary explicitly:

1. keep the fixed-low/restricted candidate as the main usable candidate for the
   next longer posterior protocol;
2. preserve active `lamb_cbl` as a separate boundary/non-identification research
   lane; and
3. inspect the closest source/code analogues for central-bank liquidity wedges
   before proposing any boundary-aware parameterization or model redesign.

Only after that decision package should a longer posterior protocol be launched
for the selected usable lane.

## Nonclaims

D117 does not establish posterior validity, final BGS code, final BGS document,
active `lamb_cbl` repair, full-54 BGS truth, shock extraction, counterfactual
readiness, QE/CBL headline replication, or final BGS truth.
