# Consolidating the central source-equation families

Reviewer: `/root/ch18_19_independent_review`, 2026-10-22. This is a concrete authoring proposal for `source/chapter_7_source_led_archive.tex`, based on reading the proposed source intervals and the completed continuous reading of frozen v16 in `central_review.md`. No manuscript was edited for this proposal. It does not certify the rewritten chapter, source correctness beyond the inspected evidence, or human acceptance.

The live source is being edited concurrently. At the marker/reference check its SHA256 was `f3e54e200b4ebaeffdc7bfa92b4819106f358da209cab61f1590f55468e5cc0f`. Line numbers below describe that inspection only; use the exact strings as edit boundaries. In particular, preserve the author's newly added C.52 habit substitution and uncollected Euler steps.

## Decision and skeptical preflight

Give each source-equation family one continuous derivation. Integrate its useful preview explanations into the point where their quantities first enter the algebra. The later derivation usually supplies the backbone, but its cross-references sometimes conceal dependence on an earlier preview. Removing previews without transferring those dependencies would make the chapter shorter and less self-contained.

The proposed consolidation passes that limited preflight because it keeps the source-order families, exact source discrepancies, intermediate algebra, historical-code identities, and uncertainty boundaries in the active chapter. It does not move essential derivations to an archive. Equation counts, reduced page count, and a successful build cannot establish improved comprehension. The next check is an uninterrupted reading of the merged TeX/PDF against the old passages, including every source/code qualification listed below.

The main preservation traps are:

- C.62 needs the preview's definition of net operating payoff, utilization cancellation, and collected first-order equation beside its final return row.
- The C.71 ladder currently says that its component expansions give the full equation “displayed above.” That corrected full equation lives in the preview and must move into C.71.
- A literal erroneous source row is not a duplicate of its corrected derivative. Preserve their distinction for C.71, C.75, and C.79.
- Source bank-held entry, the historical YAML hybrid using bank steady weights with total-stock deviations, and a full-total-asset comparator are three different objects.
- The final closure passage is a historical YAML witness where stated. Its compact capital-return formulas and liquidity helper do not inherit the source-led corrections merely by appearing next to them.

## Exact merge boundaries

All starts are inclusive and stops exclusive. “Merge source” means harvest the unique material into the destination before removing the redundant tour; these are not blind deletion ranges.

| Family | Merge-source interval | Retained or recomposed destination |
|---|---|---|
| C.52–C.68 | Start `BGS Appendix C.5 says that, except for direct household asset-holding rows and`; stop `\subsection{A Row-By-Row Ladder For C.52--C.68}`. Inspected lines 2322–2679. This includes the initial consumption/Fisher presentation and the entire `Original-Paper First Guide To The Nonfinancial Linear Rows`. | The row ladder, from that subsection heading to `\section{BGS Linearized Financial Block}` (lines 2680–3037). Retain the nonfinancial section heading, its useful opening paragraph, and the source-inheritance statement once. |
| C.69–C.77 | Start `\subsection{Original-Paper First Guide To The Financial Linear Rows}`; stop `\subsection{A Row-By-Row Ladder For C.69--C.77}` (3066–3527). | The row ladder to `\subsection{A Local Test For Discount-Factor And Entrant-Net-Worth Choices}` (3528–3940). Keep the financial section's scale definitions before it. |
| C.78–C.85 | Start `Fiscal and long-bond pricing rows include`; stop `\subsection{A Row-By-Row Ladder For C.78--C.85}` (4084–4211). This includes the initial fiscal/purchase displays and `\paragraph{Source-order derivation of C.78--C.85.}`. | The C.78–C.85 ladder to `\section{BGS Shock Processes And Policy-Tool States}` (4212–4366). |
| C.86–C.96 | Recompose the whole interval from `\section{BGS Shock Processes And Policy-Tool States}` to `The printed Appendix C shock rows do not by themselves define the entire` (4367–4988). Internal boundaries: `\subsection{C.86--C.96 As A State-Role Map}` and `\subsection{Process Mechanics Behind C.86--C.96}`. | One source-order shock section: brief common timing/variance explanation; C.86 through C.96 with each receiver and its process mechanics together; then innovation covariance and the generic state vector. Use the existing source-order paragraph headings as the organizing sequence. |
| Post-C.96 closure | Start `The printed Appendix C shock rows do not by themselves define the entire`; stop `\subsection{Full-System Rows As Mathematical Commitments}` (4989–5251). This includes `\paragraph{What the full YAML witness adds after C.96.}` and the entire `Why The Post-C.96 Rows Are Not Optional` subsection. | The final full-system passage, from `\subsection{Full-System Rows As Mathematical Commitments}` to `\section{Endogenous QE Rule Extension}` (5252–5541). Move the source pointer and unique definitions into it. |

