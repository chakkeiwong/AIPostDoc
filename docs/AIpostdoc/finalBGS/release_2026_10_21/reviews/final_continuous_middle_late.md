# Final continuous author read: middle and late sections

Frozen artifact: `docs/AIpostdoc/finalBGS/release_2026_10_21/build_evidence/integrated_v9/bgs_release_candidate_2026_10_21.pdf`.

PDF SHA256: `4edca1abef181e1da40126b9ac4f1bfd61d328806a39c13e954ff7c9d06d6db4`. Build/source manifest SHA256: `862fe90c4865383da7a76a8ce60becafc4dab9265ac6fa0087352f73346dd274`.

Read scope: every PDF page 346–430 (85 pages), in order, in 15 batches of at most six pages. Each page was opened individually at 110 dpi using PyMuPDF 1.27.2.2. Durable images and their hashes are listed in `final_continuous_middle_late.json`. No text extraction, page-map equality, or thumbnail contact sheet stood in for this reading.

This is an author follow-up on integrated_v9. Earlier independent v4/v5 reviews remain separate. The frozen candidate contains six local follow-ups listed below; subsequent repairs require a separate change inspection. This report does not grant human acceptance or independently certify every source/equation.

## Findings

- **ML01 (minor; PDF 349, 350, 355):** Smets–Wouters foundation is called a verification-record chapter although the named chapter is Chapter7 in PartII. Repair: Use the named Chapter7 foundation reference without the stale verification-record label. Sources: `source/paper_appendix_mathematical_issues_reader_chapter.tex:99`; `source/paper_appendix_mathematical_issues_reader_chapter.tex:139`; `source/paper_appendix_mathematical_issues_reader_chapter.tex:404`.

- **ML02 (substantive_local; PDF 353):** Negative notional rate is used as the binding condition even though the manuscript permits a general shifted floor. Repair: Say the notional rate is below the declared floor. Sources: `source/paper_appendix_mathematical_issues_reader_chapter.tex:282`.

- **ML03 (substantive_local; PDF 372, 387, 392, 425, 429):** Slack>floor and binding<=floor appear after the manuscript declared equality-as-slack. The technical selector inequalities on PDF426 separately record historical non-strict acceptance and must retain that provenance. Repair: Align the manuscript tie assignment or explicitly declare where a historical diagnostic convention differs. Do not change historical runtime flags or results. Sources: `source/sme_scene_computation.tex:95`; `source/parts_v_vi_scientific_reader_route.tex:769`; `source/sme_scene_errors.tex:70`; `source/part_iv_candidate_and_evidence_archive.tex:1701`; `source/part_iv_candidate_and_evidence_archive.tex:23.10`.

- **ML04 (substantive_local; PDF 371):** Larger measurement variance is said to give a less surprising likelihood without limiting that statement to the local range. With residual2, d ell/dS=(4-S)/(2S^2), positive only below S=4. Repair: Qualify the increase as modest/near the stated total variance .16, retaining the determinant penalty. Sources: `source/sme_scene_computation.tex:55`.

- **ML05 (minor; PDF 418):** Technical-record opening says computation enters only now and asks what is earned before computation begins, although PDF417 declares the main argument complete. Repair: Use retrospective or dependency-based wording appropriate to the supporting technical record. Sources: `source/part_iv_candidate_and_evidence_archive.tex:1291`; `source/visual_master_catalog.tex:1356`.

- **ML06 (substantive_local; PDF 428):** Covariance repair display uses U,D,D_+,epsilon without first defining the spectral decomposition and positive eigenvalue floor. Repair: Define the orthogonal spectral decomposition and diagonal eigenvalue clipping before the display; retain the factor-versus-symmetric-square-root distinction. Sources: `source/part_iv_candidate_and_evidence_archive.tex:1920`.

## Cumulative reading

**V (PDF 346–366).** Source/model disagreements are separated from computation symptoms. Timing, investment-shock normalization, bank valuation news, entrant asset bases, long-bond returns and liquidity units keep explicit economic meanings. ML01/02 are local navigation/condition repairs.

**VI (PDF 367–409).** Model/data/parameter targets precede comparisons. Parameter-density transformations and curvature retain their terms. D140 replay, B16 diagnostics and later active-liquidity results have distinct ownership. ML03/04 require local convention/qualification repairs; no broader result-strengthening found.

**VII (PDF 410–415).** The conclusion preserves the affirmative conditional mechanism and reproduced public results together with the missing full-model, posterior and exact-path evidence. The stated four scientific upgrades fit those gaps.

