# D9 Runbook

Date: 2026-06-18

Plan:
`docs/plans/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_plan_2026_06_18.md`

## Objective

Repair the D8 Dynare OccBin shock-sequence injection failure in a fresh isolated copy of the D8
adapter for planning-leading candidate `cand_l64a_l68a_eq8a`.

## Key Diagnostic Hypothesis

Dynare 5.0 `+occbin/setup.m` reads `M_.surprise_shocks`, constructs a temporary shock matrix, and
then computes:

```matlab
shock_index=~all(temp==0);
options_.occbin.simul.SHOCKS=temp(:,shock_index);
options_.occbin.simul.exo_pos=find(shock_index);
```

In Octave, a one-row `temp` matrix can make `all(temp==0)` collapse to a scalar. D8 had one
surprise-shock period and therefore selected the wrong shock column, producing a stored zero
`shocks_sequence`.

## Repair

Patch only the isolated D9 copy:

```mod
shocks(surprise);
  var e_r;
  periods 1, 2;
  values -2.0, 0;
end;
```

This keeps the diagnostic shock in period 1 and adds a zero period 2 only to force a column-wise
shock-index calculation.

## Commands

Parser:

```text
timeout 60 dynare-preprocessor cand_l64a_l68a_eq8_occbin_d9.mod onlyjson json=parse notime
```

Dynare/OccBin:

```text
timeout 180 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d9-runtime'); addpath('/usr/lib/dynare/matlab'); dynare cand_l64a_l68a_eq8_occbin_d9.mod noclearall nograph nointeractive"
```

## Non-Claims

No BGS correctness, branch truth, policy IRF validation, QE transmission validation, pydsge
validation, estimation, likelihood/posterior, MCMC/HMC, or executable readiness beyond D9
classification is claimed.