Keep the local C.75/C.77 perturbation discussion between the financial and fiscal families: start `\subsection{A Local Test For Discount-Factor And Entrant-Net-Worth Choices}`, stop `Fiscal and long-bond pricing rows include` (3941–4083). It asks a different, useful question after the row derivations. The endogenous-QE extension and Applied Bridge are outside these merge ranges.

Several intervals contain `\BGSVisualPlacement` calls. Do not infer from duplicate prose that every associated graphic is dispensable. Retain any graphic that explains a distinct mechanism beside its merged paragraph; inspect the actual resulting placement. Conversely, a generic family recap should not force a second explanatory tour. Remove or rewrite the “guide has established / ladder now proves” boxes and transitions when their two-tour premise disappears.

## C.52–C.68: one nonfinancial derivation

Use the existing ladder's source order: consumption and deposit return; direct holdings; efficient wage; investment and accumulation; firms and returns; resource use; price and wage adjustment. The substantive opening should say once that Appendix C.5 imports SW except for direct holdings and the capital-return link. The repeated “what the paper states,” dependency graph, four-question checklist, and concluding block recap need not survive as separate stops.

### Displays that can appear once

The following pairs repeat the same result. A grouped equation may need its reference rewritten to the relevant retained member; do not give a group label a narrower meaning silently.

| Preview label(s) | Retained display / necessary local treatment |
|---|---|
| `eq:bgs-linear-consumption`, `eq:bgs-paper-c52-restated` | `eq:bgs-c52-derived-ladder`. Its rate bracket is the Fisher-substituted form of the ladder's deposit return. Keep the substitution beside the result. |
| `eq:bgs-deposit-fisher` | `eq:bgs-c53-c54-derived`; the two component rows are identical. |
| `eq:bgs-deposit-fisher-substitution` | Keep the combined identity once beside C.52/C.53–C.54, or show the direct substitution in the Euler row. It is an algebraic combination, not another stochastic law. |
| `eq:bgs-linear-direct-holdings` | `eq:bgs-c55-derived-ladder` and `eq:bgs-c56-derived-ladder`, respectively. |
| `eq:bgs-efficient-wage-derived` | `eq:bgs-c57-derived-ladder`; same coefficients in collected/uncollected notation. |
| `eq:bgs-linear-investment` | `eq:bgs-c58-derived-ladder`. |
| `eq:bgs-linear-capital` | `eq:bgs-c59-general-shock-scale` together with `eq:bgs-c59-source-shock-scale`; substitution of `chi_i` gives the preview row. Both the general row and scale definition are needed. |
| `eq:bgs-linear-production` | Production member of `eq:bgs-c63-c65-derived-ladder`. |
| `eq:bgs-capital-services-notation-repair` | Effective-services member of `eq:bgs-c63-c65-derived-ladder`. |
| `eq:bgs-capital-return-level` | `eq:bgs-c62-level-repeat-ladder`, **after moving its missing local definition of `A_t`**. |
| `eq:bgs-capital-return-derived` | `eq:bgs-c62-derived-ladder`. |
| `eq:bgs-linear-price-phillips` | `eq:bgs-c67-derived-ladder` plus substitution of `eq:bgs-c60-derived-ladder` for marginal cost. These are equivalent, not literally identical strings. |
| `eq:bgs-linear-wage-phillips` | `eq:bgs-c68-derived-ladder`. |

### Transfers required at their first use