**Technical Verification Record entry (PDF 416–430).** The record declares a supporting specialist role and generally preserves the prior conclusion. The one-point kernel arithmetic, paired-draw headline definition and finite-domain path failure claims remain bounded. ML03 recurs; ML05/06 repair stale staging and missing matrix notation.

## Continuous entry and exit states

### Batch 1: PDF 346–351

Entry: The preceding central reconstruction fixes the paired-draw headline target and separates B16 regime diagnosis from author-output replay; the next question is what a declared candidate actually computes.

Part V clearly separates source/model defects from runtime symptoms. Current inherited capital supplies services before new investment is installed. The investment shock map v_i=(1+b_i)gamma^2 S'' epsilon_i is repeated with b_i=beta gamma^(1-sigma_c); the .004975 versus .0025 illustration holds the written normalized innovation fixed. The bank-discount discussion now states E_(t-1) Mhat=-r_(t-1), retains realized news, and introduces bank-held, total-asset and historical hybrid entrant laws separately. All six page renderings are legible.

Exit: The entrant-law comparison has three explicit quantity/weight conventions; next comes how their asset bases react to ownership changes, followed by the long bond and liquidity.

Observed local follow-ups: ML01: PDF349–350 call the Smets–Wouters foundation a verification-record chapter, although its named chapter is Chapter7 in PartII. The title remains searchable and the mathematics is unaffected; minor stale navigation wording.

### Batch 2: PDF 352–357

Entry: The entrant-law comparison has three explicit quantity/weight conventions; next comes how their asset bases react to ownership changes, followed by the long bond and liquidity.

The fixed-price holder swap separates bank-held entry funds (10 to8), total-assets funds(17 unchanged), and hybrid weights. The long-bond level payoff has current continuation price in the numerator and lagged purchase price in the denominator. Real zero-baseline liquidity and nominal GDP-scaled observations are distinguished. Source C.38 and the historical YAML fixed points are displayed separately, including rho=0 and convergence conditions. The exact shifted gross-log-rate floor and annualized net-rate derivative retain Rbar. The wage gap uses the household MRS wage; closure then requires flexible allocation, measurements, steady coefficients and regimes. Layout and displayed formulas are readable.

Exit: Appendix I changes the endogenous QE rule and leaves a local reconstruction/table interval tension; the reader must next distinguish the sample, posterior and changed-economy tasks of Appendices J–L.

Observed local follow-ups: ML02: PDF353 says a negative notional rate selects the regime without its declared-floor condition, contradicting the general shifted floor correctly stated on PDF355. Root notified for local wording repair. ML01 repeated: PDF355 again calls the Chapter7 SW foundation a verification-record chapter.

### Batch 3: PDF 358–363

Entry: Appendix I changes the endogenous QE rule and leaves a local reconstruction/table interval tension; the reader must next distinguish the sample, posterior and changed-economy tasks of Appendices J–L.

Appendix J retains both2008Q2/Q3 sample choices; K permits a finite ridge-like local reconstruction without a stable variant posterior; L needs borrower/aggregation/measurement closure. Chapter18 closes by propagating timing, values, normalization and measurements through the purchase mechanism. Chapter19 then identifies six YAML roles, separates immutable author files from local candidate copies and distinguishes runtime recovery, likelihood/prior accounting, derived-parameter recomputation and replay. The mathematical liquidity example retains (lambda_CBL+nu_CBL)Lq and does not equate one coefficient being zero with removing the mechanism. All pages are readable.

Exit: Software symptoms now have distinct possible causes; the next step is the actual liquidity restriction, transformed prior/covariance issue and a controlled order of computation.

### Batch 4: PDF 364–369

Entry: Software symptoms now have distinct possible causes; the next step is the actual liquidity restriction, transformed prior/covariance issue and a controlled order of computation.

The liquidity example computes .149+.74106106≈.8901 and distinguishes zeroing lambda, zeroing current shadow contributions, and removing lagged funding. The posterior identity separates likelihood from prior; near-boundary covariance problems are treated as geometry/support symptoms. Runtime timings are explicitly heterogeneous planning evidence rather than a speed ranking. PartVI opens with a coherent sequence: identify computed model, compare implementations, inspect posterior/replay/path evidence, then return to the purchase. No new clipping, broken diagram or symbol defect observed; historical timing measurements are read, not rerun.

