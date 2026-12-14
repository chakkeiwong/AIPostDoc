# Phase 10a Trial-2 Dynare Candidate Portfolio Notation And Timing Dictionary

Date: 2026-05-17
Target class: `chapter_package_candidate`

## Portfolio Status Terms

| Term | Meaning |
| --- | --- |
| `diagnostic_candidate_mod` | a `.mod` source file created to test a declared branch world |
| `branch_report` | documentation of branch assumptions, diagnostics, and decision |
| `source_timing_smoke` | static timing/source review, not Dynare runtime certification |
| `zero_placeholder_residual` | arithmetic residual check at declared placeholder values, not a steady state |
| `unsupported_residual` | local evaluator cannot handle a term such as literal `max` or deeper lag |
| `implementation_ready` | requires source, timing, steady state, determinacy, OBC/runtime, data contract, and review gates |

## Current Counts

| Object | Count | Interpretation |
| --- | ---: | --- |
| branch reports | 17 | diagnostic branch documentation exists |
| diagnostic `.mod` files | 14 | source-level test instruments exist |
| implementation-ready `.mod` files | 0 | no branch passed required gates |
| solved-state or determinacy certificates | 0 | no production Dynare promotion |

## Leading Diagnostic Branches

| Branch | Why it matters | Limit |
| --- | --- | --- |
| `bgs-branch-iter03-a` | dominant diagnostic banking branch with YAML-minus C.75 and paper bank-held C.77 | no full closure/data/OBC gates |
| `bgs-branch-iter05-a` | financial closure slice linking banking/QE/market-clearing/fiscal/policy witnesses | real-side drivers are explicit reductions |
| `bgs-branch-iter06-c` | broad real-side frontier with output gap/flexible boundary drivers | still diagnostic and partial |
| `bgs-branch-iter07-b` | broadest source-backed YAML-parity branch with 75 equations/variables | not solved; two unsupported residuals |
| `bgs-branch-iter09-obc-*` | three OBC semantic fixtures | no runtime OBC validation |

## Promotion Ladder

| Gate | Current status | Required future evidence |
| --- | --- | --- |
| source parse | partial/local | branch-specific parser record |
| symbol/equation count | partial/local | exact equation/variable/shock report |
| timing review | source-heuristic | DynareJSON or equivalent incidence |
| residual smoke | placeholder only | real steady-state candidate |
| steady state | blocked | primitive-consistent calibration/steady state |
| determinacy | blocked | Dynare or equivalent solution diagnostic |
| OBC runtime | blocked | supported occasionally binding constraint runtime |
| data contract | blocked | strict observable/date/unit/missingness contract |
| likelihood/TFP | blocked | solved transition/observation system and parity target |

## Rule

A diagnostic `.mod` file is a research instrument. It can falsify, rank, or expose a branch, but
it cannot certify the branch as the corrected BGS implementation.

