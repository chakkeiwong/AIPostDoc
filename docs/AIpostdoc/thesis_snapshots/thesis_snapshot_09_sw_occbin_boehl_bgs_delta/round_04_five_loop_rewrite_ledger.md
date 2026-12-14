# Round 4 Five-Loop Rewrite Ledger

Date: 2026-06-16

Subplan:
`docs/plans/bgs_round4_source_surpassing_forensic_derivation_execution_plan_2026_06_16.md`

## Loop Ledger

| loop | objective | review finding before rewrite | same-TeX action | local verdict |
| --- | --- | --- | --- | --- |
| 1 | Source-copy map and OccBin/Boehl spell intuition | The method chapter had matrix recursion but lacked a learner-visible scalar example showing why spell duration changes the current solution. | Added `Scalar Asset-Price Example: Why Duration Matters` using the GI2015 scalar schedule and explicit one- vs two-period binding derivations. | Pass: the chapter now shows why OBC is not a static max rule. |
| 2 | BGS Appendix C source-order row coverage | BGS policy, liquidity, fiscal, bond, and purchase rows were present but too abrupt; source order was not visible enough. | Added source-order maps and derivations for C.39-C.43 and C.78-C.85. | Pass: the reader can now see how the rows arise from Appendix C.4/C.5 level equations and measurement definitions. |
| 3 | Whole-document notation and timing coherence | New material increased risk of mixing actual/notional rates, gross/net conventions, bank-held/total stocks, and liquidity scaling. | Added `Coherence Rules That The Delta Must Preserve` table. | Pass: key cross-source conventions are visible in the PDF body. |
| 4 | Hidden algebra and assumption fill | The BGS max row was not yet written as a Boehl/OccBin selector in BGS notation. | Added `Source-compressed fill-in: the BGS spell index` with selector and spell inequalities. | Pass: the BGS lower-bound row is now linked to the OBC verification object. |
| 5 | Self-containedness and common-sense rewrite | The final stop section was too short and did not clearly tell a PI what the document solves versus what remains forensic. | Expanded `Where The Derivation Still Stops`. | Pass: the handoff now states the solved chain, remaining conflicts, and why runtime debugging remains premature. |

## Package Verdict

All five required local loops produced same-TeX deltas. The loop count was not
used as the success criterion; each loop closed or narrowed a named
self-containedness gap.

## Remaining Gaps

The document still does not derive every BGS Appendix C row at textbook
appendix depth. The next major gap is a complete source-annotated row table
for all remaining BGS equilibrium and observable equations, followed by
branch-node derivations against that table.
