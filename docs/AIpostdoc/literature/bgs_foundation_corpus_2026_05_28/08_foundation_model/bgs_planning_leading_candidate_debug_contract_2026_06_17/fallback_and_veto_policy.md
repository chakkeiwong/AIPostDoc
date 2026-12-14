# Fallback And Veto Policy

Date: 2026-06-17

## Purpose

Prevent a future debug run from becoming an ad hoc model-editing exercise.

The future debug package may start from:

```text
cand_l64a_l68a_eq8a
```

but failures must route through predeclared candidate-family logic.

## Candidate Fallback Policy

| observed future failure pattern | first interpretation | allowed fallback | forbidden reaction |
| --- | --- | --- | --- |
| banker SDF row/sign/timing failure centered on C.75 / YAML line 64 / shadow values | possible L64-A failure or source-timing mismatch | inspect `cand_l64b_l68a_eq8a`; keep `L64-C` as source-boundary if neither A nor B explains | edit sign/timing in place without branch label |
| new-bank net-worth failure centered on C.77/YAML line 68 and asset-market clearing | possible L68-A asset-base failure | inspect `cand_l64a_l68b_eq8a` | silently replace bank-held assets with total stocks |
| capital-law/return failure centered on C.59/EQ8/C62 | possible EQ8-A normalization or C62 timing issue | inspect `cand_l64a_l68a_eq8b`; also inspect C62/effective-capital dependency before branch demotion | claim SW/Pfeifer or BGS branch is wrong from one runtime signature |
| combined failure involving L64 and EQ8 rows | interaction rather than single-branch failure | inspect `cand_l64b_l68a_eq8b` only after single-branch comparators are checked | jump to all-comparator candidate |
| combined failure involving L68 and EQ8 rows | asset-base/capital-law interaction | inspect `cand_l64a_l68b_eq8b` only after single-branch comparators are checked | rewrite market-clearing identities ad hoc |
| flex output-gap/policy-rule failure | post-C.96 inclusion or OBC method problem | inspect flex block and OBC checklist before branch fallback | blame L64/L68/EQ8 branch without checking missing full-system rows |
| observable/spread/leverage failure | measurement/helper row issue | inspect helper/observable checklist | use measurement failure to kill structural branch |
| parafunc/steady-state ratio failure | steady-state witness or initialization issue | inspect parafunc status and copied/transformed formula | infer branch truth from initialization mismatch |
| OBC/ZLB bind/relax failure | method semantics/runtime issue | stop for OBC method contract; do not rank candidates by this alone | treat OccBin/OBC failure as structural candidate rejection |
| CBL/liquidity convention failure | measurement/convention guard | stop for CBL convention repair or scoped diagnostic | silently redefine liquidity units |

## Hard Vetoes

Any future debug package fails closed if it does any of the following:

```text
drops any of the eight candidates without a named source/evidence reason
authors L64-C as a candidate without a precise source equation or authorized parameterization
edits YAML
edits the model file outside the authorized isolated copy
uses a runtime pass as branch truth
uses a parser/steady/check pass as BGS correctness
omits post-C.96 flex/output-gap obligations
omits OBC method semantics while interpreting ZLB behavior
omits observable/data boundary while interpreting measurement rows
turns YAML into an oracle
```

## Branch Demotion Criteria

A branch can be demoted only if at least one holds:

| demotion basis | requirement |
| --- | --- |
| source contradiction | a precise source/code/predecessor witness contradicts the branch and the contradiction is recorded |
| predeclared diagnostic veto | a future run hits the branch-specific veto row under comparable conditions |
| economic incoherence | the branch violates a stated balance-sheet/timing/normalization contract and no repair is allowed within source evidence |
| final-report honesty | the branch is retained as unresolved rather than debugged further because source evidence is non-identifying |

## Policy Verdict

```text
FALLBACK_POLICY_PREDECLARED
AD_HOC_MODEL_EDITING_FORBIDDEN
BRANCH_DEMOTION_REQUIRES_SOURCE_OR_PREDECLARED_DIAGNOSTIC_BASIS
```

