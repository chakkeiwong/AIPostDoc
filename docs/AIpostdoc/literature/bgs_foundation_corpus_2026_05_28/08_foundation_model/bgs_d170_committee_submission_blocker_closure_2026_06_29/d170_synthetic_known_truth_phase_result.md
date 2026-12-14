# D170-B Synthetic Known-Truth Phase Result

Date: 2026-06-29

## Verdict

```text
D170_B_SYNTHETIC_KNOWN_TRUTH_DYNARE_INGEST_PASS_LIKELIHOOD_RESIDUAL_BLOCKED
```

D170-B materially improves the synthetic-data blocker but does not close it.

## What Passed

The selected restricted B16 pydsge candidate can generate a finite known-truth
synthetic observable dataset at the declared B16 mode vector:

- true parameter vector: D115/D139A B16 mode vector;
- initial state: zero in the pydsge 85-variable state ordering;
- shocks: zero for 185 transitions and 11 shocks;
- observations: 186 pydsge observations, plus one leading unused row for
  Dynare's `first_obs=2,nobs=186` convention;
- pydsge simulation flags: `[0]`;
- synthetic observation shape: `1 x 186 x 11`;
- pydsge likelihood at the known vector: `277.41233655991186`;
- pydsge prior at the known vector: `-39.22957086347467`;
- pydsge raw log posterior: `238.1827656964372`.

Dynare can parse and ingest the same synthetic CSV through a package-local
D139A-derived replay. It prints an initial objective before the same bounded
`-11` exit pattern seen in D139A-style objective replays.

## What Is Still Blocked

The cross-implementation synthetic likelihood does not match:

| quantity | value |
| --- | ---: |
| pydsge likelihood | `277.41233655991186` |
| Dynare objective | `-55.5324` |
| Dynare prior after D139A-style prior initialization | `-40.9992138930474` |
| Dynare implied likelihood | `-14.533186106952606` |
| pydsge likelihood minus Dynare implied likelihood | `291.94552266686446` |

This is too large to count as synthetic known-truth validation. D170-B therefore
changes the blocker from "no synthetic test exists" to a sharper technical
blocker:

```text
synthetic_known_truth_cross_implementation_likelihood_parity_blocked
```

## Important Repair Already Made

The first D170-B run generated only 186 CSV rows. Dynare uses
`first_obs=2,nobs=186`, so it tried to read past the synthetic file. D170-B
repaired this by writing a 187-row CSV: one leading unused row plus the 186
evaluated observations.

The first D170-B prior probe also omitted the one-argument Dynare
`priordens(...,1)` initialization used by D139A. That made the Dynare prior
appear to be zero. D170-B repaired the probe. The corrected Dynare prior now
matches D139A: `-40.9992138930474`.

## Preserved Artifacts

| artifact | path |
| --- | --- |
| result JSON | `run/d170_synthetic_known_truth_preflight_result.json` |
| synthetic CSV | `local_inputs/BGS_synthetic_known_truth_d170_b16_zero_shock.csv` |
| synthetic Dynare replay | `local_inputs/d170_b16_synthetic_dynare_replay.mod` |
| synthetic mode file | `local_inputs/d170_b16_synthetic_true_mode.mat` |
| true parameter vector | `run/d170_synthetic_true_parameter_vector.tsv` |
| pydsge evaluation table | `run/d170_synthetic_pydsge_evaluation.tsv` |
| Dynare replay table | `run/d170_synthetic_dynare_replay.tsv` |

## Next Source-Backed Node

The next synthetic validation node should audit the pydsge-Dynare likelihood
residual on the synthetic CSV before any posterior-recovery run:

```text
D171 synthetic likelihood accounting residual audit
```

Priority hypotheses:

1. pydsge and Dynare use different measurement covariance or likelihood
   constants on synthetic data;
2. pydsge evaluates a 186-row window while Dynare's `first_obs=2` convention
   produces a shifted effective window;
3. observable constants or steady-state observation mappings differ between
   pydsge `obs()` output and Dynare's measurement equations;
4. the D139A one-point bridge matched the real-data surface through a
   cancellation that does not hold for generated synthetic observables.

## Nonclaims

- No publication-grade synthetic-data validation.
- No parameter recovery.
- No posterior convergence or economic-moment claim.
- No committee-submission readiness.
- No final BGS truth.
- No source YAML/data/model edit.
