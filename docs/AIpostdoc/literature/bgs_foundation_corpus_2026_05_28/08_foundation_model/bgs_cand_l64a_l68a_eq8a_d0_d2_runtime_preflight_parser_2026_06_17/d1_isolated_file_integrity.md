# D1 Isolated File Integrity

Date: 2026-06-17

## Question

Is the isolated runtime copy byte-identical to the intended candidate source file?

## Files

| role | path |
| --- | --- |
| source candidate | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/run/cand_l64a_l68a_eq8a.mod` |
| isolated copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d0_d2_runtime_preflight_parser_2026_06_17/run/cand_l64a_l68a_eq8a.mod` |

## Hash Evidence

```text
a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c  source candidate
a8f261f1cae527974f92e2a8d413ace5767ce9c59f3e68b09f5c0d26e275638c  isolated copy
```

Line counts:

```text
source candidate: 545 lines
isolated copy:    545 lines
```

Candidate header in isolated copy:

```text
candidate_id = cand_l64a_l68a_eq8a
branch_vector = L64-A,L68-A,EQ8-A
YAML_AS_TARGET_WITNESS_NOT_ORACLE
BRANCH_TRUTH_NOT_CERTIFIED
```

## D1 Verdict

```text
ISOLATED_FILE_HASH_MATCH
ISOLATED_FILE_LINE_COUNT_MATCH
SOURCE_CANDIDATE_NOT_EDITED
YAML_NOT_EDITED
SAFE_TO_RUN_D2_PARSER_ONLY
```

## Non-Claims

Hash equality only says the isolated file is the intended candidate. It does not say the equations
are correct, the steady state exists, the branch is true, or the candidate is the final BGS model.

