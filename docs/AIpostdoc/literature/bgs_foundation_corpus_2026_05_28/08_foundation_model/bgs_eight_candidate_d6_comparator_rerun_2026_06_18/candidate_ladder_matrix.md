# Candidate Ladder Matrix

Commands: parser precheck, Octave/Dynare executing `resid(1); steady; check; model_diagnostics;`, then parser postrun JSON preservation.

| candidate | L64 | L68 | EQ8 | parser_pre_exit | initial_dynare_exit | dynare_exit | parser_post_exit | dynare_equations | resid_nonzero | resid_max_abs | resid_stage | steady_stage | check_stage | unstable_eigenvalues | forward_looking_variables | diagnostics_stage | first_blocker | runtime_note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand_l64a_l68a_eq8a | A | A | A | 0 | 139 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER_AFTER_CLEAN_RETRY | PASS_AFTER_CLEAN_RETRY_INITIAL_DYNARE_EXIT_139 |
| cand_l64a_l68a_eq8b | A | A | B | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64a_l68b_eq8a | A | B | A | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64a_l68b_eq8b | A | B | B | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64b_l68a_eq8a | B | A | A | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64b_l68a_eq8b | B | A | B | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64b_l68b_eq8a | B | B | A | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
| cand_l64b_l68b_eq8b | B | B | B | 0 | 0 | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_RANK_CONDITION_VERIFIED | 12 | 12 | NO_OBVIOUS_PROBLEMS | NO_D6_BLOCKER | DIRECT_PASS |
