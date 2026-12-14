# C.77 Source/Runtime Hypothesis Ranking

Date: 2026-05-16T22:32:37+05:00
Status: branch-ranking update.

## Surviving Worlds

| World | Current rank | Support | Weakness | Next test |
| --- | --- | --- | --- | --- |
| Paper bank-held primitive world | 1 | matches intermediary-entry intuition and C.77 non-equivalence proof | needs full banker primitive derivation | derive new-banker transfer from previous bank-held assets |
| YAML aggregate shortcut world | 2 | source YAML line uses aggregate variables | not generically equivalent under market clearing | inspect generation/runtime semantics |
| Alias/special-case world | 3 | possible if household/QE residuals are restricted | requires strong restrictions | test restrictions in branch diagnostics |
| Source-generation artifact world | 4 | plausible given paper/YAML mismatch | needs source generator evidence | inspect public tooling docs/code only with approval |
| Code bug candidate | 5 | possible only after alternatives fail | premature as a claim | reserve until shortcut/alias/artifact worlds rejected |

## Decision

The agent should not ask for human choice yet. The next safe action is to test the alias and
shortcut worlds by deriving restrictions and checking whether branch diagnostics or source
semantics can support them.
