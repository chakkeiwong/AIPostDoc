# Branch-Conditioned Model Atlas

Date: 2026-05-16T21:53:52+05:00
Objective class: `research_salvage`
Status: partial atlas built from diagnostic `.mod` branches and branch reports.

## Interpretation

This atlas is evidence, not a corrected model. It shows that a model atlas can be built now from
candidate `.mod` files, YAML-derived source branches, problem cards, and scorecards. The correct
status is not "no atlas"; it is "branch-conditioned atlas exists, with unresolved closure and
derivation gates."

## Branch Inventory

| Branch | Group | `.mod` | Eq/Var | Status | Report |
| --- | --- | --- | --- | --- | --- |
| `bgs-branch-iter01-a` | static/pruned first-iteration branch | no | n/a | branch_survived_for_static_evidence; diagnostic `.mod` not generated | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter01-a/branch_report.md` |
| `bgs-branch-iter01-b` | static/pruned first-iteration branch | no | n/a | branch_blocked; diagnostic `.mod` not generated | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter01-b/branch_report.md` |
| `bgs-branch-iter01-c` | static/pruned first-iteration branch | no | n/a | branch_pruned; diagnostic `.mod` not generated | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter01-c/branch_report.md` |
| `bgs-branch-iter02-a` | banking sub-block candidate | yes | 2/10 | diagnostic_branch_survived_source_checks | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter02-a/branch_report.md` |
| `bgs-branch-iter02-b` | banking sub-block candidate | yes | 2/12 | diagnostic_branch_survived_source_checks | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter02-b/branch_report.md` |
| `bgs-branch-iter03-a` | banking sub-block candidate | yes | 9/16 | `diagnostic_branch_survived_source_checks`; not a corrected model. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter03-a/branch_report.md` |
| `bgs-branch-iter03-b` | banking sub-block candidate | yes | 9/18 | `diagnostic_branch_survived_as_yaml_shortcut_world`; not a corrected model. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter03-b/branch_report.md` |
| `bgs-branch-iter03-c` | banking sub-block candidate | yes | 9/16 | `diagnostic_branch_survived_as_review_debt_only`; not a corrected model. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter03-c/branch_report.md` |
| `bgs-branch-iter05-a` | surrounding financial closure slice | yes | 31/31 | surrounding-closure diagnostic branch, not a corrected model. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter05-a/branch_report.md` |
| `bgs-branch-iter06-a` | real-side/YAML-parity frontier | yes | 31/31 | diagnostic_real_side_frontier_survived_minimal_shock_processes. This is diagnostic only. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter06-a/branch_report.md` |
| `bgs-branch-iter06-b` | real-side/YAML-parity frontier | yes | 41/41 | diagnostic_actual_side_frontier_survived_with_boundary_drivers. This is diagnostic only. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter06-b/branch_report.md` |
| `bgs-branch-iter06-c` | real-side/YAML-parity frontier | yes | 52/52 | diagnostic_output_gap_frontier_survived_with_flexible_boundary_drivers. This is diagnostic only. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter06-c/branch_report.md` |
| `bgs-branch-iter07-a` | real-side/YAML-parity frontier | yes | 60/60 | diagnostic_actual_household_labor_frontier_survived. Diagnostic only. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-a/branch_report.md` |
| `bgs-branch-iter07-b` | real-side/YAML-parity frontier | yes | 75/75 | diagnostic_yaml_parity_branch_survived_source_timing_smoke. Diagnostic only. | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/branch_report.md` |
| `bgs-branch-iter09-obc-max` | OBC fixture | yes | 2/2 | diagnostic_or_static | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-max/branch_report.md` |
| `bgs-branch-iter09-obc-placeholder` | OBC fixture | yes | 2/2 | diagnostic_or_static | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-placeholder/branch_report.md` |
| `bgs-branch-iter09-obc-product` | OBC fixture | yes | 3/3 | diagnostic_or_static | `docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter09-obc-product/branch_report.md` |

## Variable Coverage Snapshot

This table lists high-frequency variables across diagnostic `.mod` branches. It is a starting point
for a typed model atlas, not a complete symbol dictionary.

| Variable | Branch count | Example branches |
| --- | ---: | --- |
| `bb` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `cbl` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `kb` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `n` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `nn` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `q` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `qb` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `rb` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `rd` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `rk` | 11 | `bgs-branch-iter02-a`, `bgs-branch-iter02-b`, `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b` ... |
| `lamb_k` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `mu` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `nu_b` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `nu_k` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `nu_n` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `omeg` | 9 | `bgs-branch-iter03-a`, `bgs-branch-iter03-b`, `bgs-branch-iter03-c`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a` ... |
| `r` | 9 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b`, `bgs-branch-iter09-obc-max`, `bgs-branch-iter09-obc-placeholder` ... |
| `rn` | 9 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b`, `bgs-branch-iter09-obc-max`, `bgs-branch-iter09-obc-placeholder` ... |
| `b` | 8 | `bgs-branch-iter02-b`, `bgs-branch-iter03-b`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `k` | 8 | `bgs-branch-iter02-b`, `bgs-branch-iter03-b`, `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `Pi` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `bh` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_qe_b` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_qe_b_GDP` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_qe_k` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_qe_k_GDP` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `g` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `kh` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `rr` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `u` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `y_gap` | 6 | `bgs-branch-iter05-a`, `bgs-branch-iter06-a`, `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `cap` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_i` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_p` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `i` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `keff` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `l` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `mc` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `mpk` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `w` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `y` | 4 | `bgs-branch-iter06-b`, `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `capf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `i_f` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `keff_f` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `kf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `lf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `mpkf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `qf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `rkf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `rrf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `wf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `yf` | 3 | `bgs-branch-iter06-c`, `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `c` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `c_h2m` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `c_r` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `eps_w` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `l_h2m` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `l_r` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `wh` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |
| `z` | 2 | `bgs-branch-iter07-a`, `bgs-branch-iter07-b` |

## Current Atlas Claims

- Branch reports: 17
- Diagnostic `.mod` files: 14
- Broadest branch by source count: `bgs-branch-iter07-b` with 75 equations and 75 variables.
- OBC semantics are represented by three distinct fixture worlds: literal max, product-zero, and
  placeholder equality.
- No branch is implementation-ready.

## Promotion Gates

1. Complete primitive derivations for household, real-side, and banking blocks.
2. Build a typed notation/timing dictionary.
3. Carry OBC inequality semantics into diagnostics.
4. Run steady-state and determinacy diagnostics only after closure assumptions are explicit.
5. Link data/measurement and state-space ordering before likelihood or TFP claims.
