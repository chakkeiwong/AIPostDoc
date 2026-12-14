# D21 Targeted Lambda-K QE CBL Mechanism Diagnostic Result

Date: 2026-06-18

## Summary

D21 ran the bounded mechanism-shock OccBin diagnostic recommended after D20.
It used isolated package copies of the eight finite candidate files and tested
four BGS-specific shock channels:

```text
e_lk:   +/-0.05
e_qe_b: +/-0.25
e_qe_k: +/-0.25
e_cbl:  +/-0.25
```

The first pass produced 64 parser exits and 64 Dynare attempts. All parser
exits were 0. Sixty-three Dynare exits were 0. One run,
`cand_l64b_l68b_eq8b_d21_cbl_m025.mod`, failed immediately after
preprocessing with an Octave/Dynare wrapper-style undefined-name error and no
`Output` directory. The same isolated `.mod` file was retried under the same
adapter and produced Dynare exit 0 plus the expected results `.mat`.

D21 therefore records:

```text
first-pass parser exits: 64/64 exit 0
first-pass Dynare exits: 63/64 exit 0
effective Dynare exits after same-file retry: 64/64 exit 0
extractions from oo_.occbin.simul.piecewise: 64/64 EXTRACT_OK
```

The retry is preserved in `run/retry_results.tsv` and in the effective runtime
columns of `run/path_signature_summary.tsv`.

## Main Tables

```text
run/command_results.tsv
run/retry_results.tsv
run/path_signature_summary.tsv
run/branch_delta_summary.tsv
run/mechanism_group_summary.tsv
```

## Main Finding

The D21 mechanism shocks separate L64 and L68 but do not separate EQ8. Across
the eight finite candidates:

```text
all binding_count values are 0
L64 changes lambda-k/financial responses under lambda-k, QE-bond, QE-capital,
and CBL shocks
L68 changes lambda-k/financial responses, especially under QE-bond and
QE-capital shocks
EQ8 deltas are zero or numerical roundoff for all D21 mechanism shocks
```

The largest branch effects are financial/intermediary effects, not direct
QE/CBL measurement effects. The `qe_cbl_max_abs` averages are the same across
branch comparisons for these shocks, while `lambda_k_max_abs`,
`financial_max_abs`, `mu_p1`, and `n_p1` move with L64 and L68.

Representative maximum absolute branch deltas by mechanism:

| branch | mechanism | max `lambda_k` delta | max financial delta | max macro delta | max capital/investment delta | max `mu_p1` delta |
| --- | --- | ---: | ---: | ---: | ---: | ---: |
| L64 | lambda-k | 0.875320 | 0.875320 | 0.009270 | 0.052975 | 0.885939 |
| L64 | QE bond | 0.749161 | 0.723186 | 0.005843 | 0.038498 | 0.507870 |
| L64 | QE capital | 2.926090 | 2.926090 | 0.022823 | 0.108840 | 1.983651 |
| L64 | CBL | 0.159213 | 0.159213 | 0.000786 | 0.006684 | 0.159213 |
| L68 | lambda-k | 0.331068 | 0.331068 | 0.002572 | 0.005467 | 0.335084 |
| L68 | QE bond | 1.059594 | 1.033619 | 0.004657 | 0.010335 | 1.578934 |
| L68 | QE capital | 0.720641 | 0.720641 | 0.006142 | 0.070234 | 1.434229 |
| L68 | CBL | 0.273544 | 0.273544 | 0.001061 | 0.002097 | 0.273544 |
| EQ8 | all D21 mechanisms | 0 | 0 | 0 | 0 | roundoff only |

Mechanism-group averages:

| shock | binding counts | mean lambda-k max | mean financial max | mean QE/CBL max | mean macro max |
| --- | --- | ---: | ---: | ---: | ---: |
| `lk_p005` | 0 | 9.40589175164 | 9.40589175164 | 8.34060048976e-16 | 0.0452733764202 |
| `lk_m005` | 0 | 9.40589175164 | 9.40589175164 | 8.34060048976e-16 | 0.0452733764202 |
| `qeb_p025` | 0 | 2.80838020385 | 2.81487394559 | 0.511852792561 | 0.0231935762698 |
| `qeb_m025` | 0 | 2.80838020385 | 2.81487394559 | 0.511852792561 | 0.0231935762698 |
| `qek_p025` | 0 | 9.55310142186 | 9.55310142186 | 0.4521578125 | 0.0927134658304 |
| `qek_m025` | 0 | 9.55310142186 | 9.55310142186 | 0.4521578125 | 0.0927134658304 |
| `cbl_p025` | 0 | 12.541390487 | 12.541390487 | 0.25 | 0.00833482031289 |
| `cbl_m025` | 0 | 12.541390487 | 12.541390487 | 0.25 | 0.00833482031289 |

## Interpretation

D17-D21 now give a useful runtime map of the finite branch family:

- L64 is the dominant financial/intermediary hotspot under monetary shocks and
  remains important under lambda-k and QE-capital shocks.
- L68 is not silent; it matters especially for QE-bond and QE-capital financial
  responses.
- EQ8 is invisible under monetary shocks and under D21 mechanism shocks, but
  D20 proved it is visible under direct investment shocks.
- None of these small D21 mechanism shocks bind the OccBin constraint, so D21
  is not a ZLB policy diagnostic and not QE/CBL policy validation.

The source-witness hierarchy is unchanged. The planning-leading candidate
remains `cand_l64a_l68a_eq8a`; the seven other finite candidates remain live
stress/comparator branches.

## Decision

```text
CLOSED_PASS_WITH_LIMITS_D21_TARGETED_LAMBDAK_QE_CBL_MECHANISM_DIAGNOSTIC
D21_ALL_64_PARSER_PREFLIGHTS_EXIT_0
D21_FIRST_PASS_63_OF_64_DYNARE_OCCBIN_RUNS_EXIT_0
D21_SAME_FILE_RETRY_REPAIRED_ONE_TRANSIENT_WRAPPER_WORKSPACE_FAILURE
D21_EFFECTIVE_64_OF_64_DYNARE_OCCBIN_RUNS_EXIT_0
D21_ALL_64_EXTRACTIONS_EXIT_OK
D21_SMALL_MECHANISM_SHOCKS_NONBINDING_FOR_ALL_CANDIDATES
D21_L64_AND_L68_AFFECT_FINANCIAL_MECHANISM_SIGNATURES
D21_EQ8_SILENT_UNDER_LAMBDAK_QE_CBL_MECHANISM_SHOCKS
D21_NEXT_BOUNDARY_BRANCH_EVIDENCE_SYNTHESIS_AND_CANDIDATE_DECISION_GATE_OR_POLICY_BINDING_LADDER
ALL_EIGHT_FINITE_CANDIDATES_RETAINED
L64C_REMAINS_SOURCE_BOUNDARY_NOT_EXECUTABLE_CANDIDATE
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Environment Notes

The usual Dynare/Octave warnings appear in logs:

```text
dynare.m shadows a core library function
X13 binary is not available
ignoring const execution_exception while preparing to exit
```

They are not D21 blockers because effective runtime exits were 0 and saved
result extraction from `oo_.occbin.simul.piecewise` succeeded for all 64 rows.
