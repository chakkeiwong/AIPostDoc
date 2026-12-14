# Revision Round 1 Discrepancy Ledger

Date: 2026-06-15

Artifact under repair:
`thesis_snapshot_08_sw_occbin_boehl_bgs_delta.tex`

## Skeptical Pre-Run Audit

Question: would another short artifact or runtime/debugging pass answer the PI's current question?

Verdict: no. The current frontier is a paper-closed derivation read. The first PDF is useful but still contains self-containment warnings and compressed derivation phrases. Runtime, `.mod` edits, YAML edits, candidate elimination, or another governance report would not answer whether the background chapters can be read without the original papers open.

Execution rule for this round: every material discrepancy below must either become a same-TeX repair in the current derivation chapter or remain as an explicit blocker. Review notes alone do not count.

## Paper-Closed Questions

| chapter | would a reader still need the source open? | discrepancy | repair target |
| --- | --- | --- | --- |
| Preface / GK handoff | partly | The draft still says parts are "not self-contained" even though the new target is paper-closed readability. | Replace self-condemning wording with a positive paper-closed reading standard and note that later chapters continue the bridge. |
| SW consumption | yes | Habit Euler coefficients are stated after a short marginal-utility explanation, but the algebra from marginal utility to the three coefficients is not written out. | Add a displayed log-marginal-utility-to-Euler derivation using `H=h/\gamma`. |
| SW price Phillips curve | yes | The text says "standard New Keynesian pricing logic" but does not show the reset-price recursion and price-index closure. | Add a compact reset-price and aggregate-price derivation explaining the coefficients and sign. |
| SW wage Phillips curve | yes | The text says the wage equation mirrors price setting, but a reader still needs the source appendix for the wage-reset timing and indexation terms. | Add a compact wage-reset recursion and wage-index closure. |
| Boehl OBC spell solution | partly | The closed-form expression is copied correctly but the geometric sum and terminal-condition substitution are too compressed for paper-closed reading. | Add a line-by-line spell-recursion derivation after the current closed-form equations. |
| BGS direct household holdings | yes | Direct-holding FOCs are stated, but the division by the deposit FOC and the linearized form are not unpacked. | Add a derivation from the household budget FOCs and explain the linear row. |
| BGS bank linearization | yes | Linearized shadow FOCs are stated, but the link from `nu=lambda mu/(1+mu)` to the reported log-linear rows is compressed. | Add the local derivative and explain why the liquidity and net-worth terms enter the capital-demand row. |

## Round 1 Same-TeX Patch List

1. Patch preface/GK handoff language to remove stale "not self-contained" phrasing.
2. Add SW habit Euler coefficient derivation.
3. Add SW price and wage Phillips curve derivation scaffolds.
4. Add Boehl closed-form spell algebra notes.
5. Add BGS direct-holding and bank-linearization derivation notes.

## Non-Claims

This round does not claim final BGS correctness, a singleton corrected model, executable readiness, runtime readiness, simulation validity, estimation validity, or that all derivations are complete. It is one paper-closed self-containment repair round on the current mathematical PDF.