1. **At C.52/C.53–C.54:** retain the negative risk-premium conversion `eq:bgs-sw-risk-premium-scaling-warning`, `b_code=-c_3 epsilon_b`, and the reason: Pfeifer's executed consumption and capital-value rows imply that sign, while its header is a conflicting witness. The BGS wedge is in Euler/deposit-return units. Keep the ladder's distinction between reciprocal expected inflation and the exact expectation of reciprocal inflation; equality is first-order at the deterministic reference. Preserve labor nonseparability, the growth adjustment to habit, and the newly displayed uncollected Euler step.

2. **At C.55–C.56:** actual steady holdings need not equal the portfolio-cost targets. Positive steady spreads require the difference. Preserve the steady relation, the first-order coefficient derivation, and the implication that equating holdings with targets forces zero spreads. The exact household FOC is SDF-weighted; dropping its conditional covariance is a first-order deterministic-reference statement. Recall that boundary locally before the ladder's first-order level-style FOCs. The household's marginal purchase cost and next-period payoff explain why this is the household absorption margin for QE.

3. **At C.57/C.68:** keep the habit-growth convention and the wage-markup sign. The efficient wage is a household marginal rate of substitution; `w-w^h` is the wage markup, and the Phillips curve uses its negative. Existing discussion of printed `h gamma` versus the derived `h/gamma` must remain at its source comparison; a duplicate-display reduction must not erase that verdict.

4. **At C.58–C.59:** keep `b_i=beta gamma^(1-sigma_c)` distinct from the bank factor `d_b=beta gamma^(-sigma_c)`. Retain the primitive investment-efficiency shock, the expansion of its FOC, and the joint transformation of every receiving coefficient and innovation scale. Removing only `(1+b_i)` from accumulation defines a comparator, not an equivalent normalization.

5. **At C.60–C.65:** before C.61, transfer `eq:bgs-mpk-effective-capital-repair`'s distinction between physical marginal product `j` and rental revenue `mc+j`. The ladder already contains the physical-MPK equality; keep the additional rental-revenue identity and the explanation that multiplying `w+l-k^s` by marginal cost again double counts it. Transfer `eq:bgs-production-effective-capital-repair`'s explicit gross-production relation `f=alpha k^s+(1-alpha)l+z`, `y_m=(F/Y_m)f`. The source already distinguishes unbarred installed capital and barred effective services; the superscripts repair the manuscript's loss of the bar, not a published defect.

6. **At C.62, between its level payoff and final derivative:** insert the full local sequence now in the preview: `A_t=MC_t[U_t J_t-Psi(U_t)]`; differentiate the bracket; use `J=Psi'(U)` to cancel the direct utilization terms; at `U=1`, `Psi(1)=0`, obtain `A=MCJ` and `dA/A=mc+j`; retain `eq:bgs-marginal-product-payoff-linear` and `eq:bgs-capital-return-collect`; then display `eq:bgs-c62-derived-ladder` once. These intermediate displays are **not redundant**. Keep the distinction `A=R^k-(1-delta)` between operating payoff and gross asset return, the lagged acquisition price, and the unresolved gross/net-output and MPK map to printed C.62/historical YAML. Historical computations do not test this new correction.

7. **At C.66:** retain the current ladder in full. Its `a(U)=0` reference assumption, extra term when that assumption fails, inherited-capital `1/gamma`, net-payoff utilization coefficient, and explanation of YAML `K_Y`/`rkky` are substantive. They are not a recap of production.

8. **At C.67–C.68:** preserve the Kimball denominators, the explicit marginal-cost substitution, and the wage sign. They determine propagation. Their introductory motivation can now refer directly to the output and cost equations just derived.

The preceding `\section{BGS Household And Direct Holdings}` (2234–2310) also repeats the earlier level-household sections, but it is outside the required merge-source interval above. Do not delete it as a side effect. If the author separately consolidates that section, its exact weighted FOCs, budget, and marginal-cost/payoff explanation must remain at their earlier level-model home, with a short local recall at C.55–C.56.

## C.69–C.77: derive the bank block once

Retain one introductory explanation of the three scales: proportional movements of positive quantities/prices, steady-weighted changes in shadow values, and absolute liquidity around zero. Put the source comparison immediately after each derived result. This avoids a complete source tour followed by a complete algebra tour.

### Duplicate results and nonduplicate source witnesses

