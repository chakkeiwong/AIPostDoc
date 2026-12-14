# Independent review of root-owned mathematical repairs

Reviewer: `math_plan_review`; implementer: root. Date: 2026-10-21.
Status: bounded source and algebra review passed, and all six initial findings
were checked in the frozen integrated-v4 PDF. The subsequent continuous review
identified RR-03–07, which require repair and verification in the next build.
This review does not cover every equation in Chapters 1–5 and 12–13, and does
not certify the complete document.

## Scope and skeptical preflight

The targets are the repaired Calvo bridge, hard-cap illustration, bank
homogeneity and spread conditions, external-habit MRS, raw-growth investment
coefficient, indexed Phillips-curve collection, liquidity accounting and
C.38/YAML fixed points, lower-bound coordinates, observations, and the ensemble
filter. The comparator is the manuscript's stated level problem, rather than
the implementer's algebra-check output. No implementer verification code was
imported or reused. `root_repair_independent_math_check.py` reconstructs the
derivatives and collections directly and records the six reviewed TeX hashes
in `root_repair_independent_math_checks.json`.

Preflight passed for this bounded diagnostic: the target is conditional
algebraic equality, not a numerical model run or statistical ranking. Exact
nonzero residuals veto the relevant derivation. The chosen local quadratic
installation cost reproduces the derivatives at the stated expansion point;
it does not establish a global adjustment technology. Scalar ensemble moments
are population calculations used to test the need for measurement noise in
member innovations; finite-ensemble accuracy is not being measured. A clean
residual cannot establish correct manuscript transcription, complete source
fidelity, rendering or human comprehension.

## Independently reconstructed results

| Chain | Reconstruction and verdict | Boundary |
|---|---|---|
| Calvo profit to reset FOC | Differentiating `(P−MC)Y(P/Pa)^−eps` gives the direct margin plus demand loss. Multiplication by `−P/(eps−1)` produces exactly the displayed markup-error bracket. | Requires fixed common nominal marginal cost, demand elasticity above one and aggregate discount weights taken as given. |
| Reset FOC to NKPC | At the symmetric zero-inflation steady state the bracket is zero, so first-order weight movements vanish. Geometric weights give the reset recursion; the price-index derivative yields the stated slope. | Indexation and Kimball demand are absent in this Chapter 1 benchmark. |
| Hard-cap market | Market clearing, `H=10s`, `A<=80` and complementarity give spreads 4, 2 and 0 for purchases 0, 20 and 40; all allocations clear and respect the cap. | A fixed-price teaching market; no full DSGE equilibrium or historical BGS magnitude is inferred. |
| Bank continuation | A finite optimized value homogeneous in the sole individual state net worth is proportional to that state. Substituting its marginal continuation into the linear cash law produces linear portfolio coefficients. | Homogeneity in several states alone is insufficient; persistent liquidity is separately qualified. |
| Bank FOCs/capacity | Direct Lagrangian differentiation gives `(1+lambda)nu=lambda*diversion weight`; substitution gives adjusted leverage `eta/(theta−nu)`. | Interior holdings; positive denominator and finite value; equality can bind weakly with zero multiplier. |
| Habit consumption | Differentiating the external-habit utility gives the printed multiplier and household MRS `X L^sigma_l`. Substitution of the MRS wage gives the labor coefficient, and two-date collection gives the consumption equation. | The market wage includes a union markup and cannot replace the MRS wage without adjustment. |
| Investment | Differentiating current installation and the following period's investment-growth denominator gives two dates. Expanding raw growth at gamma contributes `gamma² S''(gamma)`. Collection gives the displayed denominator `(1+b)gamma²S''`. | Primitive efficiency and divided shock differ; capital accumulation carries the corresponding scale. |
| Indexed prices | Substituting indexed reset and aggregation equations gives the no-shock indexed NKPC. The repaired text then introduces the markup disturbance as an extra stochastic contribution before collecting inflation. | This section imports Kimball pass-through from the source study chapter; it is not a second derivation of that elasticity. |
| Gross versus net output | Fixed-cost production gives gross-output log movement `y/phi_p`. Substitution into the labor FOC yields `mc=w−a+alpha(l−k_s)`. | Literal BGS row discrepancies are disclosed rather than asserted to be equivalent. |
| Liquidity funding | Expanding repayment on `Ak+Ab−N−L` gives the funding spread `(Rd−RL)L` exactly. | All quantities use real funding units and consistent payoff dates. |
| C.38 and YAML | Solving the two affine recursions gives the two distinct printed fractions. C.38 retains the multiplier ratio and direct funding spread; YAML contains `bY theta rho Omega R`. | Algebraic uniqueness requires nonzero denominator; summing a continuation also needs modulus below one and a terminal condition. No numerical comparison was run. |
| Lower bound and rate measurement | `r=log(R/Rbar)` gives floor `log(Rmin/Rbar)`. Differentiating the net-rate measurement gives Jacobian `Rbar`; the log-rate observable is a separate function. | Historical code's mean-plus-deviation proxy is not silently relabeled as the exact measurement. |
| EnKF | Anomalies have dimensions nx×J and nz×J, so the gain is nx×nz. Centering limits rank to J−1. In a scalar linear population calculation, perturbed innovations supply `K²R` and recover the posterior covariance. | J>nz is necessary, not sufficient. The finite-ensemble nonlinear BGS update remains an approximation. |
| Chapter 13 continuation | Finite affine iteration yields `N^k x + sum N^i d`; the terminal selector imposes ordinary controls and must have full rank in current controls. The scalar continuation is explicitly imposed unless separately derived. | Finite powers do not prove terminal stability, regime validity or stochastic uniqueness. |

