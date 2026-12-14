# D4 Probe Residual Result

Date: 2026-06-17

## Result Summary

All four artificial same-candidate probe runs parsed and executed `resid(1);` with exit 0.

| run id | parser exit | residual exit | nonzero rows | max absolute residual |
| --- | ---: | ---: | ---: | ---: |
| `probe_l64` | 0 | 0 | 10 | 0.015165 |
| `probe_l68` | 0 | 0 | 5 | 0.02 |
| `probe_eq8` | 0 | 0 | 5 | 0.01 |
| `probe_guard` | 0 | 0 | 8 | 0.1001 |

Each residual run produced a full 75-row tagged residual table. Each stderr log contains the same
Octave/Dynare environment warnings recorded in D3.

## Signatures

| run id | nonzero signature |
| --- | --- |
| `probe_l64` | 13:0.010076 household capital holdings; 14:0.01002 household bond holdings; 21:0.01 deposit funding rate; 25:0.014488 shadow value capital; 26:0.014488 shadow value bonds; 27:-0.01 shadow value net worth; 28:0.014488 L64-A banker SDF; 29:0.015165 old-bank net worth; 52:0.01 excess return capital; 53:0.01 excess return bonds |
| `probe_l68` | 4:-0.01 effective capital; 19:0.00029003 EQ8 capital accumulation; 31:-0.0058165 government budget constraint; 33:0.01 capital market clearing; 34:0.02 bond market clearing |
| `probe_eq8` | 5:-0.01 investment Euler; 19:-0.0035012 EQ8 capital accumulation; 39:-0.01 flex investment Euler; 49:-0.0035012 flex EQ8 capital accumulation; 65:0.005 investment shock |
| `probe_guard` | 24:-0.1001 bank incentive liquidity row; 29:-0.0017588 old-bank net worth; 33:-0.02 capital market clearing; 34:-0.01 bond market clearing; 68:-0.0088337 QE bond GDP transform; 69:-0.022948 QE capital GDP transform; 70:0.015 CBL process; 71:-0.03 aggregate QE identity |

Full machine-readable tables:

```text
run/residual_summary.tsv
run/residual_signature_matrix.tsv
run/raw_residuals.tsv
```

## D4 Verdict

```text
D4_SAME_CANDIDATE_ARTIFICIAL_RESIDUAL_PROBES_PASS_WITH_ENVIRONMENT_WARNINGS
L64_PROBE_LIGHTS_L64_RATE_BANKER_ROWS
L68_PROBE_LIGHTS_MARKET_CLEARING_AND_CONNECTED_CAPITAL_BOND_ROWS
EQ8_PROBE_LIGHTS_INVESTMENT_CAPITAL_LAW_ROWS
GUARD_PROBE_LIGHTS_CBL_QE_GUARD_ROWS
NO_BRANCH_TRUTH_CLAIM
NO_BGS_CORRECTNESS_CLAIM
NO_FULL_EIGHT_CANDIDATE_COMPARATOR_CLAIM
```

## Non-Claims

The probes are artificial static residual diagnostics. They do not certify dynamic correctness,
steady-state validity, OBC/ZLB behavior, simulation validity, empirical validity, branch truth, or
final model status.

