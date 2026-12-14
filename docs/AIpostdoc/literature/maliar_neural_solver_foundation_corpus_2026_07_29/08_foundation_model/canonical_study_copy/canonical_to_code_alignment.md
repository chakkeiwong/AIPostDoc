# Canonical Study Copy To Code Alignment

Date: 2026-07-30
Status: `SOURCE_SEQUENCE_ALIGNED_WITH_CONCRETE_NOTEBOOK_DEFECT`

## Scope

This alignment follows the Maliar--Maliar--Winant (2021) consumption-saving
example. The published paper controls the mathematical target. The captured
notebook is an implementation witness, not an oracle.

| Source object | Paper anchor | Notebook location | Verdict | Consequence |
| --- | --- | --- | --- | --- |
| Consumption-saving problem and four exogenous shocks | Section 4, equations (20)--(23) | Cells 6--8 | Structurally aligned | Preserve the paper's timing and shock meanings |
| Consumption share and normalized multiplier | Section 4.2 | Cells 12 and 16 | Aligned | Output transforms encode `0 <= c/w <= 1` and multiplier positivity |
| Fischer--Burmeister complementarity | Equations (24)--(25) | Cells 10--11 and residual `R2` in Cell 21 | Equivalent up to the recorded argument/sign convention | Test equivalence after squaring/weighting; do not infer global optimality |
| Euler residual | Section 4.1 and the Euler method in Section 2.3 | `R1` in Cell 21 | Structurally aligned | Published timing and shock identity control |
| Independent two-draw AiO product | Equations (11)--(12), Definition 2.7 | Cells 23--24 | Identity visible; implementation defect present | Preserve independent streams but correct the shock argument order before any reproduction |
| Random state domain | Section 4.2 | Cells 8 and 24 | Aligned at design level | Domain choices remain defaults requiring target-specific review |
| ADAM training | Algorithm 1; Section 4.2 | Cells 29 onward | Structurally aligned | Architecture, learning rate, and budget remain paper baselines, not universal defaults |
| Fresh accuracy check | Section 4.2, 8,192 states and 10-node Gauss--Hermite rule | Notebook training plots only partially expose this procedure | Incomplete executable witness | A future reproduction needs an independent evaluator matching the paper's accuracy description |

## Concrete Notebook Defect

Cell 21 defines

```text
Residuals(e_r, e_delta, e_q, e_p, r, delta, q, p, w)
```

but Cell 24 calls it as

```text
Residuals(e_r, e_delta, e_p, e_q, r, delta, q, p, w).
```

The third and fourth innovation arguments are swapped. This is material
because the notebook calibrates different persistence and innovation scales
for permanent income `p` and transitory income `q`. The published equations
and the function body imply that `e_q` must drive `qnext` and `e_p` must drive
`pnext`. A future reproduction must correct the call order and include a
regression test that assigns distinct deterministic values to the two shock
streams.

## Current Executable Boundary

The notebook was captured and inspected but not executed. No source-faithful
local adapter exists. Accordingly, the canonical study copy passes source/code
alignment only for planning a repair and reproduction; it does not pass the
executable baseline stage.