Exit: The reader enters Chapter20 expecting an explicit state/measurement/parameter target before any software or empirical result can be interpreted.

### Batch 5: PDF 370–375

Entry: The reader enters Chapter20 expecting an explicit state/measurement/parameter target before any software or empirical result can be interpreted.

The hidden-state example gives K=.08/.16=.5 and mean9; its log-density calculation excludes only the stated Gaussian constant and gives−11.58. Fixed-regime Gaussian assumptions, independent innovations/errors, affine intercept, dimensions and positive-definite innovation variance precede equations20.8–20.18. Prediction, covariance propagation, gain and update follow their stated conditional roles. Ensemble filtering is explicitly an approximation for state-dependent regimes. Output growth and annualized inflation/FFR formulas preserve trend, Rbar and actual versus notional rates. Displays and figure arrows are legible.

Exit: The observation map is now explicit; parameter coordinates, prior density, curvature and matched-model tests must use the same mathematical target.

Observed local follow-ups: ML03: PDF372 regime-validation prose requires rate above floor at slack dates; the manuscript convention permits equality, so at or above is needed. sme_scene_computation.tex:95; root notified. ML04: PDF371 says larger measurement variance gives less surprising likelihood without a local qualifier. At residual2, d ell/dS=(4−S)/(2S²), so this holds near S=.16, not for arbitrary larger S. sme_scene_computation.tex:55; root notified. PDF375 correctly retains the determinant penalty.

### Batch 6: PDF 376–381

Entry: The observation map is now explicit; parameter coordinates, prior density, curvature and matched-model tests must use the same mathematical target.

The zero-baseline stock exception uses absolute deviations, not undefined logarithms. Logistic parameter transforms precede their density Jacobian; covariance transport is local, while the full transformed-density Hessian retains gradient-times-transform curvature and log-Jacobian curvature. Posterior normalization is stated separately from the log kernel. The one-point pydsge/Dynare decomposition keeps likelihood difference .0534862 separate from prior difference1.7696430. The generated-data account names shock lookup and .15-scale truth errors before its repaired3.83e−11 parity result. Historical YAML liquidity recursion and C.38 funding benefit remain distinct, including rho=0. No new local mathematical or rendering defect found.

Exit: Chapter20 establishes bounded implementation agreement and a correctly declared liquidity experiment, then prepares to ask what posterior exploration, replay and exact path checks actually show.

### Batch 7: PDF 382–387

Entry: Chapter20 establishes bounded implementation agreement and a correctly declared liquidity experiment, then prepares to ask what posterior exploration, replay and exact path checks actually show.

Chapter20 ends with bounded cross-software agreement. Chapter21 separates author54-dimensional stored sampler(split≈13.22) from local46-parameter D386 runs(split≈3.82,92walkers,16steps), with no convergence inference from short chains. The replay averages paired differences over2000draws before date extrema, preserving annualized inflation scale4 and the three reported values. D140 baseline/final zero flags and other8/2000 flags do not become an exact-proof claim. The next section explicitly changes to historical limited-B16 paths;145snapshots,74exports, family4 exit-to-slack and later D286 are kept distinct. PDF386 has a short continuation followed by large whitespace, but no lost text or broken equation.

Exit: The B16 one-spell search fails on its retained vectors; forced-path sensitivity and the separate active-liquidity/D286 comparison now need their own bounded interpretation.

Observed local follow-ups: ML03 expanded: PDF387 equations21.4–21.5 use binding<=floor and slack>floor while claiming the earlier inequalities, which used equality-as-slack. parts_v_vi_scientific_reader_route.tex:769–781 and sme_scene_errors.tex:70. Root notified to align or explicitly state the tie convention, without changing historical flags or results.

### Batch 8: PDF 388–393

Entry: The B16 one-spell search fails on its retained vectors; forced-path sensitivity and the separate active-liquidity/D286 comparison now need their own bounded interpretation.

The101-period prefix agreement and185-period D286 discrepancy remain separate. The paired verdict expressly reproduces public author magnitudes while rejecting tested B16 regime acceptance, without transferring local flags to author paths. Tables/figures distinguish summary reproduction, plotting and structural regeneration. AppendicesI–L retain distinct QE-rule, endpoint, ridge and borrower-closure problems. The four-world teaching contrast separates wrong capital timing, inaccessible saved state, excluded search domain and regime inconsistency. The general floor wording at PDF392 is repaired, while its tie convention still shares ML03. Figures/table remain readable; PDF389 has substantial whitespace after a short summary table.

