# Chapter 6–11 repair and verification record

Implementer: math_plan_review. Date: 2026-10-21. Status: initial repairs independently reviewed in integrated_v4; confirmed follow-up repairs are saved and author-frozen for the next integration build. Changed-PDF verification remains pending. This is not release acceptance.

The protected August PDF remains unchanged. Its SHA-256 is `51701e99c8f61aa0806f91b0d6b572556c4520e8245b10dc28847105eb346b11`. Root confirmed the unchanged candidate-copy equivalence before edits (`build_evidence/unchanged_copy_equivalence.json`). Ownership is the Chapter 6/7 and active compact Chapter 10/11 ranges of `source/bgs_mathematical_economic_teaching_reconstruction.tex`, Chapter 8 onward of `source/parts_ii_iii_causal_reader_route.tex`, and the two OBC scenes. Other chapters and inactive copies are outside this repair's acceptance scope.

## Preflight and evidence contract

Question: do the replacement derivations follow from their stated primitives and preserve timing, units, approximation scope and source boundaries? Comparator: the protected August source and the inspected GK, SW, BGS, OccBin and Boehl equations documented in the diagnoses. The smallest diagnostics are exact primitive derivatives, coefficient collections, finite-return identities and the scalar path's own equation residuals. A nonzero residual vetoes the associated chain. A clean build, retained label counts and zero symbolic residuals are necessary diagnostics only; they do not certify source fidelity, a full stochastic solution, whole-document correctness or a human-readable release.

Skeptical audit: the earlier invalid scalar continuation must not be retained as the baseline; the repaired ordinary coefficients are derived from the same future forcing as the binding calculations. No simulated DSGE path or numerical calibration is being promoted. The price/wage verification starts at the primitive derivative rather than testing an equation against a copy of itself. The matrix inverses retain their rank requirements, expected-max relocation retains anticipated-path scope, and first-exit sign checks are not promoted to tail validity. The audit passes for these bounded algebra diagnostics. The unresolved acceptance step is independent review of the revised manuscript plus actual rendered-page inspection.

Assumptions: external SW habit is differentiated with aggregate habit fixed; raw investment growth has steady value gamma; actual nominal funding is fixed before inflation is realized; the Boehl closed-form calculation assumes one contiguous spell, a unique stable all-slack reference solution, and zero future unknown innovations. These are explicit source/model assumptions, not new defaults for executable code. The scalar illustration's parameters are convenience values selected to produce a coherent ordinary continuation and a falsifiable one-period guess; it is not a BGS calibration.

## Actual manuscript delta

| Diagnosed family | Repaired manuscript locations | Substantive change |
|---|---|---|
| ROOT-C6-01–03 | GK household objective/budget, internal-habit derivative, direct-holdings sections | Internal versus external habit separated; tax-sign discrepancy disclosed; claim costs use price times marginal utility; kappa is cost curvature, with inverse slope rather than an elasticity. |
| ROOT-C6-04–11 | Banker value, homogeneity paragraph, spread FOCs, leverage, aggregation and QE potency | Defined survival/SDF products and terminal conditions; derived optimized one-state homogeneity; separated fixed-portfolio and optimized derivatives; dated tomorrow's Omega; showed theta-minus-nu constraint tightening; retained interiority, weak binding and positive leverage conditions; removed yield ranking and false QE biconditional. |
| ROOT-C6-12 | `eq:s08-gk-direct-holdings-budget` and demand derivation | Restored lagged purchase prices and entrant transfer; separated the literal printed omissions from the unit-consistent budget; stated source cost region and bounded-holdings small-kappa limit. |
| ROOT-C6-13–19 | Consol, Calvo and fiscal subsections | Derived the finite pathwise return identity before its infinite-horizon version; distinguished expected reciprocal from reciprocal expectation; retained literal GK equation with explicit discrepancy. Derived real-profit price FOC with expectation and correct nonresetter aggregation. Preserved literal fiscal row and supplied positive-tax/unit-coupon cash reconstruction; distinguished realized Fisher payoff from an ex ante safe real rate. |
| ROOT-C6-20–21 | Resource closure and closing GK/SW transition | Declared first-order symmetric-price scope and omitted dispersion/portfolio-cost terms; acknowledged GK's own macro predictions before explaining SW's richer propagation. |
| CH7-01–05,09,10,12,18,19,28,30 | Primitive problems, `eq:sw-intermediate-production-level`, resource derivation | Positive productivity exponential; normalized Kimball demand; own versus aggregate habit and household versus firm wage; positive shock levels; raw logs, detrending, bars and hats defined before first use. Derived resource weights and output-scaled government shock. Defined forecast coefficients before preview use. |
| CH7-06–08,13–15,26,27 | Investment/q/capital and BGS C.58–C.62 crosswalk | Derived both dates of investment derivative and raw-growth curvature; separated primitive investment shock from divided disturbance and carried scaling into capital law. Derived utilization cancellation in net installed payoff; gross/net output correction explicit. Literal BGS omitted-shock and discount-normalization discrepancies retained and explained. |
| CH7-11,16,17,19–23,26 | Consumption, price and wage derivations | Derived nonseparable utility differential and household MRS. Added reset-price problem and FOC; showed why zero steady markup error removes weight perturbations. Kimball attenuation belongs in reset response, not price aggregation. Derived aggregate relative-price mean. Union purchases household labor, uses real units and growth/indexation clock, retains future real-wage drift and final shock scaling. Literal BGS h*gamma, extra-gamma and markup-shock omissions distinguished. |
| CH7-24,25,29 | Policy/rate floor, bank receiver preview and measurement | Stated log-steady-deviation floor, positive hat normalizers, expected versus realized funding return including inflation surprise, quarterly percent observations and actual net-rate versus log-rate proxy. |
| OB-01–04,08 | OBC scene and causal Chapter 8 | Consistent log-rate levels and intercepts; known forcing retained in NK matrices; notional rate reconstructed after actual policy row replacement. Derived coherent scalar continuation and all later signs; anticipated-path and finite-return scope explicit. |
| OB-05–07,09–11 | Efficient scene and causal Chapters 9/11; active compact Chapter 10 | One-spell scope, all-slack terminal manifold, control-rank solve, inconsistency versus indeterminacy, full tail checks and outside-spell OR condition. Corrected terminal-conditioned scalar controls. Explicit shock-augmentation blocks, N=P^-1 M and slack coefficient collection, f(l,k,s) order, base maps and zero-intercept assumption. Replaced dynamic-programming claim with backward induction. |

