# Late-results source checks and nonoverlapping repair scope

Date: 2026-10-21. Reviewer: `coverage_plan_review`, assigned by root.
Status: bounded source checks completed; candidate manuscript repairs are
recorded in `late_repair_record.md` after the unchanged-copy gate passed. This supplements `late_results_diagnosis.md` and
`technical_tail_diagnosis.md` for baseline PDF331–526.

## Preflight and evidence contract

Question: what quantities and conventions did the historical IRF, duration,
and limited-B16 diagnostic code actually calculate, and what do the captured
OccBin paper's Calvo equations support? Comparator: the protected baseline
manuscript's displayed equations, captions, and evidentiary claims, versus
captured source PDFs and actual run scripts/results. A source check passes
only when its definition can be followed through the code/source and its
limits stated. A source mismatch, ambiguous version, unavailable dependency,
or unresolved timing is a veto on an exact claim, not a reason to invent one.
File existence, comments, historical acceptance labels, and successful old
runs are explanatory evidence only. This does not establish posterior
convergence, exact replication, final prose quality, or release readiness.

Skeptical audit: the main risks are reading a newer installed plotting routine
as the historical one, confusing state and transition dates, treating
autocorrelation cutoffs as convergence guarantees, and silently correcting a
printed source error while retaining its equation attribution. Therefore
inspect executed scripts, recorded paths/hashes/results, and source renderings;
do not execute models or generate new scientific results. Preserve exact
anchors and any historical-environment uncertainty here. The scope is four
bounded checks; no broad model or corpus audit is implied. This plan survives
the audit because each check answers a specific manuscript repair question
with a defined source and stopping condition.

The material inherited choices are hypotheses: installed dependency identity
must be checked against the recorded environment (failure: newer quantile
convention; early check: script import and environment path); pydsge spell
timing must be traced from its actual transition (failure: one-date offset;
early check: `t_func`/`t_func_jit`); B16's inherited thresholds are a historical
protocol (failure: pass promoted into generic convergence; early check:
diagnostic implementation and retained window); and the paper's printed
equation is a source witness, not an algebraic oracle (failure: copying a
typo; early check: render beside model definitions and first-order condition).

## 1. Historical IRF conventions

The executed D288 script and its result record agree on a 4,500-by-199-by-54
stored chain and a last-500-iteration pool of 99,500 parameter vectors. The
`posterior_draws` function samples that pool without replacement. Figure 4
uses 2,000 prior and 2,000 stored-sampler draws; Figure 5 uses 2,000 stored-sampler
draws. D288 performs no new MCMC. The recorded seed is 28801 for Figure 4 and
28802 for Figure 5. These counts describe the historical retained sample, not
2,000 independent posterior replications.

`source_evidence/grgrlib_plots_inspected_2026_10_21.py:23,26,99–102` shows
`sigma=.05`, `stat=np.nanmedian`, and quantiles
`[sigma*100/2,(1-sigma/2)*100]`. Thus the plotted center is the pointwise median
and the band is the pointwise 2.5–97.5 percentile range. It is not a simultaneous
95% band. The inspected installation is the environment recorded by the
historical runs; a dependency hash was not frozen at run time, so this is an
inspected dependency witness, not proof that its bytes never changed.

Figure 4 calls `irfs(...,T=40,linear=True)`; its nine variables are output,
consumption, wages, investment, inflation, the capital-minus-bond spread,
leverage, net worth, and bank capital holdings. Inflation and the spread are
multiplied by four. Figure 5 calls `irfs` without overriding its installed
defaults, `T=30,linear=False`; it shows inflation, consumption, and labor.
Its dashed alternative is a single response at the mean retained parameter
vector with `sig_c=1.5`, not a second draw distribution. Both place the shock
at horizon zero. The QE shock is scaled draw by draw by the peak of the
draw-specific AR(2) process so its peak matches the maximum observed
`CB_Loans` series; Figure 5's root helper adds `1e-5` to its first AR root.
The horizon unit is quarters.

