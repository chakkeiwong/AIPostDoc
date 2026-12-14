# D68 Pydsge Setup/Loglike Preflight Result

Date: 2026-06-22

Plan:
`docs/plans/bgs_d68_pydsge_setup_loglike_parity_preflight_plan_2026_06_22.md`

## Verdict

```text
D68_PYDSGE_RESTRICTED_SETUP_LOGLIKE_PREFLIGHT_PASS_WITH_EQUIVALENCE_NONCERTIFICATE
D68_D63_D64_RESTRICTED_43D_PYDSGE_SURFACES_OPERATIONAL
D68_NO_PYDSGE_DYNARE_EQUIVALENCE_CLAIM
```

D68 shows that the current D63 and D64 finite-family candidates can be
represented as package-local restricted pydsge YAML surfaces. Both restricted
surfaces instantiate at 43 pydsge prior dimensions, preserve the 11-observable
contract, pass `prep_estim(N=350, seed=0, verbose=False)`, return finite
`get_ll()`, and return finite `lprob` values both at the projected Dynare mode
and for four bounded prior draws.

## Core Evidence

| check | D63 | D64 |
| --- | ---: | ---: |
| pydsge setup | OK | OK |
| pydsge dimensions | 43 | 43 |
| pydsge prior rows | 43 | 43 |
| observables | 11 | 11 |
| loaded data shape | 186 x 11 | 186 x 11 |
| `get_ll()` | -26366.05010400247 | -26844.73483480964 |
| projected Dynare-mode `lprob` | -1705.5747403488492 | -1442.4989182515176 |
| finite restricted-prior `lprob` draws | 4 / 4 | 4 / 4 |
| preflight gate | PASS | PASS |

Source YAML and source data were not edited. D68 created package-local copies
under `local_inputs/` and wrote a hash audit in
`d68_source_copy_hash_audit.tsv`.

## What D68 Changed

D68 created two package-local pydsge YAML variants:

| candidate | local YAML | restricted surface |
| --- | --- | --- |
| D63 | `local_inputs/bgs_rnk_exo_l68a_d63_restricted.yaml` | removes fixed rows `lamb_cbl`, `mean_spread`, `mean_term_spread`, `pac`, `rho_g`, `rho_gz`, `rho_i`, `rho_w`, `rho_z`, `theta`, `zeta_w` from the pydsge prior and sets their calibration values |
| D64 | `local_inputs/bgs_rnk_exo_l68a_d64_restricted.yaml` | removes fixed rows `LEV`, `lamb_cbl`, `mean_spread`, `mean_term_spread`, `phi_y`, `rho_g`, `rho_gz`, `rho_i`, `rho_w`, `rho_z`, `zeta_w` from the pydsge prior and sets their calibration values |

The exact row-level restriction map is preserved in
`run/d68_restriction_mapping.tsv`; the declared package-local diff is preserved
in `d68_declared_variant_diffs.md`.

## Important Interpretation

D68 closes the D67 feasibility gap:

```text
Restricted D63/D64 surfaces are no longer Dynare-only artifacts; pydsge can
instantiate and evaluate bounded log-probability diagnostics for both.
```

It does not close the implementation-equivalence gap. The pydsge log-kernel
still has to be decomposed against the Dynare reported posterior/loglike
quantities before any parity or equivalence claim is legitimate.

One technical nuance is recorded in the setup table:
`prep_estim` resets active parameters to prior means. Therefore active-start
calibration overrides are explanatory only after setup. The stronger bridge
check is the finite projected-Dynare-mode `lprob`, which passes for both D63
and D64.

## Claude Read-Only Review

Claude reviewed the D68 plan/result/tables as a read-only claim-boundary
review and returned `PASS` for the narrow claim:

```text
restricted pydsge setup/loglike preflight passes for D63/D64, with no
pydsge-Dynare equivalence or posterior claim
```

Claude's caution is adopted here: summarizing D68 as parity, equivalence, or
"Dynare mode reproduced inside pydsge" would overclaim.

## Nonclaims

```text
No source YAML/data/model edit.
No MCMC.
No posterior validity.
No convergence.
No pydsge-Dynare likelihood equivalence.
No final BGS truth.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
```

