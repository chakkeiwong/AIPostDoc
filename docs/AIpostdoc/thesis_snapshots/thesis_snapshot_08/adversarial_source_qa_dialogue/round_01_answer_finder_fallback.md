# Adversarial Source-QA Dialogue Round 1: Answer-Finder Fallback

Reason for fallback: two Claude answer-finder attempts produced no usable output within the review window and were killed. Codex completed the answer-finder role from the rendered text only.

| Q | Verdict | Answer location | Reason |
| --- | --- | --- | --- |
| 1 | BLOCK | Section 1.3 household FOC fill-in | Habit marginal utility caveat, not full derivation. |
| 2 | PASS | Section 1.3 household FOC fill-in | Labor derivative is displayed. |
| 3 | PASS | Section 1.3 household FOC fill-in | Deposit Euler derivation is displayed. |
| 4 | PASS | Math reader timing convention; bank timing table | Timing of positions and returns is local. |
| 5 | PASS | Plain-English diversion story | Theta/Delta interpretation is local. |
| 6 | PASS | Three bank-solution objects; omega equation | Augmented SDF interpretation is local. |
| 7 | PASS | Bank optimization box; bank spread FOC fill-in | FOC-to-spread algebra is local. |
| 8 | PASS | Adjusted leverage section; aggregation | Phi and aggregation are locally explained. |
| 9 | PASS | Purchase inequality substitution | LSAP substitution is step-by-step. |
| 10 | PASS | Toy QE reallocation example | Delta comparison is numeric. |
| 11 | PASS | Purchase-effect annotation | Slack/binding distinction is local. |
| 12 | PASS | Household security-demand FOCs | Price division and safe-Euler subtraction are local. |
| 13 | PASS | Tiny kappa comparison; limiting cases | Kappa limits are local. |
| 14 | PASS | Long-yield pricing decomposition | Price/decomposition/yield definition are local. |
| 15 | PASS | Yield bridge; two-coupon example | Arrow chain and arithmetic are local. |
| 16 | BLOCK | Section 1.7.1 production payoff link | Marginal products asserted, no firm problem. |
| 17 | PASS | Production payoff link | Z, K, xi to Rk link is local. |
| 18 | PASS | Capital-producer FOC fill-in | Forward term is derived. |
| 19 | PASS | Capital-producer annotation and FOC | Q interpretation is local. |
| 20 | BLOCK | Calvo pricing role | Markup and reset FOC not derived enough. |
| 21 | BLOCK | Calvo pricing role | Price-index and real-effects mechanism too schematic. |
| 22 | PASS | Policy closure roles | Three policy jobs are local. |
| 23 | BLOCK | Policy closure roles | Fisher nominal-to-real mapping asserted, not derived. |
| 24 | BLOCK | Equilibrium closure map | Closure sufficiency remains map-level. |

Top BLOCK rows to patch: Q1, Q16, Q20, Q21, Q23, Q24.

Volume-growth guardrail: each BLOCK should produce same-chapter reader-facing TeX expansion unless an exact pre-existing answer is cited. No exact existing answer was adequate for these BLOCK rows.
