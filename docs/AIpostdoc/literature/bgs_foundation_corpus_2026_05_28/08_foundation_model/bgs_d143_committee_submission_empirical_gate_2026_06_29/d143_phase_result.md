# D143 Phase Result: Committee-Submission Empirical Gate

Date: 2026-06-29

## Verdict

```text
D143_COMMITTEE_SUBMISSION_BLOCKED_WITH_EXACT_EMPIRICAL_GAP_LEDGER
```

D143 did not make the BGS package committee-ready. It did, however, materially
narrow the empirical/code gaps: the restricted B16 posterior can support a
diagnostic parameter-moment table, the broader pydsge-Dynare bridge is blocked
by a concrete prior-support mismatch, and B16-local shock extraction is feasible
for a one-draw preflight but baseline simulation from that extracted path is not
yet finite.

## What Improved

### Restricted B16 posterior moment table

D143 audited the existing D132+D136 B16 chains without running new MCMC.

Key result:

```text
D143_B16_POSTERIOR_MOMENT_TABLE_DIAGNOSTIC_PASS_WITH_PUBLICATION_LIMITS
```

Evidence:

- two seeds;
- each combined chain has shape `16384 x 64 x 45`;
- finite log probabilities and accepted moves;
- worst split-Rhat-style diagnostic: `1.0073514053506225`;
- minimum conservative ESS: `7194.9374420604545`;
- maximum conservative MCSE/sd for parameter means: `0.011789258457213828`;
- warning parameter count: `0` under the D143 diagnostic contract.

This supports a diagnostic posterior parameter table for the restricted B16
surface. It still does not support active `lamb_cbl`, full-54/full Section 5
truth, independent counterfactuals, or a publication-grade economic
interpretation claim.

## What Remains Blocked

### Broader pydsge-Dynare posterior-region agreement

D139A remains valid at the Dynare-compatible raw/mode point:

- pydsge raw log posterior: `-992.0206707582074`;
- Dynare objective: `-993.8438`;
- pydsge likelihood minus Dynare implied likelihood: `0.05348621221992289`;
- pydsge prior minus Dynare prior: `1.7696430295727268`.

D143 explains why the stronger backend-best point does not bridge:

- `phi_y` backend-best value is `-0.003701201434279266`;
- Dynare bridge lower bound for `phi_y` is `0.001`;
- about `12.85390853881836%` of D136 posterior draws have `phi_y < 0.001`;
- `sig_l` has a smaller support mismatch: about `1.1103153228759766%` below
  the Dynare bridge lower bound.

Therefore a broader pydsge-Dynare posterior bridge is blocked until the prior
support convention is reconciled or the bridge is explicitly conditioned on
Dynare-admissible posterior draws.

### Independent counterfactual generation

D140 already reproduces the public author-output headline counterfactual path,
but that uses stored public author outputs. D143 tested whether the restricted
B16 package can begin the independent path.

Result:

```text
D143_B16_TINY_EXTRACT_PREFLIGHT_BLOCKED_NONFINITE_SIMULATION
```

Evidence:

- one selected B16 posterior draw extracted successfully;
- extracted keys: `pars`, `init`, `resid`, `flags`;
- extraction shapes: `pars=(1,45)`, `init=(1,85)`, `resid=(1,185,11)`,
  `flags=(1,)`;
- extraction flag sum: `0`;
- baseline simulation shape: `(1,186,85)`;
- simulation flag sum: `1`;
- simulated state path is not all finite.

Thus the current independent counterfactual blocker is no longer "we do not
know how to get a result dictionary." It is narrower: localize why the
B16-extracted one-draw baseline simulation produces nonfinite state values.

### Synthetic or known-truth correctness

D143 did not find an accepted synthetic-data or known-truth recovery test for
the selected restricted B16 surface. This remains a committee blocker.

## Remaining Gate Ledger

| gate | D143 status | exact blocker | next source-backed diagnostic |
| --- | --- | --- | --- |
| candidate surface | limited pass | B16 is restricted fixed-low-`lamb_cbl`, not full active-CBL BGS truth | keep as restricted candidate or reopen D120-H2/H6/H7 with source/math delta |
| posterior parameter table | diagnostic pass with limits | does not by itself support economic interpretation or counterfactuals | integrate D143 table into report with explicit restricted-surface nonclaims |
| pydsge-Dynare agreement | blocked beyond mode point | `phi_y` support mismatch and backend-best outside Dynare bounds | decide prior-support reconciliation or run bridge only on Dynare-admissible posterior points |
| independent counterfactual | blocked after extraction | B16 extraction succeeds for one draw but baseline simulation is nonfinite | rerun tiny preflight with finite-location dump and selected parameter vector |
| synthetic correctness | missing | no known-truth recovery artifact for B16 | create bounded synthetic-data preflight after simulation stability is repaired |
| active `lamb_cbl` | blocked/deferred | ordinary interior active `lamb_cbl` source-blocked; boundary/state-contract nodes unresolved | write D120-H2/H6/H7 source/math delta before runtime if full active-CBL target is required |
| committee report | blocked | D142 lacks publication-grade empirical/code evidence | update only after the empirical blockers above are resolved or honestly closed |

## Run Manifest

| diagnostic | command | environment | wall time | artifact |
| --- | --- | --- | ---: | --- |
| gate inventory | `python3 .../d143_inventory_committee_gates.py` | `tfgpu` Python 3.11 | `0.0038s` | `run/d143_initial_gate_inventory_result.json` |
| posterior audit | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python .../d143_posterior_moment_readiness_audit.py` | `bgs-pydsge-py38` | `112.3273s` | `run/d143_posterior_moment_readiness_audit_result.json` |
| Dynare support audit | `/home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python .../d143_dynare_support_mismatch_audit.py` | `bgs-pydsge-py38` | `24.6347s` | `run/d143_dynare_support_mismatch_audit_result.json` |
| B16 extraction preflight | `timeout 900 /home/chakwong/miniconda3/envs/bgs-pydsge-py38/bin/python .../d143_b16_extract_counterfactual_preflight.py --sample-cap 1 --bound-sigma 6` | `bgs-pydsge-py38` | `14.5868s` | `run/d143_b16_extract_counterfactual_preflight_result.json` |

Git commits recorded by scripts include `0bf577de8bcd6874ab9107327e1bb562d4b40708`
and `8d48e7d375d0f8c2a5a7fd434b14ad9f12407dc7`, reflecting the active dirty
worktree state during the D143 run.

## Nonclaims

```text
No committee-submission readiness.
No unique BGS truth.
No active lamb_cbl repair.
No full-54 or full Section 5 BGS truth.
No publication-grade posterior economic interpretation.
No independent counterfactual replication.
No synthetic/known-truth correctness certificate.
No source YAML/data/model edit.
No claim that the BGS published result is wrong.
```

## Next Frontier

```text
D144_B16_EXTRACTED_SIMULATION_STABILITY_AND_COUNTERFACTUAL_GATE
```

Start with the one-draw B16 extraction preflight, save the selected raw
parameter vector, extracted `init/resid`, simulated state path, first nonfinite
location, associated variable name, date, shock row, and any OBC flag. Only
after a finite baseline simulation passes should the author mask sequence be
run on a bounded B16-local result dictionary.

