# Static Audit Report

Date: 2026-06-13

## Target

```text
../bgs_first_branch_preserving_mod_drafting_package_no_runtime_2026_06_13/bgs_first_branch_preserving_l64a_l68a_eq8a_first_draft_no_run.mod
```

## Audit Verdict

```text
STATIC_AUDIT_PASS_WITH_LIMITS
PARSER_ENTRY_READY_WITH_LIMITS_PENDING_SEPARATE_AUTHORIZATION
NO_RUNTIME_STARTED
NO_BGS_CORRECTNESS_CLAIM
```

## Counts

| item | static result | interpretation |
| --- | --- | --- |
| endogenous declarations | 75 | active `var` block count |
| model equation tags | 75 | active `[name=...]` equation count |
| model equation semicolon count | 75 | active equation count agrees with tag count |
| exogenous declarations | 11 | active `varexo` block count |
| parameter declarations | 124 | active `parameters` block count |

The 75/75 endogenous/equation balance is necessary evidence for parser-entry readiness, not proof
of parser success or economic correctness.

## Symbol Checks

| check | result | interpretation |
| --- | --- | --- |
| undeclared symbols | `PASS` | no undeclared lexical symbols found by text scan after removing comments and equation names |
| duplicate endogenous declarations | `PASS` | none found |
| duplicate exogenous declarations | `PASS` | none found |
| duplicate parameter declarations | `PASS` | none found |
| unassigned parameters | `PASS` | every declared parameter has a top-level assignment |
| unused endogenous variables inside model block | `PASS` | every declared endogenous appears in at least one active model equation |
| runtime command starts | `PASS` | no `steady`, `check`, `stoch_simul`, `estimation`, `dynare`, `pydsge`, `occbin`, `perfect_foresight`, `simul`, or `model_diagnostics` command starts found |
| YAML focused diff | `PASS` | no diff for the YAML witness path |

## Calibration-Only Or Future-Use Parameters

The static scan found declared/assigned parameters that do not appear directly in active model
equations. They appear in calibration definitions, steady-state-style derived quantities, comments,
or future measurement/shock contexts. This is not a parser-entry blocker, because Dynare-style
files may define assigned parameters that only feed other parameter assignments. It is a later
parser/runtime hygiene item.

```text
BH_Y
C
I_K
KH_Y
L
L_K
N
N_O
PI
RN
W
asset_growth
beta
conster
elb_level
epsilon
lamb_p
lamb_w
mean_Pi
mean_l
mean_spread
mean_term_spread
r_c
rootb1
rootb2
rootk1
rootk2
sig_cbl
sig_g
sig_i
sig_lk
sig_p
sig_qe_b
sig_qe_k
sig_r
sig_u
sig_w
sig_z
tpr_beta
trend
wly
x_bar
zeta_p
zeta_w
```

## Static Parser-Entry Hazards

| hazard | status | parser-entry implication |
| --- | --- | --- |
| measurement rows are comments, not `varobs`/measurement equations | `KNOWN_LIMIT` | parser gate should not include estimation or empirical checks |
| no `initval` block | `KNOWN_LIMIT` | parser/preprocessor gate may run syntax/preprocessor only; no steady/residual claim |
| no `shocks` block | `KNOWN_LIMIT` | stochastic simulation/estimation remain forbidden |
| OBC/ZLB represented as `r = rn` placeholder | `KNOWN_LIMIT` | parser gate cannot certify OBC/ZLB method semantics |
| L64/L68/EQ8 active branch choices remain planning hypotheses | `KNOWN_LIMIT` | parser gate cannot certify branch truth |
| CBL unit convention unresolved | `KNOWN_LIMIT` | parser gate cannot certify CBL scaling |

## Static Audit Conclusion

No static blocker was found that should prevent requesting a later parser/preprocessor entry gate.
The later gate must be narrowly scoped to parser/preprocessor evidence and must not claim residual,
runtime, economic, OBC/ZLB, QE measurement, empirical, or BGS correctness.
