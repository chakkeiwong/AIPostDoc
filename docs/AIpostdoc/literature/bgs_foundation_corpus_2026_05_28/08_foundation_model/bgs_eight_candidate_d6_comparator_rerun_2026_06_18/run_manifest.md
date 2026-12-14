# Run Manifest: D6 Eight-Candidate Comparator Rerun

Date: 2026-06-18

| field | value |
| --- | --- |
| git commit | `d2104e73a90fbebaabb2df295fddd7a1ff59831c` |
| plan | `docs/plans/bgs_eight_candidate_d6_comparator_rerun_plan_2026_06_18.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/` |
| Octave | `GNU Octave, version 6.4.0` |
| Dynare package | `5.0-1build1` |
| GPU | `N/A` |
| random seeds | `N/A` |
| data version | `N/A` |
| command table | `run/command_results.tsv` |
| retry table | `run/retry_results.tsv` |
| summary table | `run/d6_summary.tsv` |

## Command Summary

Primary runner:

```text
run/run_d6_comparator.sh
```

Summary command:

```text
python3 run/summarize_d6_comparator.py
```

## Accepted Output Inventory

The accepted D6 result uses:

```text
7 direct result matfiles
1 clean-retry result matfile for cand_l64a_l68a_eq8a
8 direct/postrun parser JSON artifacts plus 1 clean-retry parser JSON artifact
```

The original failed `cand_l64a_l68a_eq8a` logs remain preserved under `run/logs/` and are not used
as an accepted model diagnostic pass.

