# Best-Source Equation Inclusion Audit

Date started: 2026-06-16

Purpose: enforce the PI standard that source-surpassing derivation starts by
asking, equation by equation, whether each best-source equation should be
included in the derivation package, how, or why not.

Status vocabulary:

| status | meaning |
| --- | --- |
| `include_tex_current` | already included in current TeX/PDF at useful detail |
| `include_tex_needed` | should be added or expanded in TeX/PDF |
| `include_sidecar_only` | needed as substrate/comparator, not reader-facing chapter body |
| `defer` | potentially relevant but needs code/source decision or later phase |
| `exclude_with_reason` | not needed for BGS foundation, with reason |

## Source A1: Guerrieri--Iacoviello 2015 OccBin

Source role: canonical baseline for piecewise-linear occasionally binding
constraints. The BGS use is not the RBC/investment application itself; it is
the solution logic for notional and constrained policy-rate regimes.

| source eq id | source location | equation role | include decision | current coverage | gap / next action |
| --- | --- | --- | --- | --- | --- |
| GI-M1 | section 2.1, reference-regime linear system | defines baseline/reference regime linearized equilibrium | `include_tex_current` | TeX has `eq:occbin-m1` | Keep; this is the foundation for BGS slack/notional regime. |
| GI-M2 | section 2.1, alternative-regime linear system | defines binding/alternative regime with shifted constant term | `include_tex_current` | TeX has `eq:occbin-m2` and regime discussion | Keep; important because BGS binding row changes actual policy equation. |
| GI-DEF1 | section 2.1, solution definition | solution is a function satisfying M1 or M2 depending on constraint | `include_sidecar_only` | concept explained in prose | Not necessary as displayed equation, but cite in method logic. |
| GI-1 | section 2.1, decision rule for first shocked period | `X_t=P_tX_{t-1}+R_t+Q_1 epsilon_1` | `include_tex_current` | TeX has `eq:occbin-decision-rules` | Keep; explains time-varying rule. |
| GI-2 | section 2.1, decision rule after first period | `X_t=P_tX_{t-1}+R_t` | `include_tex_current` | TeX has `eq:occbin-decision-rules` | Keep; explains path recursion after initial shock. |
| GI-M1DR | section 2.2 step 1 | terminal reference-regime decision rule | `include_tex_current` | TeX has `eq:occbin-reference-dr` | Keep; terminal condition for backward recursion. |
| GI-3 | section 2.2 step 2 | one-step backward equation from alternative regime and terminal rule | `include_tex_current` | TeX derives `occbin-backstep` | Keep; central method equation. |
| GI-4 | section 2.2 step 2 | solved one-step backward decision rule | `include_tex_current` | TeX has `eq:occbin-backstep` | Keep; central method equation. |
| GI-Q1 | section 2.2 step 5 | first-period shock matrix differs by guessed regime | `include_tex_needed` | TeX states decision rules but not the Q1 branch formula | Add later if deriving full OccBin algorithm; not essential for current BGS deterministic spell discussion but useful for completeness. |
| GI-5 | section 2.4 scalar asset price | scalar forward-looking equation with control term | `include_tex_current` | TeX has `eq:occbin-scalar-source` | Keep; Round 4 added learner derivation. |
| GI-6 | section 2.4 scalar max policy rule | lower-bound feedback rule | `include_tex_current` | TeX has `eq:occbin-scalar-source` and slack/binding rows | Keep; shows max row not sufficient. |
| GI-7 | RBC resource constraint | RBC investment-constraint application | `exclude_with_reason` | not in TeX | Application benchmark, not needed for BGS ZLB/QE foundation. |
| GI-8 | RBC capital accumulation | RBC application | `exclude_with_reason` | not in TeX | Not BGS foundation; SW/BGS capital law uses different source family. |
| GI-9 | RBC investment lower bound | RBC application | `exclude_with_reason` | not in TeX | Not BGS lower-bound object; BGS bound is nominal policy rate. |
| GI-10 | RBC technology process / FOC block | RBC application/evaluation | `exclude_with_reason` | not in TeX | Not needed for BGS derivation; would distract from ZLB method. |
| GI-15 | NK discount-factor shock | New Keynesian ZLB example primitive | `include_tex_current` | TeX has `eq:occbin-discount-shock` | Keep as method example; not BGS shock system. |
| GI-16 | NK household budget | NK ZLB example primitive | `include_tex_current` | TeX has `eq:occbin-budget` | Keep for NK example self-containedness. |
| GI-17 | NK reset-price firm problem | NK Calvo pricing example | `include_tex_current` | TeX has `eq:occbin-reset-price` | Keep; source-compressed but enough for method context. |
| GI-18 | NK notional Taylor rule | notional policy row | `include_tex_current` | TeX has `eq:occbin-zlb` | Keep; predecessor to BGS notional/actual distinction. |
| GI-19 | NK actual rate max row | ZLB row | `include_tex_current` | TeX has `eq:occbin-zlb` | Keep; direct method analogue to BGS C.40/C.80. |
| GI-20 | aggregate supply with dispersion | NK supply row | `include_tex_current` | TeX has `eq:occbin-output-dispersion` | Keep as support for why expected ZLB affects output/inflation. |
| GI-21 | price dispersion law | NK state variable | `include_tex_current` | TeX has `eq:occbin-dispersion` | Keep as support for forward-looking NK dynamics. |
| GI-22-GI-24 | NK intertemporal conditions after source line 1225 | Euler and reset-price auxiliary conditions | `include_tex_current_partial` | TeX has Euler and auxiliary reset-price equations, but source IDs not explicitly named | Later audit exact GI equation numbers and add source IDs if needed. |
| GI-evaluation equations | simulation moments, Euler residuals, accuracy plots | numerical evaluation | `exclude_with_reason` | not in TeX | Useful for solution-method validation, not needed for BGS derivation foundation before runtime. |

