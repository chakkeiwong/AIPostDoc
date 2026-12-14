# D10 Runbook

Date: 2026-06-18

Plan:
`docs/plans/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_plan_2026_06_18.md`

## Objective

Run a predeclared shock-size ladder after D9 repaired the Dynare OccBin shock-sequence interface.

## Ladder

The ladder uses the D9 two-period surprise-shock interface:

```mod
shocks(surprise);
  var e_r;
  periods 1, 2;
  values <shock>, 0;
end;
```

Shock values:

```text
0, -0.25, -0.5, -0.75, -1.0, -1.25, -1.5, -1.75, -2.0
```

## Commands

For each isolated member:

```text
timeout 60 dynare-preprocessor <member>.mod onlyjson json=parse notime
timeout 180 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d10-<label>-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <member>.mod noclearall nograph nointeractive"
```

Result extraction writes:

```text
run/ladder_results.tsv
```

## Non-Claims

D10 checks OccBin adapter regime sanity only. It is not a BGS correctness, policy IRF, QE
transmission, pydsge, estimation, or branch-truth validation.