D271 takes 160 vectors without replacement from the last 500 iterations and
uses `T=40,linear=True`. All plotted E/H bands explicitly use `sigma=.05`.
E.1 uses the maximum observed central-bank-liquidity series as shock size;
E.2/H.8 use maximum observed central-bank bond holdings divided by the
draw-specific AR(2) peak; E.4/H.7 apply that peak rule to private-asset QE.
The policy shock in E.3 is `-.25/4` in the model's quarterly rate units.
H.7/H.8 multiply each draw's entire QE response by the ratio of the absolute
output peak of the monetary response to that of the QE response **before**
taking medians and quantiles. A zero or invalid QE peak receives scale zero.
Consequently H's comparison is a local normalization, not evidence that equal
raw QE and policy shocks have equal economic effects.

The captured YAML's observation equations and calibration establish the
scaling: `gamma=trend/100+1`, `PI=mean_Pi/100+1`, and
`FFR=(PI/(beta*gamma**(-sig_c))-1)*100+r`. Model quantity responses are
linearized percentage deviations; rate responses are quarterly percentage
point changes before the plotted factor of four. QE measurement states are
percentage points of annualized GDP (the YAML divides the corresponding
stock-to-quarterly-output scaling by four). The IRF routine returns raw model
responses and does not multiply them by 100. A caption must distinguish
quantity percentages, annualized rate percentage points, and GDP shares.

Repair TT17 with one local common note and precise caption references. Do not
overwrite the distinct mean/median conventions of the introduction's
counterfactual figures. The evidence here does not establish posterior
convergence, independent replication, exact OBC validity, or graph identity
with the published paper.

## 2. D273 reports selected spell indices, including capped failures

D273 replays D272's 12 reconstructed initial states, parameter vectors, and
smoothed residual sequences over 88 dates. D272 does **not** draw these 12
uniformly from a posterior sample: `selected_sampler_draws`, lines 141–161,
ranks the last-500-iteration pool by log probability, takes its top 240
vectors, and selects 12 evenly spaced ranks. Each vector receives one
reconstruction from `mod.extract(nsamples=1,seed=273)`. Thus empirical ranges
over these 12 reconstructions are neither posterior credible intervals nor
Monte Carlo estimates of an expectation under the posterior.

At the initial date both D273 series apply `find_lk` to the final `dimq`
coordinates of the reconstructed full state. At each subsequent date:

- the transition series stores the `(l,k)` chosen inside `t_func` from the
  preceding persistent state and that date's supplied smoothed innovations;
- the state series applies `find_lk` directly to the new full state's final
  `dimq` coordinates after that transition.

The engine forms the first selector input by concatenating prior persistent
coordinates with supplied current shocks. The second uses the updated state,
including its retained shock coordinates. Those are distinct inputs; calling
them the same dated expectation with an innocuous one-date shift would need
an additional argument. The figure averages **k**, the binding-spell index,
not l, the initial slack/waiting index, and not l+k. Neither route integrates
over unknown future shocks. The underlying one-spell calculation is the
conditional deterministic/certainty-equivalent selection described earlier
in the report.

The plotted blue curve is `nanmean(state_k)`; its band is the pointwise
10th–90th percentile range of these 12 selected reconstructions. The dashed
red curve is `nanmean(transition_k)`. Selected-date histograms use `state_k`.
All three operations include nonzero solver flags. The saved result and a
direct read of the saved NPZ agree on 231 state flag-2 entries out of 1,056
and 8 transition flag-2 entries out of 1,056. Every such entry has k=17.
The manifest's configured `(l_max,k_max)=(3,17)` is extended internally by
one for zero-indexed storage; `find_lk` sets flag 2 at the final allowed k
after its fallback search fails to find a solution. Therefore the flat or
high tail near 17 includes search-cap failures, not certified 17-quarter
equilibria. The maximum mean 16.1667 is consistent with those saved values.

Repair TT18 and every late G.6 summary by naming the figure a historical
returned-spell-index diagnostic. State the selected-draw construction,
aggregation, timing distinction, and included failures beside it. Retaining
the original lines can be justified as showing the historical calculation;
calling them expected ZLB durations cannot. No model was run to make this
finding, and corrected prose must not imply that old numerical results came
from a corrected model or an improved search.