## Source A2: Boehl 2021 Efficient OBC

Source role: efficient closed-form/spell-duration representation used by
Boehl--Strobel/BGS-style ZLB estimation logic.

| source eq id | source location | equation role | include decision | current coverage | gap / next action |
| --- | --- | --- | --- | --- | --- |
| BOEHL-1 | section 2, generic LRE with max constraints | generic model with OBCs | `include_tex_current` | TeX has `eq:boehl-generic` | Keep; foundation for efficient OBC system. |
| BOEHL-2 | section 2, augmented shock-state representation | fold shocks into augmented variable | `include_tex_current` | TeX has `eq:boehl-augmented` | Keep; useful for state-space interpretation. |
| BOEHL-3 | unconstrained system | all constraints slack | `include_tex_current` | TeX has `eq:boehl-unconstrained` | Keep; terminal/slack law. |
| BOEHL-4-6 | slack matrices `Ahat`, `Bhat`, `Chat` | matrix construction from max terms | `include_tex_current` | TeX displays analogous sums | Keep; current notation may need exact source labels. |
| BOEHL-7 | determinacy/eigenvalue assumption | uniqueness/stability condition | `include_sidecar_only` | not in TeX | Important for method validity, but not central reader-facing BGS delta. |
| BOEHL-8 | state-control form with max term | maps generic system into state/control partition | `include_tex_current` | TeX has `eq:boehl-state-control` | Keep; central for BGS spell selector. |
| BOEHL-9-10 | unconstrained state-control matrices | slack `Phat`, `Mhat` | `include_tex_current` | TeX has `eq:boehl-slack-state` | Keep; exact labels can be improved later. |
| BOEHL-11 | two-law slack/binding transition | constrained vs unconstrained expected transition | `include_tex_current` | TeX has `eq:boehl-two-law` | Keep; central. |
| BOEHL-12 | control function `c_t=f(k,s_{t-1})` | duration-conditioned control solution | `include_tex_current` | TeX explains and labels `f` | Keep. |
| BOEHL-13 | unconstrained control solution `Omega` | terminal manifold | `include_tex_current` | TeX has `eq:boehl-omega` | Keep. |
| BOEHL-14 | terminal unrestricted condition using `Psi` | terminal condition after spell | `include_tex_current` | TeX has `eq:boehl-terminal` | Keep. |
| BOEHL-15 | forward iteration of constrained law | geometric path under binding spell | `include_tex_current` | TeX has `eq:boehl-forward-iterate` | Keep. |
| BOEHL-16 | fixed-k solution for controls | closed-form spell solution | `include_tex_current` | TeX has `eq:boehl-fk` | Keep. |
| BOEHL-17 | transition plus binding spell solution | `f(k,l,s)` | `include_tex_current` | TeX has `eq:boehl-flk` | Keep. |
| BOEHL-18 | expected future path `F_j(l,k,...)` | path conditional on spell pair | `include_tex_current` | TeX has `eq:boehl-F` but not full formula | Expand later if BGS filter/state-space derivation needs it. |
| BOEHL-19 | non-transition equilibrium inequality | immediate binding duration check | `include_tex_current` | TeX has `eq:boehl-notransitory` | Keep. |
| BOEHL-20-21 | transitory equilibrium inequalities | `(l,k)` spell verification | `include_tex_current` | TeX has `eq:boehl-transitory` and scalar examples | Keep. |
| BOEHL-22-23 | QL-preprocessed slack/binding systems | singular `P`/`P_hat` practical case | `include_tex_current` | TeX has preprocessing equations | Keep; important implementation boundary, not BGS economics. |
| BOEHL-24-25 | define `g` and `F_0` | state update and stacked state/control map | `include_tex_current` | TeX has `g`, `f` functions | Keep. |
| BOEHL-26-27 | affine forms for `f` and `g` | precomputable maps | `include_tex_current` | TeX has `eq:boehl-affine-fg` | Keep. |
| BOEHL-28-29 | recursive preprocessing formulas | efficient recursion for singular case | `include_tex_current` | TeX has `eq:boehl-g-recursion` and `eq:boehl-f-recursion` | Keep; current formula should be checked for source notation fidelity before final. |
| BOEHL-benchmark equations | performance/benchmark tables | computational speed evidence | `exclude_with_reason` | not in TeX | Not needed for BGS mathematical derivation before runtime; useful only if comparing solvers. |