| Preview material | Destination and treatment |
|---|---|
| Initial unnumbered asset FOCs; `eq:bgs-linear-shadow-foc-capital`, `eq:bgs-linear-shadow-focs` | Retain `eq:bgs-c69-derived-row` and `eq:bgs-c70-derived-row`, with their existing level FOCs and differentials. |
| `eq:bgs-paper-c71-restated` | **Different from the correction.** Retain once as a literal printed-source comparison inside C.71, after the derived result; its missing capital shadow weights must remain explicit. |
| `eq:bgs-linear-incentive-foc` | Move this complete corrected display after the ladder's component expansions in C.71. Keep this label; earlier/external text refers to it. Replace “gives C.71 displayed above” with the actual result. |
| `eq:bgs-paper-c72-c74-restated`, `eq:bgs-linear-shadow-values` | Retain `eq:bgs-c72-expanded`, `eq:bgs-c73-expanded`, and `eq:bgs-c74-expanded`. The three final rows repeat exactly. |
| `eq:bgs-linear-bank-sdf`, `eq:bgs-sdf-printed-branch`, earlier unnumbered literal C.75 | One literal display, `eq:bgs-c75-positive-branch-expanded`. An alias from `eq:bgs-linear-bank-sdf` must still point to this literal row, **not** the correction. |
| `eq:bgs-sdf-product-rule` | `eq:bgs-c75-product-rule-expanded`, retaining `Omega=MH` and the steady multiplier `M`. |
| `eq:bgs-sdf-discounting-check-branch` | Explain as the `eta^M=0` specialization of `eq:bgs-c75-negative-branch-expanded`. It is not identical to the stochastic corrected row; do not alias a reference to the deterministic diagnostic as though it included news. |
| `eq:bgs-linear-old-bank` | `eq:bgs-c76-row-by-row-expanded` is the same aggregate result. Keep the name “aggregate,” despite the legacy label. |
| `eq:bgs-linear-surviving-bank` | Avoid printing the same long bracket twice. The full aggregate C.76 row plus `N n_t=N_e n_{e,t}+N_n n_{n,t}` defines the surviving part explicitly. If its old label remains, attach it to an explicitly stated surviving/aggregate relation, not silently to aggregate wealth alone. |
| `eq:bgs-linear-new-bank` | `eq:bgs-c77-bank-held-expanded`; same bank-held source row. |

### Local qualifications that must survive

- **C.69–C.70:** keep the derivative of `mu/(1+mu)`, the steady-state substitution, and constant bond divertibility. At fixed asset shadow value, higher capital divertibility lowers the multiplier implied by this FOC; this is not a general-equilibrium claim that bank capacity improves. Do not conflate the partial derivative with the incentive constraint's financing restriction.
- **C.71:** the capital product is the **net incentive cost** of capital claims, not a “safe portion.” `Q=1` does not eliminate `lambda_k` and `nu_k` from derivatives of proportional hats. The zero steady liquidity level rules out a log deviation and leaves the additive term `(nu_L+lambda_L)L^q`. The corrected full row needs both moving value and moving quantity terms for net worth.
- **C.72–C.74:** preserve the product-rule expansion, conditional expectation, and steady excess-return weights. C.74 has no risky excess-return multiplier because its level value prices deposits. These derivations explain the different coefficients; repeating the three final rows twice does not.
- **C.75:** retain `Omega_t=M_tH_t`, the definitions of both factors, the steady `M`, conditional deposit Euler, negative lagged rate, and mean-zero valuation news. Source language about a pointwise normalization, if quoted, must be identified as the source statement and cannot replace the conditional Euler relation. The lagged/current Euler equations are coherent views of adjacent dates; a date change cannot repair the reciprocal's sign. Historical YAML uses the negative lagged term under its own stationary normalization. The corrected source equation has not been numerically run.
- **C.76:** preserve the lagged deposit substitution before expansion, the funding saving `(R^d-R^L)L^q_{t-1}`, `R=R^d` and `Q=1` at the reference, and the conversion `theta/gamma`. The latter is not `gamma theta`; the source prints the fraction. Keep surviving wealth, entrant transfers, and aggregate wealth distinct. Do not copy the preview's loose description of “previous new-bank net worth” into an explanation of the current entrant term.
- **C.77:** preserve official-appendix support for bank-held `K_b,B_b`, the level transfer and trend conversion, the historical YAML hybrid, and the separately defined full-total comparator. Keep `eq:bgs-c77-branch-difference-expanded`, including the fact that weighted cancellation can make the hybrid difference zero without coordinatewise equality. A full-total comparator has different steady entrant wealth and financing, so its comparison cannot use only the hybrid's quantity difference.

