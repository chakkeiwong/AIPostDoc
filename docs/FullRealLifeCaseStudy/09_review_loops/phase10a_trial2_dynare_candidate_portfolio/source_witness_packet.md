# Phase 10a Trial-2 Dynare Candidate Portfolio Source Witness Packet

Date: 2026-05-17
Target class: `chapter_package_candidate`
Iteration: Phase 10a Trial-2 substantive iteration 7 of 10

## Purpose

This packet records the evidence for the diagnostic Dynare `.mod` candidate portfolio. The purpose
is to preserve every candidate branch as a test instrument while preventing the existence of a
`.mod` file from being misread as implementation readiness.

## Inventory Facts

Local filesystem inspection found:

- 17 branch report files under `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/`;
- 14 `diagnostic_candidate_mod.mod` files under the same branch tree;
- 0 implementation-ready `.mod` files;
- 0 branches with admitted steady-state/determinacy/policy-runtime/data/likelihood gates.

## Witness Table

| ID | Path | Content | Use |
| --- | --- | --- | --- |
| `W-PORTFOLIO-DOSSIER` | `docs/FullRealLifeCaseStudy/03_research_dossiers/dynare_candidate_portfolio/chapter_dossier.tex` | earlier admitted diagnostic/tool-design dossier | starting point |
| `W-SCORE-01` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard.md` | iteration 1 static evidence/pruning | no `.mod` branch baseline |
| `W-SCORE-02` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_2.md` | C.76/C.77 diagnostic branches | banking branch fork evidence |
| `W-SCORE-03` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_3.md` | C.75 sign-world diagnostic branches | banker SDF fork evidence |
| `W-SCORE-05` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_5.md` | surrounding financial closure slice | dominant closure-slice evidence |
| `W-SCORE-06` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_6.md` | real-side frontier branches | real-side expansion evidence |
| `W-SCORE-07` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_7.md` | household/labor/YAML parity frontier | broad diagnostic branch evidence |
| `W-SCORE-09` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branch_scorecard_iteration_9.md` | OBC diagnostic fixtures | OBC semantics branch evidence |
| `W-BRANCH-REPORTS` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*/branch_report.md` | 17 branch reports | branch-level assumptions and outcomes |
| `W-MOD-FILES` | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/*/diagnostic_candidate_mod.mod` | 14 diagnostic `.mod` files | source-level test instruments |

## Branch Families

| Family | Branches | Role |
| --- | --- | --- |
| Iteration 1 static evidence | `iter01-a`, `iter01-b`, `iter01-c` | no `.mod`; initial pruning and evidence collection |
| Banking C.76/C.77 | `iter02-a`, `iter02-b` | paper bank-held vs YAML aggregate C.77 worlds |
| C.75/C.76/C.77 banking | `iter03-a`, `iter03-b`, `iter03-c` | YAML-minus dominant sign world, shortcut world, review-debt plus-sign world |
| Surrounding closure | `iter05-a` | financial/QE/market-clearing slice with exogenous real-side drivers |
| Real-side frontier | `iter06-a`, `iter06-b`, `iter06-c` | controlled real-side expansions |
| Household/YAML frontier | `iter07-a`, `iter07-b` | broadest source-backed diagnostic branch, still unsolved |
| OBC fixtures | `iter09-obc-max`, `iter09-obc-product`, `iter09-obc-placeholder` | policy/OBC semantics tests |

## Promotion Limits

The portfolio supports:

- branch comparison;
- hypothesis ranking;
- static source and timing review;
- future test selection.

The portfolio does not support:

- corrected BGS model admission;
- production Dynare readiness;
- steady-state or determinacy claims;
- OBC runtime validation;
- data/likelihood/TFP readiness.