## Source A3: SW2007/Pfeifer Medium-Scale Backbone For BGS C.52-C.68

Source role: best source for the nonfinancial medium-scale macro block that
BGS Appendix C.5 says it inherits, except direct household asset-holding rows
and the capital-return row. Pfeifer's `.mod` is the executable witness for the
same backbone, not a BGS oracle.

Primary paper anchors:

```text
SW2007 text extract lines 374-687 for equations (2)-(14)
SW2007 appendix lines 5138-5381 for household/capital/utilization FOCs
```

Code/study-copy anchors:

```text
SWMOD-SEQ-013 through SWMOD-SEQ-023
SWMOD-SEQ-032
Smets_Wouters_2007_45.mod header notes on risk-premium scaling and eq. (8)
```

| source eq id | source location | equation role | include decision | current coverage | gap / next action |
| --- | --- | --- | --- | --- | --- |
| SW-APP-HH-UTILITY | appendix lines 5138-5166 | household objective with external habit and labor term | `include_tex_current` | TeX has `eq:sw-household-utility-level` | Keep; this is the primitive source of C.52 and C.57. |
| SW-APP-HH-BUDGET | appendix lines 5166-5192 | budget constraint with bond/risk-premium wedge, rental income, utilization cost | `include_tex_current_partial` | TeX has `eq:sw-household-budget-level`, but the printed expression is compressed | Later TeX repair should verify missing plus signs/terms against source; sidecar accepts current role for C.52-C.54. |
| SW-APP-CAPITAL-LAW | appendix lines 5192-5205 | nonlinear capital accumulation with adjustment cost and investment-specific technology | `include_tex_current` | TeX has `eq:sw-household-capital-level` and expanded capital-law derivation | Keep; central for C.58-C.59 and EQ8. |
| SW-APP-RISK-PREMIUM | appendix lines 5206-5223 | risk-premium process and interpretation | `include_tex_needed` | TeX discusses risk-premium wedge, but BGS C.53/C.54 substitution/scaling is not isolated enough | Add a compact BGS substitution note before final derivation claim; Pfeifer scaling warning must remain visible. |
| SW-APP-INVESTMENT-SHOCK | appendix lines 5225-5242 | investment-specific technology shock process | `include_tex_current` | TeX includes shock normalization discussion | Keep; central for EQ8/C.59. |
| SW-APP-CAPITAL-SERVICES | appendix lines 5244-5248 | effective capital services from utilization and installed capital | `include_tex_current` | TeX has `eq:sw-capital-services` | Keep; maps to C.63 and C.65 notation warnings. |
| SW-APP-FOC-CONSUMPTION | appendix lines 5260-5334 | marginal utility / consumption FOC | `include_tex_current` | TeX has `eq:sw-foc-consumption-level` and linear marginal utility | Keep; supports C.52. |
| SW-APP-FOC-LABOR | appendix lines 5260-5341 | labor FOC / efficient wage / MRS | `include_tex_current_partial` | TeX has `eq:sw-foc-labor-level` and wage-markup row | Need explicit BGS `w^h_t` cross-reference to C.57/C.68 in next TeX repair. |
| SW-APP-FOC-BOND | appendix lines 5308-5341 | bond FOC and household SDF/risk-premium wedge | `include_tex_current` | TeX has `eq:sw-foc-bond-level` and `eq:sw-linear-bond-foc` | Keep; supports C.52-C.54. |
| SW-APP-FOC-INVESTMENT | appendix lines 5308-5358 | investment FOC with adjustment-cost derivative | `include_tex_current` | TeX has investment FOC structure, derivative, and collection lines | Keep; supports C.58. |
| SW-APP-FOC-CAPITAL | appendix lines 5359-5377 | capital Euler equation | `include_tex_current` | TeX has `eq:sw-q-level-euler` and log-linear weights | Keep as SW q source; note C.62 still requires BGS-return derivation. |
| SW-APP-FOC-UTILIZATION | appendix lines 5359-5377 | utilization FOC `R^k=a'(Z)` | `include_tex_current` | TeX has `eq:sw-utilization-level-foc` and linearization | Keep; supports C.64. |
| SW-2 | model text lines 374-420 | consumption Euler with habit, labor growth, ex ante real rate, risk premium | `include_tex_current` | TeX has `eq:sw-consumption` and coefficient derivation | Keep; BGS C.52 is source-inherited with notation substitution. |
| SW-3 | lines 421-450 | investment Euler | `include_tex_current` | TeX has `eq:sw-investment`, FOC linearization, and collection | Keep; maps to C.58. |
| SW-4 | lines 451-464 | value of capital / q arbitrage | `include_tex_current` | TeX has `eq:sw-q` and level q Euler | Keep as SW predecessor; does not by itself settle BGS C.62. |
| SW-5 | lines 465-480 | production function | `include_tex_current` | TeX has `eq:sw-production` | Keep; maps to C.65. |
| SW-6 | lines 481-487 | effective capital services | `include_tex_current` | TeX has `eq:sw-capital-services` | Keep; maps to C.63. |
| SW-7 | lines 488-505 | utilization/rental relation | `include_tex_current` | TeX has `eq:sw-utilization` and derivation | Keep; maps to C.64, with BGS `mpk` notation bridge. |
| SW-8 | lines 506-517 | capital law | `include_tex_current` | TeX has `eq:sw-capital-law` and EQ8 branch discussion | Keep; branch active because Pfeifer code implements no-factor comparator. |
| SW-9 | lines 519-535 | price markup / marginal cost | `include_tex_current` | TeX has `eq:sw-price-markup` and firm FOC derivation | Keep; maps to C.60 and C.67. |
| SW-10 | lines 536-588 | price Phillips curve | `include_tex_current` | TeX has reset-price recursion, price-index law, and collection | Keep; maps to C.67. |
| SW-11 | lines 589-595 | rental-rate/capital-labor relation | `include_tex_current` | TeX has `eq:sw-rental-rate` | Keep; supports C.61/C.64, but BGS effective-capital notation needs repair note. |
| SW-12 | lines 601-613 | wage markup / MRS | `include_tex_current` | TeX has `eq:sw-wage-markup` | Keep; maps to C.57 and C.68. |
| SW-13 | lines 614-653 | wage Phillips curve | `include_tex_current` | TeX has wage-index closure and collection line | Keep; maps to C.68. |
| SW-14 | lines 654-681 | Taylor rule | `include_sidecar_only` | TeX has SW policy rule and BGS policy rows C.39-C.40 | Not part of C.52-C.68 slice, but included as SW policy predecessor. |
| SW-15 | lines 693-700 and following | measurement equations | `include_sidecar_only` | TeX has SW measurement | Not part of C.52-C.68; later maps to BGS observables C.84-C.85/external YAML boundary. |
| SW-SHOCKS-ALL | lines 418-420, 448-450, 470-471, 570-575, 650-653, 679-681 | seven exogenous processes | `include_sidecar_only` | TeX has grouped shock discussion, BGS row table will cover C.86-C.96 later | Full shock audit belongs to Slice 5. |
| PFEIFER-SWMOD-013 | study-copy `SWMOD-SEQ-013`, `.mod` lines 254-255 | sticky marginal-cost relation | `include_sidecar_only` | mapped through SW-9/C.60 | Code witness confirms equation family; no TeX expansion needed now. |
| PFEIFER-SWMOD-014 | `SWMOD-SEQ-014`, `.mod` lines 256-257 | utilization FOC | `include_sidecar_only` | mapped through SW-7/C.64 | Code witness confirms equation family. |
| PFEIFER-SWMOD-015 | `SWMOD-SEQ-015`, `.mod` lines 258-259 | rental-rate/capital-labor relation | `include_sidecar_only` | mapped through SW-11/C.61 | Code witness confirms symbol rename risk. |
| PFEIFER-SWMOD-016 | `SWMOD-SEQ-016`, `.mod` lines 260-261 | effective capital services | `include_sidecar_only` | mapped through SW-6/C.63 | Code witness confirms timing. |
| PFEIFER-SWMOD-017 | `SWMOD-SEQ-017`, `.mod` lines 262-263 | investment Euler | `include_sidecar_only` | mapped through SW-3/C.58 | Code witness confirms BGS macro-backbone match. |
| PFEIFER-SWMOD-018 | `SWMOD-SEQ-018`, `.mod` lines 264-268 | value of capital / q arbitrage | `include_sidecar_only` | mapped through SW-4/C.62 support | Retain as comparator; C.62 still needs BGS return derivation. |
| PFEIFER-SWMOD-019 | `SWMOD-SEQ-019`, `.mod` lines 269-273 | consumption Euler | `include_sidecar_only` | mapped through SW-2/C.52 | Code witness warns risk-premium scaling. |
| PFEIFER-SWMOD-020 | `SWMOD-SEQ-020`, `.mod` lines 274-275 | resource constraint | `include_sidecar_only` | mapped through C.66 | Code witness confirms shares/order. |
| PFEIFER-SWMOD-021 | `SWMOD-SEQ-021`, `.mod` lines 276-277 | production | `include_sidecar_only` | mapped through C.65 | Code witness confirms fixed-cost production. |
| PFEIFER-SWMOD-022 | `SWMOD-SEQ-022`, `.mod` lines 278-280 | price Phillips curve | `include_sidecar_only` | mapped through C.67 | Code witness confirms sign and coefficient family. |
| PFEIFER-SWMOD-023 | `SWMOD-SEQ-023`, `.mod` lines 281-289 | wage Phillips curve | `include_sidecar_only` | mapped through C.68 | Code witness confirms `w^h-w` sign convention through markup insertion. |
| PFEIFER-SWMOD-032 | `SWMOD-SEQ-032`, `.mod` lines 312-313 and header | capital law no-factor implementation | `defer` | TeX records EQ8-A/EQ8-B branches | This is an active comparator branch, not an exclusion; final choice requires BGS/Pfeifer/code witness reconciliation. |