Exit: The four failure classes now provide the organizing logic for the final causal diagnosis: capital clock, bank valuation, policy/measurement units and numerical evidence.

Observed local follow-ups: ML03 repetition visually confirmed at PDF392: binding margin<=0 and slack>0. Its prose otherwise uses the declared floor correctly.

### Batch 9: PDF 394–399

Entry: The four failure classes now provide the organizing logic for the final causal diagnosis: capital clock, bank valuation, policy/measurement units and numerical evidence.

The final synthesis repeats the investment primitive/divided normalization with b_i and standard-deviation conversion, including the .002475 fixed-written-shock difference. It defines gross production F and effective services before the capital payoff MC[U J−Psi(U)]+(1−delta)Q. Bank valuation retains the conditional Euler restriction plus valuation news. The entrant comparison explicitly distinguishes equations15.7,15.8,15.9 and identifies15.10 as the first-two-law difference. Bond price signs follow the level payoff and its named downstream uses. Real liquidity/GDP scaling and source-versus-YAML fixed points stay consistent. No new substantive relation or rendering defect; PDF398 has a short section ending with whitespace.

Exit: Liquidity units and both steady shadow-value specifications are established; the synthesis now must keep rate floors, household wages and observations consistent before interpreting computational failures.

### Batch 10: PDF 400–405

Entry: Liquidity units and both steady shadow-value specifications are established; the synthesis now must keep rate floors, household wages and observations consistent before interpreting computational failures.

The rate repeat uses shifted floor and realized log real return, while the preference wedge stays in its pricing condition. Nonseparable utility explains the household-wage consumption coefficient1; the wage Phillips gap has the correct sign. Growth, inflation, FFR and zero-stock observation mappings preserve their units. The synthetic failure narrative keeps low-amplitude parity distinct from full-amplitude recovery. The total likelihood derivative includes the derived-parameter chain term, and transformed prior density retains its Jacobian. Search-domain and QL examples distinguish restricted search, redundant rows, omitted constraints and genuine regime failure. No new equation, prose-target or rendering defect identified.

Exit: Computational access/search/rank failures have been separated from the model's substantive path and posterior problems; the final empirical synthesis must keep that ownership.

### Batch 11: PDF 406–411

Entry: Computational access/search/rank failures have been separated from the model's substantive path and posterior problems; the final empirical synthesis must keep that ownership.

Matched initial state and residual shocks remove that specific explanation for the tested full-path discrepancy. D386 versus author-sampler dimensions/statistics and D140 versus B16/D286 paths remain explicit in the repeated summary. The HDF shape discrepancy is preserved even though printed tables reproduce, and a possible trimming/export explanation remains unestablished. Figures2–3 are not assigned B16 failures. The appendix and current/superseded-candidate discussion prevents likelihood/path evidence moving between different economies. Chapter21 ends with an affirmative conditional mechanism and public reproduction, followed by the precise missing structural verification. PartVII opens cleanly.

Exit: The committee receives a coherent mechanism and reproduced public outputs, together with candidate/identification/path limits; its conclusion must retain those limits without erasing the positive results.

### Batch 12: PDF 412–417

Entry: The committee receives a coherent mechanism and reproduced public outputs, together with candidate/identification/path limits; its conclusion must retain those limits without erasing the positive results.

Chapter22 retains scarce bank capacity, imperfect household arbitrage, dated installation, sticky prices and a binding nominal floor as the conditional mechanism. Investment can rise, inflation fall, and consumption fall; slack bank capacity and costless household arbitrage limit that transmission. D140 author replay, the74local B16 event failures and later active-liquidity tests keep their distinct ownership. The affirmative conclusion preserves a coherent mechanism, a restricted cross-software candidate and reproduced tables/public output, while exact author structural effects, a unique full-BGS model and publication-grade posterior convergence remain unestablished. Four evidence upgrades are named: source-backed liquidity closure, ridge-aware posterior functional analysis, same-object regime/path error evidence and same-variant appendix output evidence. PDF416 opens the Technical Verification Record; PDF417 declares the main argument complete and its technical chapters specialist support, not new premises superseding Chapter22. D-identifiers are reproduction coordinates, not general-reader prerequisites. All six pages are legible.

Exit: The main conclusion is bounded consistently with the evidence. The technical record must now preserve detailed model/experiment ownership and support rather than strengthen that conclusion.

### Batch 13: PDF 418–423

Entry: The main conclusion is bounded consistently with the evidence. The technical record must now preserve detailed model/experiment ownership and support rather than strengthen that conclusion.

