# Old Candidate Portfolio Disposition

Date: 2026-06-07

Sources inspected:

```text
docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/candidate_model_portfolio.md
docs/FullRealLifeCaseStudy/09_review_loops/deep_research_ops_stopguard300_2026_05_19/synthesis/SYNTH_SG300_255_candidate_model_ranking.md
docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*/diagnostic_candidate_mod.mod
```

## Disposition

The Stopguard300 portfolio is useful diagnostic history. It is not a corrected BGS model, not an
implementation-ready `.mod`, and not the starting baseline for the new reconstruction lane.

## Main Historical Lessons

| lesson_id | old artifact evidence | lesson for current plan |
| --- | --- | --- |
| `OLD-LESSON-001` | portfolio law says branch-local candidates are not corrected models | preserve portfolio as hypotheses only |
| `OLD-LESSON-002` | top ranked carrier was `DCM-DYN-ITER07B-DIAGNOSTIC-SOURCE-PARITY` | useful later for comparison, but cannot replace predecessor baseline |
| `OLD-LESSON-003` | C.77 and line-68 candidate appeared as branch-local banking candidate | carry mismatch into controlled delta after GK bank derivation |
| `OLD-LESSON-004` | OBC/data candidates existed without runtime validation | keep OBC and data as deferred method/measurement layers |
| `OLD-LESSON-005` | many candidates arose before a close executable predecessor baseline | avoid repeating wild candidate search |

## Candidate Portfolio Role Going Forward

| old candidate family | current role |
| --- | --- |
| diagnostic Dynare source-parity candidates | later regression comparison after SW/GK baseline exists |
| banking C.71/C.76/C.77 candidates | controlled bank-delta hypotheses after GK bank derivation |
| household C.52/C.55/C.56/C.57 candidates | controlled household-delta hypotheses after SW/GK household bridge |
| real-side C.58/C.67/C.68 candidates | controlled macro-delta hypotheses after SW backbone study-copy |
| data/OBC candidates | deferred method/measurement hypotheses after economic baseline |

## Hard Boundary

```text
Do not choose an old Stopguard300 candidate `.mod` as the new baseline. The old portfolio becomes
evidence to test against the predecessor-derived baseline, not the object that defines it.
```

## Verdict

```text
OLD_CANDIDATE_PORTFOLIO_PRESERVED_AS_DIAGNOSTIC_HISTORY
OLD_CANDIDATES_NOT_BASELINE
NO_SINGLETON_BGS_MODEL_PROMOTED_FROM_OLD_PORTFOLIO
```