## 3. B16's D136 screen is a historical diagnostic

D136 extends each of two existing 64-walker, 45-parameter chains from 12,288
to 16,384 iterations, adding 4,096 iterations with seeds 13221 and 13222.
These are continuations, not fresh independent replicates. D132's initialization
reconstructs a common maximum-log-probability center from an existing B16
backend and creates finite, mode-centered starts around that shared center.
Different seeds alone do not demonstrate exploration from separated modes.

`rough_integrated_time`, lines 148–168, centers each walker separately,
pools its covariance with same-walker lagged observations, and sums positive
autocorrelations until the first nonpositive/nonfinite lag, with maximum lag
half the chain length and a floor of one for tau. All stored iterations enter
these summaries; no burn-in is discarded. Nonfinite tau values are excluded
from the aggregate minimum ratio. The watched parameter set has 27 entries.
The between-seed diagnostic divides the absolute difference of medians by the
square root of the mean of the two within-seed variances.

The historical screens are acceptance at least .05, `N/(50*tau)` at least
one, watched median spread at most 2.5, and best-log-probability spread at
most ten. The recorded results are:

| Seed | Acceptance | Minimum N/(50 tau) | Maximum tau |
|---|---:|---:|---:|
| 13221 | .1844549179 | 1.1242089753 | 291.4760576 |
| 13222 | .1859741211 | 1.2742187384 | 257.1614984 |

The largest watched spread is .0697147691 for `rho_r`; the best-log-probability
spread is .1195970928. These values reproduce the reported screen, but its
first-positive-lag cutoff, common starts, retained initial transients, and
finite duration prevent it from certifying posterior convergence or reliable
posterior moments. They do not rank B16 against another model. Repair the
screen's local explanation and preserve its own historical nonclaims.

## 4. OccBin NK pricing: appendix and author code resolve source defects

The author publication page supplies the technical appendix and NK replication
package. Both are durably captured, with URLs, hashes, the failed candidate
appendix URL, and bounded reading scope in
`source_evidence/occbin_nk/access_manifest.jsonl`. The technical appendix's
printed pages 4–5 were inspected beside the main paper's printed pages 33
and 35; the relevant author Fortran source was read without execution.

The published main Eq. (17) contains an empty product sign and a demand term
dated t despite profit being dated t+tau. The manuscript's replacement product
of `lambda/P` is wrong for the displayed real-profit objective. Use a local
reconstruction consistent with Appendix B's one-period Euler convention:
`B(t,tau)=product_{j=0}^{tau-1} beta_{t+j}`, with empty product one, and real
SDF `D(t,tau)=B(t,tau)*lambda_{t+tau}/lambda_t`, where lambda=1/C. The reset
firm maximizes the expected sum of `theta^tau D(t,tau)` times real per-unit
margin `(P*_t/P_{t+tau}-mc_{t+tau})` and demand
`(P*_t/P_{t+tau})^(-epsilon)Y_{t+tau}`. Explain that theta is the probability
of retaining the price and 1−theta the reset fraction. Label this as filling
the compressed/inconsistent printed objective from the source's equilibrium
conditions; do not silently claim a verbatim Eq. (17) transcription.

Define `Pi*_t=P*_t/P_t`. Appendix B gives:

1. `epsilon*x1_t=(epsilon−1)*x2_t` (A.5);
2. `x1_t=mc_t*Y_t/C_t+theta*beta_t*E_t[Pi_{t+1}^epsilon*x1_{t+1}]` (A.6);
3. `x2_t=Pi*_t*(Y_t/C_t+theta*beta_t*E_t[Pi_{t+1}^{epsilon−1}*x2_{t+1}/Pi*_{t+1}])`
   (A.7);
4. `1=theta*Pi_t^{epsilon−1}+(1−theta)*(Pi*_t)^{1−epsilon}` (A.11);
5. `v_t=theta*Pi_t^epsilon*v_{t−1}+(1−theta)*(Pi*_t)^{−epsilon}` (A.12).

