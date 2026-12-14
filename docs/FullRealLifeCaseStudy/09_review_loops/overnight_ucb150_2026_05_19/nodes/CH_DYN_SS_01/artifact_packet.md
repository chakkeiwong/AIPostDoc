# Artifact Packet: CH-DYN-SS-01

Node: `CH-DYN-SS-01`
Purpose: 25 artifact-producing deltas for the Dynare diagnostic portfolio node.

| Tick artifact | Type | Evidence | Research delta |
| --- | --- | --- | --- |
| `DYN-T01` | source witness | `05_candidate_mods/mod_candidate_portfolio.md` | Confirms the portfolio has 17 branch reports and 14 diagnostic `.mod` files, so the current frontier is badge promotion rather than candidate discovery. |
| `DYN-T02` | source witness | `branches/bgs-branch-iter07-b/branch_report.md` | Identifies `bgs-branch-iter07-b` as the broad source-parity branch with parse/count/timing evidence. |
| `DYN-T03` | badge update | `branches/bgs-branch-iter07-b/branch_report.md` | Sets parse badge to `pass_static`; claim limit is diagnostic source parsing only. |
| `DYN-T04` | badge update | `branches/bgs-branch-iter07-b/branch_report.md` | Sets count badge to `pass_static` based on 75 equations/75 variables; no closure or solution claim follows. |
| `DYN-T05` | badge update | `branches/bgs-branch-iter07-b/branch_report.md` | Sets timing badge to `pass_static`; timing does not certify determinacy or OBC behavior. |
| `DYN-T06` | badge update | branch report residual smoke | Demotes residual badge to `partial_static` because 73 equations pass zero-placeholder smoke but two equations are unsupported. |
| `DYN-T07` | blocker refinement | branch report residual smoke | Converts residual blocker into a child-tool issue: bounded residual evaluator needs support for the unsupported equations before promotion. |
| `DYN-T08` | badge update | `diagnostic_candidate_mod.mod` placeholder comments/initvals | Sets steady-state badge to `blocked`; zero initvals and placeholder parameters are not a derived steady state. |
| `DYN-T09` | derivation task | YAML `calibration: parafunc` | Creates child node `CH-DYN-SS-01a-PARAMFUNC-PARITY` to compare parameter-function formulas before any steady-state vector. |
| `DYN-T10` | claim demotion | `diagnostic_candidate_mod.mod` parameter block | Demotes any "calibrated branch" reading to "placeholder diagnostic branch" unless parameter values are source-cited. |
| `DYN-T11` | claim demotion | `diagnostic_candidate_mod.mod` initval block | Demotes any zero-residual smoke interpretation to parser/local residual evidence, not steady-state evidence. |
| `DYN-T12` | dependency update | badge ladder | Marks determinacy badge as downstream of steady-state badge; it cannot be attempted honestly first. |
| `DYN-T13` | dependency update | OBC fixture portfolio | Marks OBC runtime badge as separate from source-parity count because `r=rn` is only a placeholder world. |
| `DYN-T14` | dependency update | CSV/YAML observable mismatch | Marks data-contract badge as blocked until observable inclusion/exclusion and covariance ordering are resolved. |
| `DYN-T15` | dependency update | state-space skeleton and portfolio notes | Marks likelihood-readiness badge as blocked until solved transition/state ordering exists. |
| `DYN-T16` | no-mod decision | 14 existing `.mod` files | Writes no-new-mod decision: branch proliferation is lower value than badge evidence for this node. |
| `DYN-T17` | candidate ranking | `bgs-branch-iter07-b` report | Ranks `iter07-b` as lead broad diagnostic candidate, not implementation-ready candidate. |
| `DYN-T18` | candidate ranking | `bgs-branch-iter05-a` report | Ranks `iter05-a` as reduced financial/QE closure microscope. |
| `DYN-T19` | candidate ranking | `bgs-branch-iter03-a` report | Ranks `iter03-a` as dominant banking microscope linked to C.75/C.77 worlds. |
| `DYN-T20` | candidate ranking | `bgs-branch-iter06-*` and `iter07-*` reports | Separates real-side frontier candidates from full implementation candidates. |
| `DYN-T21` | candidate ranking | `bgs-branch-iter09-obc-*` files | Classifies OBC `.mod` files as semantic fixtures, not full-model candidates. |
| `DYN-T22` | no-mod rule | governance and portfolio | Refines no-mod certificate rule: uncertainty does not block diagnostic candidates; insufficient world specification does. |
| `DYN-T23` | tool requirement | badge ladder | Adds DynareMCP `mod_badge_schema` need with statuses `pass/fail/blocked/not_applicable/not_attempted`. |
| `DYN-T24` | child frontier | node report | Orders child nodes: parameter functions, steady vector, determinacy, data mapping, likelihood readiness. |
| `DYN-T25` | claim registry diff | node report | Changes lead branch status to `source_parity_diagnostic_with_blocked_promotion_badges`. |