The local perturbation subsection should remain after these derivations. Keep its sign-only common-path assumptions, fixed continuation normalization and `eta^M=0`, the warning that it does not capture a missing-`M` correction, and the fact that a timing perturbation is diagnostic rather than a freely selectable Euler convention. Preserve the two different entrant differences, clearing substitutions, and explicit schematic “other changed rows” qualification. The final statement about coupled shadow values, net worth, and capacity is useful because this subsection has actually derived that dependence.

## C.78–C.85: combine fiscal accounting, the bond return, and units

The initial “Fiscal and long-bond pricing rows include” display, the ensuing source-order derivation, and the row ladder cover the same fiscal/bond/clearing results three times. Keep the row ladder and integrate the following.

| Duplicate preview label(s) | Retained display |
|---|---|
| `eq:bgs-linear-fiscal-budget`, `eq:bgs-fiscal-row-derived` | `eq:bgs-c78-derived-ladder`. |
| `eq:bgs-level-government-budget` | `eq:bgs-c78-level-budget-ladder`. |
| `eq:bgs-level-tax-rule` | `eq:bgs-c78-tax-rule-ladder`. |
| `eq:bgs-level-bond-return` | `eq:bgs-c79-level-ladder`. |
| `eq:bgs-linear-fiscal-bond` and the unnumbered positive first-order return | `eq:bgs-c79-positive-derived-ladder`. |
| `eq:bgs-level-asset-clearing` | Keep the same capital/bond clearing display at C.82–C.83, currently unnumbered; its label can move there. |
| `eq:bgs-capital-purchase-residual-derived` | `eq:bgs-c82-derived-ladder`. |
| `eq:bgs-bond-purchase-residual-derived` | `eq:bgs-c83-derived-ladder`. |
| `eq:bgs-purchase-observable-derived` | `eq:bgs-c84-c85-derived-ladder`. |
| `eq:bgs-liquidity-measurement-vs-bank-level` | Measurement equality already inside `eq:bgs-c81-derived-ladder`. |
| `eq:bgs-linear-purchase-identities` | Its four rows are spread across C.82–C.85 above. Rewrite a reference to this group as references to clearing and measurement together, rather than aliasing it to measurement alone. |

The C.79 literal published row `eq:bgs-bond-return-row-derived` is **not** the positive derivative. Move it, the sign/coefficient explanation, and `eq:bgs-bond-coefficient-boundary` into the C.79 paragraph after the positive derivative. Preserve the cancellation of the steady bond price when dividing by the acquisition price, the inherited/current price dates, and the distinction between tax-feedback `kappa_tau` and bond-maturity `kappa_b`. The historical YAML already uses the positive derivative. A current bond-price gain concerns the realized return; it is not by itself the sign of a forward-looking spread.

Keep C.80's restored affine lower-bound threshold, actual-versus-notional distinction, and expectations of the binding spell. Keep C.81's nominal-to-real/GDP conversion, zero-steady-state absolute units, and its connection to bank C.71/C.76. At C.82–C.85, explain once that clearing defines central-bank residual holdings and that `4Y` is a measurement denominator, with no insertion into private FOCs. The tax-feedback sign, inherited-stock `1/gamma`, and the four C.78 contribution terms remain useful derivation steps.

## C.86–C.96: introduce each disturbance with its receiver and memory

The coherent merged order is:

