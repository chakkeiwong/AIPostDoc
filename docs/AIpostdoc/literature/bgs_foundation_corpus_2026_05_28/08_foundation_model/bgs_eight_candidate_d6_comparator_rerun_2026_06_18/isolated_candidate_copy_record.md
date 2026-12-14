# Isolated Candidate Copy Record

Date: 2026-06-18

## Copy Result

```text
EIGHT_CANDIDATE_ISOLATED_COPY_HASH_MATCH
```

All eight candidate files from the 2026-06-14 candidate-generation manifest were copied into this
D6 package with matching hashes.

## Active Command Scan

Each candidate contains exactly the intended D6 diagnostic command tail:

```text
resid(1);
steady;
check;
model_diagnostics;
```

The forbidden active command scan found no active:

```text
stoch_simul
simul
perfect_foresight
estimation
dynare_sensitivity
forecast
occbin
ramsey_model
osr
```

## Non-Claim

This record proves only that D6 used the intended candidate files and command scope. It does not
prove branch truth, source truth, or BGS correctness.

