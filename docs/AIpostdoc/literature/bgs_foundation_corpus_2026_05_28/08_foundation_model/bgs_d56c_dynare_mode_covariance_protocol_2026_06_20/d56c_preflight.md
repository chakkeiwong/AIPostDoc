# D56-C Preflight

Date: 2026-06-20

Work order ID: `BGS-D56C-DYNARE-MODE-COVARIANCE-PROTOCOL`

## Boundary Check

| item | status |
| --- | --- |
| source YAML/data/model edits | PASS: none authorized and none performed |
| package-local D56-C directory | PASS: `bgs_d56c_dynare_mode_covariance_protocol_2026_06_20/` |
| runtime class | PASS: bounded Dynare mode/covariance; short MH only if mode/covariance gate passes |
| posterior/final-model claim boundary | PASS: D56-C is a diagnostic gate only |

## Hash Record

| artifact | sha256 |
| --- | --- |
| D56-B parent `.mod` | `7f1de45b254d7ca64fc4dbe1a35b53f3bdc99c3cc0f4438677361a690b1f8a41` |
| D56-C local `.mod` | `5944fd4b487b31c6bfa73151d6812501cc1936af7e5e7ce3629d163d8a62fa81` |
| D56-B data copy | `9546cb0e53ee60ca815335b527dff3d41a2b5a6e7681f52e6006c5fd77735715` |
| D56-C data copy | `9546cb0e53ee60ca815335b527dff3d41a2b5a6e7681f52e6006c5fd77735715` |

Interpretation: the data copy is hash-identical to D56-B. The `.mod` differs
because D56-C is the package-local mode/covariance variant.

## Prior-Quarantine Check

Command evidence:

```text
rg -n "^pac,|^theta,|D56-C quarantined|estimated_params|estimation\(" local_inputs/d56c_mode.mod
```

Result:

```text
605:estimated_params;
655:// D56-C quarantined: pac prior from YAML [gamma,2.0,4.0] is not estimated in this mode/covariance rung.
657:// D56-C quarantined: theta prior from YAML [beta,0.95,0.05] is not estimated in this mode/covariance rung.
668:estimation(datafile='BGS_est_data_d56c.csv', first_obs=1, nobs=187, mode_compute=5, mh_replic=0, mh_nblocks=1, mh_drop=0, mh_jscale=0.05, cova_compute=1, lik_init=2, prefilter=0, sub_draws=0, nodisplay, nograph, nodiagnostic);
```

Interpretation: `theta` and `pac` remain quarantined rather than actively
estimated in D56-C. This is inherited from D56-B and is not a production prior
policy.

## Pre-Run Verdict

```text
D56C_PREFLIGHT_PASS_READY_FOR_PARSER
```

The skeptical plan audit passes for a bounded mode/covariance diagnostic. The
run may proceed to parser/preprocessor and then to one bounded Dynare
mode/covariance command.