No existing labels were removed from the Chapter 6, Chapter 7 or Chapter 11 owned ranges. False equations were corrected transparently or retained as identified literal-source formulas. No source model, dataset, estimation result or historical experiment was changed.

## Checks and remaining acceptance work

`math_repair_algebra_check.py` reconstructs primitive derivatives and exact identities and writes its command, environment, source hashes, residuals and scope to `math_repair_algebra_checks.json`. Earlier `chapter_7_algebra_checks.json` tested the proposed correction before editing; the new record binds the diagnostic to the edited source. Neither establishes that every manuscript term has been transcribed correctly.

The diagnostic ran successfully: 29 exact residuals are zero and all four scalar sign/tail checks passed (0.31 seconds, CPU SymPy 1.14.0).

Root and the late reviewer have the scalar values and rate/capital conventions for propagation. The late scalar concordance has been updated by its owner. The new Eichenbaum–Fisher citation requires the parent-owned bibliography entry. Rendered checks will be recorded against the parent integration build, after equation widths and cross-references are stable. Independent reviewers must redo the repaired chains from the final TeX/PDF, especially GK fiscal/coupon accounting, SW price/wage reset equations, the BGS fixed-cost return and the OBC terminal conditions.

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
|---|---|---|---|---|---|
| Retain candidate repairs provisionally | Mathematical derivations supplied in the manuscript | 29 exact residual checks passed; changed-PDF verification pending | Transcription, downstream consistency and rendered comprehension | Inspect next integration PDF and independently reread the changed passages | Release readiness, human acceptance, full BGS stochastic correctness |

## Follow-up after independent integrated-v4 review

The independent `coverage_plan_review` colleague read all PDF pages 84–192
of integrated_v4, SHA-256
`65a1031d77fe8a1ad49c40e62cd78559c73166e67ea102ff28ec1597870f0078`,
and reconstructed the listed source chains. Its evidence is
`chapters_6_11_independent_regression.md`. That review covers the frozen v4
candidate; it does not automatically cover the changes below. All Chapter
6–11 author edits are now frozen for integration. Root retains common visuals,
bibliography, dispatch/build ownership and corrections in other chapters.