Chapter23 revisits model, likelihood, prior, counterfactual and regime evidence under distinct fixed inputs. It explicitly keeps restricted same-model numerical agreement, public replay and B16 path diagnosis separate. The mode/covariance explanation now states an interior local mode and positive-definite negative-log-density Hessian; covariance proposals need not equal that inverse. The D139A bridge retains its historical investment loading and YAML liquidity helper as the compared specification rather than new source corrections. Equation23.2 decomposes the kernel residual; a direct arithmetic check of the printed component values reproduces1.8231292417925715=.05348621221992289+1.7696430295727268 to floating-point roundoff. Displays and table are legible.

Exit: The technical record has restated the fixed model and the one-point likelihood/prior comparison; the next pages must keep later data, parameter and path evidence attached to the correct model.

Observed local follow-ups: ML05: PDF418 technical-record opening still says Computation enters only now and asks what is earned before computation begins, although PDF417 declares the main argument complete. Minor stale staging language; root notified with source locations.

### Batch 14: PDF 424–429

Entry: The technical record has restated the fixed model and the one-point likelihood/prior comparison; the next pages must keep later data, parameter and path evidence attached to the correct model.

The one-point likelihood residual is not compared with the absolute log-likelihood scale. The replay forms date means of paired baseline-minus-no-policy paths before extrema and applies inflation scale4. D140 baseline/final zero flags and8/2000 intermediate flags remain distinct from the subsequent local B16 test. The145flagged snapshots/74exported vectors, family4 exit-to-slack failure and inactive family1 array entries are explained; a separate scan finding no accepted finite one-spell candidate does not become global equilibrium nonexistence. The later full-author exactness task remains distinct. Zero-baseline liquidity is an absolute real stock, GDP-scaled ratios distinguish nominal and real values, and covariance regularization is correctly said not to identify the economics. Piecewise-linear anticipated-path acceptance does not imply an exact nonlinear stochastic solution. All displayed pages are legible.

Exit: The technical record identifies how B16 path failure differs from D140 replay and limits exactness to the declared piecewise-linear problem. The next page closes that distinction before handing off detailed posterior and later experiment evidence.

Observed local follow-ups: ML03 repeats: PDF425 and429 assign equality to binding while earlier manuscript assigns it to slack; PDF426 separately records historical selector inequalities with non-strict bounds on both sides, which should be preserved as historical evidence. Root notified. ML06: PDF428 covariance regularization uses U,D,D_+,epsilon without first defining the orthogonal spectral decomposition and positive eigenvalue floor. Root notified with a suggested local definition; the covariance-factor versus symmetric-square-root distinction itself is correct.

### Batch 15: PDF 430

Entry: The technical record identifies how B16 path failure differs from D140 replay and limits exactness to the declared piecewise-linear problem. The next page closes that distinction before handing off detailed posterior and later experiment evidence.

The h185 comparison is explicitly attached to later active-liquidity candidate D286, with common-variable166.41, headline22.44 and path-scale ratio2.11 against the stated.05 screen. It is not attached to B16 or D140. An accepted quantitative error bound can justify approximation without making a path exact, and the text says neither B16 nor the later candidate currently has that bound. Section23.11 starts a shared-method versus author-specific account: conditional piecewise-linear solving is common, while replayed public outputs do not establish an exact mask path. The page is legible.

Exit: Chapter23 has kept D140 replay, historical B16 event failures and D286 active-liquidity185-period comparison distinct. Section23.11 begins the method comparison with shared conditional piecewise-linear solving and the author-specific stored-output replay, before the OccBin-specific discussion.

## Scope and handoff

PDF 386, 389, and 398 have short continuations or summaries followed by substantial whitespace. No missing text, clipped display, or illegible figure was observed. These are pacing observations.

Chapter23 has kept D140 replay, historical B16 event failures and D286 active-liquidity185-period comparison distinct. Section23.11 begins the method comparison with shared conditional piecewise-linear solving and the author-specific stored-output replay, before the OccBin-specific discussion.

- This is an author follow-up, not an independent mathematical/source audit or human acceptance.
- No scientific experiment, sampler, likelihood, solver or model was rerun; the only numerical check was arithmetic of printed log-kernel components.
- The reading is bound to frozen integrated_v9. Later corrections require their own recorded delta inspection; this record does not silently certify a newer PDF.
- Image/page coverage confirms what was inspected, not absence of all possible defects.