The main paper defines the same reset-price ratio but prints a positive
epsilon on its second dispersion term in Eq. (21); that sign is wrong under
the printed definition. Appendix A.12 and author `solve_current.f90:25`
both supply −epsilon. Lines 22, 38, and 41 of that file implement A.11,
A.7, and A.5. `rfunc.f90:107–108,120–121` supplies the matching expectation
terms. This is agreement on those equations, not a certification of the
whole replication package.

The manuscript's standard recursion without Pi* factors can be retained only
by explicitly defining `tilde_x2=x2/Pi*`; then its reset closure is
`Pi*=epsilon/(epsilon−1)*x1/tilde_x2`. Prefer the original Appendix B x2
definition and show the derivative of real margin times CES demand before
introducing the recursions, so the reader can reconstruct their role.

The actual gross rate obeys `R_t=max(Z_t,1)`; Z_t itself may fall below one.
With hats defined as log deviations, the binding equation is
`hat_R_t=−log(Rbar)`, where the source uses `Rbar=Pi_bar/beta_bar`.
Its calibration Pi_bar=1.005 and beta_bar=.994 does not permit a zero constant.
These corrections propagate to Chapter 10 duplicates. The scalar illustrations
also require expectation-consistent dating, nonzero inversion denominators,
and verification of future slackness, as already recorded in TT21–TT22.

## Exact repair scope and evidence fingerprints

The assigned late manuscript files were repaired only after root's candidate-copy
equivalence gate passed. The nonoverlapping shared-main region begins at
`\\ifdefined\\bgsreferenceflag` after baseline line 15471 and ends after the
inline bibliography at line 15832. This contains the notation guide, both
concordance introductions, their running-head/numbering setup, and active
bibliography. Earlier duplicate bodies in the main file are outside this
agent's edit scope. The root must confirm these textual boundaries in the
candidate before shared-main edits.

| Witness | SHA256 |
|---|---|
| D288 script | `12c6ec43824e2d6fb0d4812386be20001fa1fbdc485b1c4332fcd941230d7208` |
| D288 result | `0b6b5c05219d53b25adc768c1a5f7d9a0f4c4e64cfd06b585b7ed67237954580` |
| D271 script | `5ea65fa8515efd5753ee517700b2365e03e000a59273c75d8727386e88cb2878` |
| D272 script | `448d33d4f855869c015fea51fea58fbf33d39928e31d5ca17313936c0ccce0f8` |
| D273 script | `6c6d6edb18ff2045fbd5f786270115e135b22322b6fb9e41616abff5821b1b4a` |
| D273 result | `95a0d23d728459ea001fded09d6c0a29c394d0c1a83bfed573dc7b3803df3bec` |
| D136 script | `696160c0ac022da95e3e4b4bd1ccd98e63f8dec1ac58c85a834d410d36729166` |
| D136 result | `9aa3fe9ccb3ff4dda8786c79863e730942ad4f2bd64b08f1e40a18f955ccbe56` |
| Inspected grgrlib plotting module | `7cf774c6bfc214f2fe0df9051fa54003bdd51c73ddf828afed6cf6092e5947bd` |
| Inspected pydsge tools.py | `bff8b654d66ad736fb1c5edec736c2d3516648acfb0575ea367b8e984a215151` |

No new numerical experiment, sampler run, model modification, or posterior
claim was made. The strongest remaining uncertainty is dependency-byte
identity at historical run time; the script/result agreement and captured
environment paths support the bounded interpretation but do not remove that
uncertainty. Document repair and independent candidate rereading remain due.

## Two adjoining caption/summary checks