The CPU diagnostic completed with 24 exact residuals equal to zero. It uses
Python and SymPy only and records versions, wall time, command and source
hashes. No simulation, GPU work, estimation, new calibration or external model
call was performed.

The algebra JSON retains the actual source hashes at the time of that check;
it is not relabeled as a check run on a later source tree. The follow-up
rendered review targets integrated_v4, PDF SHA-256
`65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`.
Its exact build-source hashes, 119 actually inspected pages and segment
records are in `root_repair_continuous_render_review.json` and its Markdown
companion. The root-authored mathematical chains were reread in that rendered
context. Later source edits still need a new PDF check.

## Source witnesses

The inspected primary BGS text is
`docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt`,
lines 2831–2853, corresponding to Appendix C.35–C.38 on printed page 51.
C.38 contains the direct funding spread under Omega and the separate
survival/persistence/multiplier-ratio continuation. The recovered author
`03_code_and_replication_sources/bgs_rnk_exo.yaml` in the same corpus, lines
166 and 204, defines `betabar=beta*gamma^(-sig_c)` and the distinct `NU_CBL`
fraction. These inspections substantiate the stated nonequivalence; they do
not decide which full empirical model should be promoted.

## Findings and dispositions

| ID | Finding | Disposition |
|---|---|---|
| IR-01 | Chapter 5's no-shock reset/aggregation pair was said to produce an equation with a markup shock. | Root derives the no-shock equation first, then explicitly adds the stochastic markup contribution. Verified in source and v4 PDF 80; closed for v4. |
| IR-02 | The investment transition said a financial spread could raise Q without specifying spread compression. | Compression raises Q for given expected payoff. Verified in source and v4 PDF 75; closed for v4. |
| IR-03 | Chapter 12 described liquidity as divertible while the incentive inequality subtracts its relief. | Liquidity reduces the diversion opportunity. Verified in source and v4 PDF 204; closed for v4. |
| IR-04 | Chapter 4's purchase arithmetic assumed bank sellers without stating the fixed household-holding condition locally. | Fixed supplies/household holdings and bank sellers precede the arithmetic. Verified in source and v4 PDF 61–66; closed for v4. |
| IR-05 | Chapter 13 says the bank seller receives a settlement deposit, then assumes deposits are retired in the transaction. | Sale proceeds retire deposit funding, without a household-deposit asset appearing on the bank's balance sheet. Verified in v4 PDF 223–225; closed for v4. |
| IR-06 | Attached-number typos near the hard-cap example and utilization/shock-scale prose. | Originally reported locations repaired in v4. New caption and chapter-number instances on PDF 2–3 and 49 are tracked separately under RR-04. |

The continuous rendered review found additional defects: RR-03 overlapping
diagram corners (PDF 36), RR-04 attached-number copy errors (PDF 2–3 and 49),
RR-05 the missing interiority qualification for the investment optimum
(PDF 25), RR-06 the incorrect information interpretation of replacing a future
rental payoff by today's rent (PDF 43), and RR-07 realized versus expected
inflation in the real deposit payoff (PDF 213). The companion record states
the required corrections. Root owns integration, and the next frozen PDF must
be inspected before these findings close.

These findings concern reader-facing premises or propagation, not a request
to alter historical model results. Final rendered inspection and final-source
hash binding remain necessary. This independent mathematical pass is not
independent whole-document reader acceptance or PI approval.

| Decision | Primary criterion | Veto status | Main uncertainty | Next action | Not concluded |
|---|---|---|---|---|---|
| Retain reviewed repairs provisionally | Conditional derivatives and coefficient collections follow; IR-01–06 verified in v4 | 24 exact checks pass; RR-03–07 require post-v4 closure | Later transcription, source boundaries and changed rendered sequence | Inspect the next frozen candidate and independently close the RR findings | Whole-document mathematical truth or release acceptance |