Gate A3 verdict:

```text
SW_PFEIFER_C52_C68_EQUATION_INCLUSION_AUDIT_FIRST_PASS_COMPLETE
```

The current TeX already covers most inherited SW equations at useful detail.
The main gaps are not more generic SW prose. They are: BGS-specific
risk-premium/deposit-rate substitution for C.52-C.54, explicit `w^h_t`
cross-reference for C.57/C.68, effective-versus-installed capital notation
for C.61/C.63/C.65, the EQ8/C.59 shock-normalization branch, and a real
source-led derivation of BGS C.62.

## Source A4: BGS Appendix C.5 Remaining Rows C.69-C.96

Source role: target reconstruction object after the SW/GK/OBC predecessor
chapters. These are not clean predecessor equations. They are BGS target rows
that must be mapped to predecessor logic or marked as branch/boundary rows.

| source eq id | source location | equation role | include decision | current coverage | gap / next action |
| --- | --- | --- | --- | --- | --- |
| BGS-C69 | Appendix C.5 lines 3153-3163 | capital-asset FOC linearization | `include_tex_current` | TeX has `eq:bgs-linear-shadow-focs` and derivation | Keep as financial-block anchor. |
| BGS-C70 | lines 3153-3163 | bond FOC linearization | `include_tex_current` | TeX has `eq:bgs-linear-shadow-focs` | Keep as financial-block anchor. |
| BGS-C71 | lines 3165-3173 | incentive multiplier / capital-demand linear row | `include_tex_current` | TeX has `eq:bgs-linear-incentive-foc` | Keep zero-steady-state liquidity warning visible; tied to C.81/C.96. |
| BGS-C72 | lines 3181-3187 | capital shadow value | `include_tex_current` | TeX has `eq:bgs-linear-shadow-values` | Depends on C.75 and C.62 timing; not executable-certified. |
| BGS-C73 | lines 3189-3193 | bond shadow value | `include_tex_current` | TeX has `eq:bgs-linear-shadow-values` | Depends on C.75 and C.79 coefficient/timing. |
| BGS-C74 | lines 3195-3197 | net-worth shadow value | `include_tex_current` | TeX has `eq:bgs-linear-shadow-values` | Depends on C.75 deposit timing. |
| BGS-C75 | lines 3199-3206 | intermediary SDF linearization | `include_tex_current` | TeX has `eq:bgs-linear-bank-sdf`, product-rule split, and branch discussion | Keep as live SDF timing/sign branch. |
| BGS-C76 | lines 3208-3218 | bank net-worth law | `include_tex_current` | TeX has surviving/new/aggregate net-worth decomposition | Depends on C.75 and C.77 branch. |
| BGS-C77 | lines 3220-3227 | new banker startup funds | `include_tex_current` | TeX has `eq:bgs-linear-new-bank` and L68 branches | Keep bank-held source branch and total-stock comparator. |
| BGS-C78 | lines 3229-3238 | fiscal budget row | `include_tex_current` | TeX has `eq:bgs-fiscal-row-derived` | Keep as fiscal accounting row. |
| BGS-C79 | lines 3239-3242 | long-bond return row | `include_tex_current_partial` | TeX has `eq:bgs-bond-return-row-derived` | Coefficient naming `kappa_b` vs `kappa_tau` remains unresolved. |
| BGS-C80 | lines 3244-3247 | ZLB actual-rate max row | `include_tex_current` | TeX has max row and OBC spell selector | Keep as OBC bridge, not sufficient alone. |
| BGS-C81 | lines 3249-3259 | liquidity AR(1) process | `include_tex_current` | TeX has liquidity process and zero-level translation | Keep tilde-observable versus level-liquidity distinction. |
| BGS-C82 | lines 3260-3267 | capital-purchase residual | `include_tex_current` | TeX has purchase identity derivation | Keep asset-clearing role. |
| BGS-C83 | lines 3268-3273 | bond-purchase residual | `include_tex_current` | TeX has purchase identity derivation | Keep asset-clearing role. |
| BGS-C84 | lines 3274-3278 | capital-purchase observable | `include_tex_current` | TeX has GDP-scaling observable row | Measurement only. |
| BGS-C85 | lines 3274-3280 | bond-purchase observable | `include_tex_current` | TeX has GDP-scaling observable row | Measurement only. |
| BGS-C86-C96 | lines 3282-3317 | eleven stochastic driver processes | `include_tex_current_partial` | TeX has grouped shock-process display | Good enough for row-table substrate; a final shock chapter would need source-by-source predecessor notes. |
| BGS-POST-C96-YAML | lines 3318-3326 | external full-equation boundary | `defer` | TeX/sidecars mark boundary | Requires GitHub/YAML witness audit before executable/full-model claims. |

