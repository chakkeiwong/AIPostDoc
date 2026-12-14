# Dynare Candidate Promotion Ladder

Date: 2026-05-16T22:11:09+05:00
Status: diagnostic portfolio ledger; no candidate is implementation-ready.

| Branch | Group | `.mod` | Eq/Var | Promotion ladder status | Required promotion tests |
| --- | --- | --- | --- | --- | --- |
| `bgs-branch-iter01-a` | static/pruned first-iteration branch | no | n/a/n/a | static_or_pruned_branch | preserve report as evidence; generate .mod only if branch reopens |
| `bgs-branch-iter01-b` | static/pruned first-iteration branch | no | n/a/n/a | static_or_pruned_branch | preserve report as evidence; generate .mod only if branch reopens |
| `bgs-branch-iter01-c` | static/pruned first-iteration branch | no | n/a/n/a | static_or_pruned_branch | preserve report as evidence; generate .mod only if branch reopens |
| `bgs-branch-iter02-a` | banking sub-block candidate | yes | 2/10 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter02-b` | banking sub-block candidate | yes | 2/12 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter03-a` | banking sub-block candidate | yes | 9/16 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter03-b` | banking sub-block candidate | yes | 9/18 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter03-c` | banking sub-block candidate | yes | 9/16 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter05-a` | surrounding financial closure slice | yes | 31/31 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter06-a` | real-side/YAML-parity frontier | yes | 31/31 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter06-b` | real-side/YAML-parity frontier | yes | 41/41 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter06-c` | real-side/YAML-parity frontier | yes | 52/52 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter07-a` | real-side/YAML-parity frontier | yes | 60/60 | diagnostic_branch | rank against primitives and branch scorecards |
| `bgs-branch-iter07-b` | real-side/YAML-parity frontier | yes | 75/75 | dominant_source_parity_diagnostic | primitive derivations, steady-state, determinacy, data/state-space gates |
| `bgs-branch-iter09-obc-max` | OBC fixture | yes | 2/2 | diagnostic_branch: OBC fixture | typed OBC runtime and inequality metadata |
| `bgs-branch-iter09-obc-placeholder` | OBC fixture | yes | 2/2 | diagnostic_branch: OBC fixture | typed OBC runtime and inequality metadata |
| `bgs-branch-iter09-obc-product` | OBC fixture | yes | 3/3 | diagnostic_branch: OBC fixture | typed OBC runtime and inequality metadata |

## Interpretation

The portfolio contains 17 branch reports and 14
diagnostic `.mod` files. The correct statement is not "no `.mod` exists." The correct statement is
that every `.mod` is a diagnostic branch instrument or fixture. Promotion requires primitive
derivations, closure, steady-state/determinacy diagnostics, OBC metadata, data/state-space gates,
and independent review.