1. Keep the section's economic opening in a few sentences. Move the mechanics text from `The common timing convention is` up to, but excluding, `\paragraph{AR(1) macro shocks.}` immediately after it. This retains generic AR timing, conditional expectations, and the stationary-variance condition. The generic template is explanatory and need not be mistaken for a twelfth shock.
2. Follow the existing role-map paragraphs C.86, C.87/C.88, C.89, and C.90 in source order, displaying each individual process once. Attach the macro mechanics to these paragraphs rather than retaining a second combined AR(1) list.
3. Finish C.88 with the `z,g` companion matrix and its source/YAML comparison; finish C.91/C.92 with the ARMA companion; finish C.94/C.95 with the two-coordinate companion, stationarity polynomial, and clearing/measurement connection.
4. At C.96, recall the already defined C.81 process and derive its first-order level/GDP bridge. End the shock section with independent Gaussian innovations, the ordered diagonal covariance, and the generic fifteen-coordinate state vector.

### Exact repeat map

| Repeated displays | Keep once / transfer |
|---|---|
| The all-process list `eq:bgs-shock-processes` | All eleven constituent laws recur in the local shock paragraphs. Remove the initial full-list display after local laws are present. The role-map array also duplicates the local receiver descriptions and can become a short introductory sentence. |
| `eq:bgs-ar1-macro-list` | Same four laws as `eq:bgs-c86-risk-premium-process`, `eq:bgs-c87-technology-process`, `eq:bgs-c89-policy-shock-process`, and `eq:bgs-c90-investment-shock-process`. Retain those source-order local displays. |
| `eq:bgs-spending-technology-loading` | Same law as `eq:bgs-c88-spending-process`; retain that law once, then `eq:bgs-z-g-companion`. |
| `eq:bgs-c91-c92-markup-processes`, `eq:bgs-arma-markup-list` | Same pair of ARMA laws. Retain one pair, followed by `eq:bgs-price-markup-companion` and the interpretation of the stored innovation. |
| `eq:bgs-lambda-k-ar1-expanded` | Same law as `eq:bgs-c93-divertibility-process`; retain one. Keep `eq:bgs-c93-lambda-link` and the factor-10 code conversion. |
| `eq:bgs-c94-c95-qe-processes-expanded`, `eq:bgs-ar2-qe-processes-expanded` | Same pair of AR(2) laws. Retain one before `eq:bgs-qek-companion` and `eq:bgs-qek-characteristic`. |
| `eq:bgs-c96-liquidity-process-expanded`, `eq:bgs-c96-liquidity-process-mechanics` | Same process already in C.81. At C.96 explicitly say the source repeats that law and reference `eq:bgs-c81-derived-ladder`; retain the new first-order bridge `eq:bgs-c96-level-measurement-bridge-mechanics`. Do not relabel the bridge as though it were the process law. |
| Repeated Fisher, production/MC, capital-law, Phillips-slope, and clearing displays in the role tour | Prefer references to the immediately preceding derivations and concise local substitutions. Preserve a full display only when it now shows a new transformation or local inference. |

### Material that cannot be lost

- **C.86:** its deposit/Euler units and capital/bond/net-worth funding consequences; the Pfeifer rescaling warning can refer to the explicit conversion already retained in C.53–C.54. `eq:bgs-c86-propagation` is a reading map, not an independent causal-sign proof.
- **C.87/C.88:** keep both matrices in `eq:bgs-z-g-companion`. Source spending loads on the contemporaneous *technology state*, so its transition has `rho_gz rho_z` and its innovation loading has `rho_gz`. Lagged technology is a different timing. Historical YAML loads on the technology *innovation* and therefore lacks the off-diagonal transition term. Independent structural innovations can still produce correlated state changes through the loading matrix.
- **C.89:** its receiver is the notional rule; the actual constrained rate can be fixed while expectations change. Do not repeat the whole Taylor rule again if its exact earlier label and one local explanation suffice.
- **C.90:** a rescaling transforms both receiving equations and the innovation standard deviation. Removing `(1+b_i)` from only accumulation is a changed model. The full accumulation row is already derived nearby and need not be displayed a third time.
- **C.91/C.92:** the minus sign on the MA coefficient, the stored current innovation becoming next period's lag, and its distinction from inflation persistence, indexation, or the deterministic Phillips slope. Keep the explicit companion derivation; it adds information.
- **C.93:** lambda is the exogenous state; mu is an endogenous multiplier. Preserve `epsilon_lambda=10 e_lk` for the historical YAML and the corresponding variance conversion. Keep the weighted financial receiving terms or refer directly to the fully derived C.69/C.71. The shock alone does not fix asset-demand responses.
- **C.94/C.95:** two state coordinates per generic AR(2), the outside-unit-circle condition for the lag-polynomial roots, and the passage from observed purchase units to clearing. The displays `eq:bgs-qek-process-clearing-chain` and `eq:bgs-qeb-process-clearing-chain` use arrows as dependency notation, not equalities: the residual is `x`, whereas the measured quantity is its `QK/(4Y)` or `Q^bB/(4Y)` multiple. If retained, make those units explicit rather than suggesting the two arrow endpoints are the same quantity.
- **C.96:** zero steady liquidity makes its log undefined; `L^q_t=Y tilde L_t` is a first-order level conversion. Liquidity's process and its marginal incentive/funding effect are distinct identification questions. Preserve the boundary involving the incentive-relaxation coefficient. A liquidity loan is not another asset-purchase residual.
- **Covariance/state dimension:** the role tour contains the explicit Gaussian marginal-distribution statement; the mechanics covariance alone would not preserve that assumption. Keep it with independence, innovation order, and the covariance matrix. Keep all fifteen coordinates and the qualifications about zero coefficients and pole-zero cancellations: fifteen is a generic realization for eleven innovations, not a universal minimal-dimension theorem.