| Independent finding | Author repair saved after v4 | Required verification |
| --- | --- | --- |
| IR6-01, real safety of deposits | Replaced misleading safe-real terminology by the realized real payoff on a nominally safe contract; retained that payoff inside the household Euler expectation. Added the explicit source tension between GK §2.1's riskless real bonds and §3.2 Eq 40's nominal-rate/realized-inflation conversion. This chapter follows the latter convention. Corrected subsequent SW-to-GK first-order expected-return language and removed “safe stochastic discount factor.” | Read the source-convention paragraph, deposit FOC, Fisher conversion and closing transition in the new PDF; check all repeated terms. |
| IR6-02, household substitution | Lower discounted excess returns reduce direct household holdings under Eq 6.25. Banks therefore sell fewer assets than the central bank buys. The earlier opposite household-buying statement was replaced. | Read the argument beside the holdings-demand equation. |
| IR6-03, orphan layout | Removed the forced page break before GK's production section, which left four lines alone on v4 PDF 112. | Inspect the changed page sequence and section opening. |
| IR7-02, source of the extra gamma | Wrote `x_next² S′(x_next)=gamma³ varphi(i_next−i)+O(2)`: the squared ratio contributes its steady gamma², and the linear expansion of S′ contributes gamma. Differentiating the squared ratio contributes nothing at first order because S′(gamma)=0. | Verify the explanatory expansion beside the unchanged correct coefficient collection. |
| IR7-03, multiplier alias | Replaced undefined `lambda^k` in `Q=lambda^k/lambda` with the previously defined capital-law multiplier `mu`, hence `Q=mu/lambda`. | Check the primitive definition and later Q ratio in the PDF. |
| IR7-04, diagram signs | Common visual belongs to root; the diagram must identify the reported BGS pattern or condition its signs. | Root repair plus independent changed-figure inspection; no author closure claimed here. |
| IR7-05, shock conversion | Stated that converting the primitive/divided shock and its innovation scale everywhere describes the same economy; dropping the coefficient while retaining the same fixed shock process changes the model. | Check the conversion prose beside the capital law and shock definitions. |
| IR9-01, stale transition | Replaced the claim that GK/SW chapters are still upcoming. The next two chapters unpack OccBin/Boehl, then Part IV uses the GK/SW foundations already established. | Inspect the Chapter 9 ending and Chapter 10 opening. |
| Boehl source disclosures | Added brief notes that printed Eq 10's plus sign for Phat conflicts with Eq 8, and that the line after Eq 11 prints the circular `N=P^−1 N`; direct collection gives `Phat=P−sum hp` and `N=P^−1 M`. The manuscript's formulas were already correct. | Read the notes with the preceding source equations; ensure the distinction between source transcription and local algebra is legible. |

The edits are in `source/bgs_mathematical_economic_teaching_reconstruction.tex`
and the ending of `source/sme_scene_efficient_obc.tex`. The mathematical
formulas already tested by the 29-residual diagnostic were not changed by
this follow-up; no redundant algebra run is claimed. The original check
record retains its actual run-time source hashes. The next build must bind
the changed source and carry independent rendered verification.

## Inspected source anchors and rejected review allegations

GK's official current PDF,
`source_evidence/gk2013_current_official.pdf`, SHA-256
`335f36ca102fa7d51fd9ed24557d6be3bd48888ef8bbab604363a07cd9a39b12`,
was inspected at PDF 9/printed 13 (§2.1) and PDF 27/printed 31 (§3.2, Eq 40).
It supports the source-convention tension stated above. A nominal payoff fixed
at choice has a random real payoff under uncertain inflation; it cannot be
called a riskless real bond without an additional inflation assumption.

The primary BGS PDF, SHA-256
`5fbe787478c29b88d816b35143cefa1f0b8b9127a887188ff5ca817cdd7689e5`,
was inspected at PDF 43–44 (C.1/C.4) and PDF 55 (C.57). C.1 has the same
nonseparable exponential labor kernel as SW. With `X=C−h C_lag`, division
of the two utility derivatives gives `−U_L/U_C=X L^sigma_l`. The consumption
coefficient in the log MRS is therefore 1, not sigma_c. Independent finding
IR7-01 assumed separable BGS utility and was withdrawn. No sigma_c insertion
was made in Chapters 6–11; a matching mistaken late-synthesis insertion was
restored by that section's owner. The literal C.57 habit-growth discrepancy
`h*gamma` versus the detrended `h/gamma` remains a distinct valid issue.

Boehl's source, SHA-256
`12f493ade6b93ccb9cd198a9aa91a222e6687a364bd4967b61918af687976fd6`,
was inspected in the corpus extract around Eqs 8–11 (lines 285–355). Direct
collection justifies the new source notes. Reviewer allegations IR11-01 and
IR11-02, however, were misread plus signs in the manuscript, not manuscript
errors. Frozen v4 correctly prints `Mhat=M+sum hm` and the toy margin
`chi=.30s+.10c−rbar`. Independent substitution gives `s=−1/10`,
`g=−62/1125`, `c=−23/11250`, `chi=−287/28125` and
`chi_next=4/5625`. Both allegations were withdrawn; no formula alteration
was made. Source and algebra inspection prevented these false positives from
becoming manuscript regressions.

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Freeze the Chapter 6–11 follow-up for integration | Each confirmed independent finding has a specific manuscript correction; false positives have explicit withdrawals | IR7-04 is root-owned; all changed rendered passages remain pending | New pagination, source-note presentation and interaction with other chapter changes | Build once the whole source is frozen, then the independent colleague verifies changed pages and dependencies | Final release readiness, human acceptance or whole-model scientific validation |