D272's `generate_hd_figures`, lines 192–265, calls installed `nhd` and
`sort_nhd`. `stats.py:455–512` assigns one eleventh of the initial state to
each of 11 shock contributions, evolves those components under the full
path's selected regime, and, when its constraint-weight sum is nonzero,
allocates the affine regime term proportionally to those weights. It then
averages each contribution across the 12 selected reconstructions. `sort_nhd`
stacks the positive and negative parts of those **mean** contributions;
it does not average their positive and negative parts before aggregation.
The solid overlaid curve is the mean reconstructed path with actual policy
rate r, and the dashed curve substitutes notional rn in the interest-rate
panel. Other panels coincide. Therefore each individual positive or negative
stack need not equal the complete path; both signs and the initial-state
allocation belong to its normalization. This is a normalized decomposition
under an inherited regime path, not a unique causal attribution of nonlinear
effects. The duration's selected-draw caveat also applies here.

The inspected `stats.py:22–59,62–115` computes a narrowest empirical interval
containing approximately 90% of pooled retained draws (`alpha=.1`) and labels
its columns `hpd_5` and `hpd_95`. These are not necessarily the 5th and 95th
quantiles. Means use the same pooled draw array. Consequently an exact
reproduction of a mean outside those endpoints does not by itself establish
skewness as the cause, nor does it establish convergence. The source of the
peculiarity can include distribution shape, interval convention, or poor
exploration. Correct TT07's categorical cause while preserving the exact
summary reproduction. `clsmethods.py:241–269` confirms that `mcmc_summary`
passes the last-tune window into this summary routine. Exact helper copies and
hashes are in `source_evidence/pydsge_late_helpers/capture_manifest.json`;
the same historical-version limit applies as for the IRF helper.

The active bibliography's missing published BGS version can be resolved from
the local primary PDF itself: *The Review of Economics and Statistics*, July
2024, 106(4):1028–1044, DOI `10.1162/rest_a_01205`. “RES” in the project
records must not be expanded to *Review of Economic Studies*. The primary
PDF is `docs/A Structural Investigation of Quantitative Easing RES Boehl(24).pdf`,
SHA256 `bb3f727858d9134064235753a783947756e32f7dbc65a7a177886cab5dc5fd29`.
Its 60-page online appendix has SHA256
`c02de9858a64ddc39d7499ed8a83bae28442941041894082f16bca44cabe4052`.
Both hashes were recomputed and agree with D264's source record. Keep the
March 21, 2022 manuscript as a separate entry and identify which version
supplies the cited equation or numerical target.

## 5. Historical numerical identity and ridge-coordinate units

`source_evidence/historical_results_index.json` now records 20 exact
repository-relative paths and current SHA256 hashes. D139A's `d139a_m`
result supplies the quoted likelihood/prior decomposition; its copied YAML
and `.mod` are distinct from D285's active-lambda model pair. The D275
reconciliation note explains the overwritten result and intended-environment
replay. D285's manifest identifies all four comparison points and the
186-by-11 data shape. D282/D385/D386 identify the local chains and ridge
diagnostics; D289 remains the separate captured author HDF analysis. No
corrected release equation has generated a new numerical result.

D384's `d384_ridge_aware_protocol.py:131–138` reads D299's
`best_2d_theta_frac`, `best_2d_sig_i_frac`, and `best_2d_sig_r_frac`, averages
combined-ridge vectors, and Euclidean-normalizes their mean. The recorded
unit vector is (.4040724396, −.5316742626, −.7443439676). The nearby
D300 `combo_vec` implementation at lines253–257 sets each raw parameter
to its reference value times (1+fraction). Consequently the displayed
direction is in fractional coordinates, not raw parameter increments.
The active technical archive now declares that normalization.

D302's actual-data result and manifest identify the four anchors and
prevent the earlier mistaken D282 citation from substituting for the ridge
comparison. The source index preserves the D300/D384 implementation hashes.
The symbol theta in this comparison is banker survival, not Calvo stickiness.

The technical-tail statistical repair follows elementary finite-sample
logic, without running a new experiment: truth need not maximize a sample
objective; posterior draws generally lie below a mode in density; a nominal
90% interval can miss the truth; and overlapping parameter rows from three
datasets do not provide 42 independent coverage replications. The retained
exploration diagnostics and numerical values are descriptive records under
their actual historical methods. These corrections remove invalid inferences;
they do not establish posterior convergence or a new recovery result.