Move the final source-pointer paragraph beginning `The printed Appendix C shock rows...` into the following closure introduction. It should not launch a first closure tour inside the shock section.

## Post-C.96: one closure passage with the historical witness clearly identified

Use `Full-System Rows As Mathematical Commitments` as the backbone because it actually derives leverage, distinguishes observable units, and gives the source/YAML liquidity fixed points. Prepend the source's post-C.96 pointer and, if useful, the existing dependency diagram. The diagram can orient the reader once before the flex equations. Do not retain the preceding complete tours of gap, spreads, leverage, balance sheet, observations, and steady constants.

| Earlier display(s) | Retained location |
|---|---|
| `eq:bgs-yaml-output-gap-witness`, `eq:bgs-flex-gap-expanded` | The presently unnumbered `y_gap=y-y_f` in the final flex-allocation paragraph. Retain one label/alias there. |
| Spread members of `eq:bgs-yaml-helper-witness`; `eq:bgs-post-c96-spread-helpers-expanded` | `eq:bgs-fullsystem-spread-helper-derivation`. These are identical after choosing one helper name (`spr` or `excess`) and stating the name map. |
| Leverage member of `eq:bgs-yaml-helper-witness`; `eq:bgs-post-c96-leverage-expanded` | `eq:bgs-fullsystem-level-leverage`, `eq:bgs-fullsystem-steady-leverage`, and `eq:bgs-fullsystem-leverage-derivation` retain the full derivation once. `LEV N_Y` is already present; there is no missing-`N_Y` defect. |
| Growth members of `eq:bgs-yaml-helper-witness` | `eq:bgs-fullsystem-growth-helpers`, with the `dy/dc/di/dw` to Delta notation map. |
| Aggregate-QE member of `eq:bgs-yaml-helper-witness`; `eq:bgs-post-c96-balance-sheet-expanded` | `eq:bgs-fullsystem-qe-all-derivation`. |
| Growth/rate/spread members of `eq:bgs-yaml-observable-witness`, `eq:bgs-post-c96-observables-expanded` | The separate final growth, FFR, and GZ displays. Their unit conventions and mean terms must move with them. |
| `eq:bgs-yaml-constraint-witness` | **Unique:** move its literal constraint equality and explanation into the actual/notional-rate paragraph, before the final observation equation. |
| `CBL_t=cbl_t`, `CBLoans_t=tilde K_cb,t` in the earlier observable groups | **Unique as explicit observation identities:** keep them once beside the final QE/liquidity measurement discussion. The final aggregate-QE display does not define these observations by itself. |

Transfer these qualifications to the exact final paragraphs:

