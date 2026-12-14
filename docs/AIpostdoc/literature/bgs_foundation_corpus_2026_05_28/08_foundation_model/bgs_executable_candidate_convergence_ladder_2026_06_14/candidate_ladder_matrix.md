# Candidate Ladder Matrix

Commands: parser, then Octave/Dynare executing `resid(1); steady; check; model_diagnostics;`.

| candidate | L64 | L68 | EQ8 | parser_exit | ladder_exit | dynare_equations | resid_nonzero | resid_max_abs | resid_stage | steady_stage | check_stage | diagnostics_stage | first_blocker |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| cand_l64a_l68a_eq8a | A | A | A | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64a_l68a_eq8b | A | A | B | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64a_l68b_eq8a | A | B | A | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64a_l68b_eq8b | A | B | B | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64b_l68a_eq8a | B | A | A | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64b_l68a_eq8b | B | A | B | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64b_l68b_eq8a | B | B | A | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
| cand_l64b_l68b_eq8b | B | B | B | 0 | 0 | 79 | 0 | 0 | PASS | PASS | PASS_OR_OUTPUT_PRESENT | OUTPUT_PRESENT | NO_FIRST_LADDER_BLOCKER |