Gate A4 verdict:

```text
BGS_APPENDIX_C69_C96_INCLUSION_AUDIT_FIRST_PASS_COMPLETE_WITH_EXTERNAL_BOUNDARY
```

## Current Gate A Verdict

The best-source inclusion audit is partially complete but now covers the OBC
method sources and the SW/Pfeifer support needed for BGS C.52-C.68. GI2015
and Boehl 2021 method equations are mostly represented in the current PDF,
and SW2007/Pfeifer rows for C.52-C.68 are mostly represented in the current
TeX. Remaining gaps:

1. GI step-5 `Q_1` branch formula is not displayed.
2. GI NK equations 22-24 need exact source equation-number mapping against the
   extract/appendix if the chapter is to claim equation-by-equation coverage.
3. BGS C.52-C.54 need a tighter source-led substitution/scaling note tying SW
   risk-premium notation, Pfeifer's scaling warning, BGS deposit rate, and the
   Fisher equation together.
4. BGS C.57/C.68 need an explicit `w^h_t` efficient-wage/MRS bridge in the
   BGS row itself.
5. BGS C.61/C.63/C.65 need a notation repair for installed capital versus
   effective capital services.
6. BGS C.62 needs a per-node source-led derivation; it cannot be certified
   merely by citing SW q-arbitrage.
7. EQ8/C.59 remains a live branch between BGS paper/YAML factor and Pfeifer
   code no-factor comparator.
8. BGS C.75 remains a live SDF timing/sign branch.
9. BGS C.79 remains a long-bond coefficient naming boundary.
10. BGS post-C.96 explicitly points to GitHub/YAML for additional full-model
    equations; this is an external boundary before executable claims.

The RBC application equations in GI2015 are intentionally excluded because
they are not a close BGS predecessor; the BGS lower-bound object is the
nominal policy rate, not an investment irreversibility constraint.