- **Flex allocation:** the source points outside Appendix C for the full flex system. Its real-side equations include utilization, accumulation, resource accounting, and household decisions; a compact selection of displayed rows is not an independently complete flex model. Preserve the earlier statement that flexibility does not establish efficiency when monopoly or financial distortions remain. Keep the final passage's historical compact-code status, unresolved `F,J,A` mapping, shared investment-shock units, and special local meaning of `c_2=W^h L/C`. A trend, growth rate, demeaned series, or statistical filter does not replace the model-defined flexible allocation.
- **Spreads:** preserve time-t expectations on future capital/bond returns. The policy rule's capital-minus-deposit spread and GZ's capital-minus-bond spread differ; both must use the same primitive payoff and date conventions. The GZ equation is a measurement choice, not an additional pricing FOC.
- **Leverage:** keep bank-held asset values in its level and linear forms and `N_Y` throughout. A full-total-asset entrant comparator must explain its different capitalization base. The historical YAML hybrid must not be casually renamed full-total assets.
- **Constraint and FFR:** the literal YAML displays use `r` for actual and `r^n` for shadow, whereas the chapter uses `r^n` for actual and `r^s` for shadow. Carry this translation with the literal constraint equality. That equality is the unconstrained relation supplied to OBC machinery, not a self-contained solution of the lower bound. Keep actual-rate measurement, percentage coordinates, the historical mean-plus-rate proxy, its unit slope, and the exact net-rate map's steady-gross-rate slope.
- **Growth and balance-sheet observations:** retain the factor 100 for unit-sized log deviations, trend/mean terms, and explicit observed CBL/CBLoans identities. Aggregating purchase tools and liquidity for a balance-sheet statistic does not equate their structural channels. `eq:bgs-fullsystem-qe-clearing-repeat` itself repeats C.82–C.85 after substitution; it can become a precise cross-reference if the distinct observation identities and scale factors remain visible.
- **Steady constants:** preserve the need to specify the entire set jointly, including entrant-transfer and continuation normalizations where the earlier list mentions them. Keep the final actual helper equations and their `d_b` versus `b_i` distinction. Changing bank shares, leverage, spreads, or a return changes the linear coefficients; copying them under a new steady state is not the same model.
- **Liquidity fixed point:** retain both `eq:bgs-source-liquidity-shadow-steady` and `eq:bgs-fullsystem-liquidity-shadow-steady`, the source's steady `M`, the zero-persistence distinction, nonzero-denominator versus convergent-continuation requirements, and the statement that the corrected source expression is unevaluated. No demonstrated transformation equates the two recursions. Historical evidence stays attached to the helper actually executed.

End with a short economic transition to endogenous QE: once actual and notional rates, measured purchase stocks, and the full state system are defined, the extension changes the purchase reaction rule. The source Appendix I AR(1) rule and the earlier historical AR(2) process remain distinct; the extension's nesting conditions must survive.

## Reference and rendered checks for the author

The reference search found consequential uses outside the proposed merge-source intervals:

- `eq:bgs-linear-incentive-foc`: earlier in this chapter and in `part_iv_candidate_and_evidence_archive.tex`; keep its full corrected display and label.
- `eq:bgs-linear-bank-sdf`: the latter file currently refers to the literal source SDF. Preserve that meaning or rewrite the surrounding sentence when changing the reference.
- `eq:bgs-linear-new-bank`, `eq:bgs-linear-old-bank`: used there for entrant and aggregate net worth. Alias only to the matching economic object.
- `eq:bgs-linear-purchase-identities`: used there to distinguish holdings. Replace with references to C.82/C.83 plus C.84/C.85 as needed; a lone observable label is insufficient.

The other references found inside proposed removed tours are mostly internal to those tours, but rerun reference checking after the actual edit. The source search includes files that may be inactive in a particular wrapper; verify the active include tree before altering an unrelated file. Multiple labels on an identical retained equation are possible. Labels from a genuinely different source row, deterministic specialization, or grouped family should not be repurposed as semantic aliases.

For each merged family, inspect the rendered passage in order and verify that a reader encounters its level ancestor, local expansion, final result, interpretation, and any material source/code difference without having to recover a deleted preview. Check displayed equations for clipping and labels for meaning as well as resolution. Compare removed mathematical material against the explicit map above. A disappearance of duplicate displays is expected; a disappearance of a unique derivation, assumption, code difference, or qualification is a failed consolidation.
