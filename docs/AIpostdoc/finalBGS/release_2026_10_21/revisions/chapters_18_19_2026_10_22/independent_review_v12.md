# Independent review of Chapters 18–19, frozen v12

Date: 2026-10-22. Reviewer: independent native collaboration reader, separate from the authoring agent. Target: the six frozen comprehension questions for the revised Chapters 18–19 and their immediately surrounding Part openings. This is a bounded reader, mathematical, source, and rendering witness; it is not whole-book acceptance, human acceptance, foundation-readiness approval, or a claim that a corrected economic model was executed.

**Verdict: focused repair required for one dated-return implication.** All six requested questions are answerable from the manuscript, and the principal replacement equations and proposed diagnostics are explicit. The bond-price sign test on physical page 354 correctly concerns the realized return at date t, but its immediately following spread conclusion concerns an expected return at t+1. That implication needs correction in this chapter and its cited Boundary Four discussion. The equations deriving the C.79 replacement are correct. The other findings below are polish or bounded completeness points, not reasons to reopen economic experiments.

## Scope, preflight, and actual inspection

The baseline is frozen integrated_v11, not an inactive duplicate. I read the actual 110 dpi full-page renders of physical pages 346–373 in order, in batches 346–351, 352–357, 358–363, 364–369, and 370–373. Printed page numbers are physical page minus 15. Chapter 18 occupies physical 348–361 (printed 333–346); Chapter 19 occupies 362–371 (printed 347–356). No contact-sheet reading was substituted for those pages.

The skeptical preflight passed for this review: the task tests whether the repaired text tells the reader what is wrong and what must change, not whether the book has more pages or compiles. Frozen source and existing scientific witnesses are the comparator. A mathematical misstatement, invented execution status, or illegible replacement would veto delivery. No model execution, new estimation, source-model edit, install, or external disclosure was needed. The review stops after an initial report and one focused follow-up for concrete changes under the existing revision plan.

I read the project instructions, scholarly-readability mission and state, relevant skill and equation/rendering rubrics, and the revision plan. Both mission validators returned accepted structural consistency; those results do not certify prose or science.

The sequential reader states were:

| Batch | Entry and exit understanding |
| --- | --- |
| 346–351 | Entry: identify what the two issue chapters promise. Exit: the chapter distinguishes observed source/code discrepancies from possible reconstruction errors; capital timing and shock normalization are explicit, while C.75 now needs its full product-rule replacement and conditional-versus-realized distinction. |
| 352–357 | Entry: the chapter distinguishes observed source/code discrepancies from possible reconstruction errors; capital timing and shock normalization are explicit, while C.75 now needs its full product-rule replacement and conditional-versus-realized distinction. Exit: C.75 requires the negative conditional rate term, the steady multiplier M and realized valuation news; C.77 requires bank-held deviations, while C.79's positive current-price derivative is already present in the inspected YAML. Liquidity still has distinct source/helper formulas, and a zero-effect claim requires coordinated changes rather than setting one coefficient to zero. |
| 358–363 | Entry: C.75 requires the negative conditional rate term, the steady multiplier M and realized valuation news; C.77 requires bank-held deviations, while C.79's positive current-price derivative is already present in the inspected YAML. Liquidity still has distinct source/helper formulas, and a zero-effect claim requires coordinated changes rather than setting one coefficient to zero. Exit: model closure and Appendices I–L require distinct missing definitions or inference work; finite historical candidates do not certify those variants. Chapter 19 attributes failures by layer and promises concrete local compatibility fixes, objective decomposition, recomputation and path checks. |
| 364–369 | Entry: model closure and Appendices I–L require distinct missing definitions or inference work; finite historical candidates do not certify those variants. Chapter 19 attributes failures by layer and promises concrete local compatibility fixes, objective decomposition, recomputation and path checks. Exit: the local loader shims, matched-point objective accounting and three classes of validation checks are concrete. Transform-density and curvature formulas are explicit; lower-bound flag failures remain unresolved and are distinguished from D140 stored-output replay. The remaining pages must close the run-order claim without promoting budgets or finite paths into scientific acceptance. |
| 370–373 | Entry: the local loader shims, matched-point objective accounting and three classes of validation checks are concrete. Transform-density and curvature formulas are explicit; lower-bound flag failures remain unresolved and are distinguished from D140 stored-output replay. The remaining pages must close the run-order claim without promoting budgets or finite paths into scientific acceptance. Exit: the run order separates completed loader/accounting work from proposed model and validation work. Runtime values are budgeting evidence, and Part VI continues with declared computational questions. |

I compared the actual v11/v12 Chapter 18 source and the **newline-delimited** BGSORIGINALPYDSGESTART/END Chapter 19 blocks. There is a material body delta: faulty and replacement rows, diagnostic formulas, local shim details, and execution-status distinctions replace generic referrals. I did not treat earlier inactive duplicate prose as the active Chapter 19. This is a checked content delta, not an empirical claim that a human prefers v12 to v11; no fresh human comparison occurred.

## Answers obtained from the manuscript before witness inspection

### 1. C.79: exact error, replacement, and YAML status

Physical page 354, equations (18.5)–(18.6), states the faulty row as

\[
-R^b(r_t^b+q_{t-1}^b)=\kappa_\tau q_t^b.
\]

It conflicts with the level payoff \(R_t^bQ_{t-1}^b=\xi+\kappa_bQ_t^b\): the continuation-price effect has the wrong sign and the coefficient should be bond decay \(\kappa_b\), not fiscal tax feedback \(\kappa_\tau\). Substitution of proportional deviations, subtraction of the steady identity, and division by \(Q^b\) give

\[
R^b(r_t^b+q_{t-1}^b)=\kappa_bq_t^b,
\qquad R^br_t^b=\kappa_bq_t^b-R^bq_{t-1}^b.
\]

The inspected YAML already has the positive form and its maturity parameter `mat`; its return row should receive **no additional sign flip**. A reconstruction that copied the printed error must repair the payoff and its consistently dated receivers. Remaining confusion: the final paragraph goes from a current-price/realized-return test to a next-period expected-spread conclusion without changing the date. Finding B1 below identifies the precise repair.

### 2. C.75: replacement, steady M, and realized news

Physical pages 351–352, equations (18.1)–(18.3), define \(\Omega_t=M_tH_t\), \(M_t=\Lambda_t/\Lambda_{t-1}\), and \(H_t=(1-\theta)+\theta(1+\mu_t)\nu_{n,t}\). The product derivative is

\[
\Omega\widehat\Omega_t=\Omega\widehat M_t+
M\theta\nu_n[(1+\mu)\widehat\nu_{n,t}+\mu\widehat\mu_t].
\]

The source row omits the steady multiplier M on the second term; doing that imposes M=1, which the deviation convention alone does not imply. Under the stated safe-real-return normalization, the Euler equation gives \(E_{t-1}\widehat M_t=-r^d_{t-1}\). Realized valuation therefore has

\[
\Omega\widehat\Omega_t=-\Omega r^d_{t-1}+\Omega\eta^M_t+
M\theta\nu_n[(1+\mu)\widehat\nu_{n,t}+\mu\widehat\mu_t],
\quad E_{t-1}\eta_t^M=0.
\]

Only the conditional mean of the innovation vanishes. Setting it to zero path by path requires perfect foresight or an explicitly suppressed innovation; nominal payoff conversion needs inflation. YAML already uses a negative lagged rate term under its own stationary scaling, so its scaling and news treatment need reconciliation rather than a blind sign flip. The chapter explicitly says that the complete corrected stochastic model has not been run. No unresolved comprehension issue remains for this question.

### 3. Entrant YAML hybrid and holder-swap test

Physical pages 352–353 distinguish three laws. C.25/C.77 uses bank holdings; a total-asset comparator changes both the steady weights and quantity deviations; the historical YAML combines bank-held weights with total-quantity deviations. Equation (18.4) supplies the source-consistent linear row:

\[
N_nn_{n,t}=\frac{\omega}{\gamma}
\{K_b(q_{t-1}+k_{b,t-1})+Q^bB_b(q^b_{t-1}+b_{b,t-1})\}.
\]

Replace YAML's \(k_{t-1},b_{t-1}\) by \(k_{b,t-1},b_{b,t-1}\), retaining the bank-held weights and consistent steady entrant wealth/financing counterpart. There is no deposit-return multiplier in C.25. With \(\omega/\gamma=0.1\), a fixed-price purchase reducing bank assets from 100 to 80 lowers entrant wealth from 10 to 8; total assets remain 170, so the full-total comparator stays at 17 and the YAML hybrid does not react to the ownership transfer. This test separates the source law from the other two; their coefficients are needed to distinguish the hybrid from the total law. Historical simulations retain the equations actually used. No remaining confusion.

### 4. Zero liquidity coefficient versus zero economic effect

Physical pages 355–356 and 365–366 say why \(\lambda_L=0\) is insufficient. The implemented current term is \((\lambda_{CBL}+\nu_{CBL})L_t^q\), and lagged retained earnings also depend on liquidity. The positive anchor is \(0.149+0.74106106027890639\simeq0.8901\). Holding the shadow value fixed leaves about 0.7411; recomputing it can change that number without making it zero.

The source C.38 formula retains a current funding benefit \(\beta\Omega(R^d-R^L)\) when \(\rho_{cbl}=0\), whereas the historical YAML helper yields zero. Their discount, return, and stationary-unit definitions must be reconciled before substituting one formula for the other. A no-intervention experiment sets the stock and innovations to zero. A different experiment allowing liquidity to vary with no economic effect must remove all its contributions to balance sheet, incentive, continuation value, and lagged retained earnings consistently and declare the state/observation treatment. Check zero derivatives of bank capacity/net worth with respect to current and lagged liquidity, holding the other inputs fixed.

The stock has zero steady state and must use additive level units. Convert the observed share with \(L_t^q=Y_t\widetilde L_t\), or \(L_t^q\simeq\bar Y\widetilde L_t\) to first order, after converting percent to a fraction. The manuscript does not certify a common source/YAML liquidity implementation or a completed zero-effect counterfactual. The remaining uncertainty is scientific, stated explicitly, and does not prevent understanding the proposed changes.

### 5. Objective, derived-coefficient, and covariance checks

Physical page 365 first puts both programs under the same objective sign and separates log likelihood, individual log priors, and density coordinates. The matched-point differences are 1.8231292 in the posterior kernel, 0.0534862 in likelihood, and 1.7696430 in prior. Compare each prior's support, family, hyperparameter convention, truncation normalization, and coordinate; repeat at neighboring admissible points to distinguish a constant normalization difference from a parameter-dependent change. The one-point accounting is complete; function equality over a region is not established.

Physical pages 367–368 add concrete mathematical checks. For a sampler in z with \(\vartheta=T(z)\), include \(\log|\det J|\) when transforming a density defined on \(\vartheta\). Do not double-count it for a prior already on z or confuse this with optimizing a structural-coordinate mode. The logistic/uniform example makes the test usable. Recompute all dependent steady-state quantities after each primitive-parameter transform and before building model/observation matrices; compare both derived coefficients and likelihood at the same point and parameter perturbations. A one-point match cannot expose a frozen dependency.

For covariance, check objective sign, gradient/stationarity, support, parameter updates, finite-difference scale, and eigenvectors of small or negative eigenvalues. The manuscript gives the full transformed-density Hessian, including the second derivatives of T and of the log Jacobian, and distinguishes it from \(\Sigma_\vartheta\simeq J\Sigma_zJ'\). Proposal regularization can leave a correctly evaluated target unchanged; flooring covariance inside the likelihood changes that likelihood where active. Suspected frozen coefficients and proposed transform/curvature checks are not asserted to be proven upstream bugs. Stable variant posterior inference remains uncompleted. No remaining comprehension issue.

### 6. Actual local repairs, unresolved paths/appendices, and attribution

Physical pages 363–365 name four local loader shims: remove Numba `cache` arguments; provide `grgrlib.core` helper aliases; provide the missing multivariate-normal `mvn_logpdf` wrapper through SciPy; and read/default SymPy symbol date fields through local `TSymbol` properties. Saved author files then loaded and the stored-output replay ran. This is local runtime compatibility evidence, not a patched upstream release or independent posterior estimation.

Physical pages 368–369 explain that flag 1 means no accepted exact spell pair and a finite fallback; flag 2 means fallback return-crossing search exhaustion. Seventy-four exported exit-condition events had no accepted pair in the scanned grid; wider search to (6,64) left sixteen flagged official-mask rows. Exact replacement paths remain unresolved. Preserve flags, reproduce the violated margin from full state/shock vectors, and verify all active inequalities, tie conventions, exit rules, and terminal continuation. D140's stored 2,000-draw replay is a distinct calculation.

Physical pages 359–360 give distinct remaining Appendix I–L tasks: I needs an explicit endogenous-QE/shock-scale mapping; J retains 2008Q2 versus 2008Q3 until source evidence selects an endpoint; K's repaired stale search guard allows finite mechanics but does not resolve ridge-like inference; L needs loan scale, household aggregation, debt stabilization, and BAA/private-loan measurement/covariance relations. None is repaired by relabeling a baseline replay. No general upstream bug attribution follows. Minor completeness points P3–P4 below remain.

## Mathematical and source verification

The checks below used the frozen source and durable witnesses after the manuscript-only answers were formed. I did not rerun economic computations.

| Claim checked | Inspected evidence and reasoning | Verdict |
| --- | --- | --- |
| C.75 product, sign, and conditional distinction | Published-appendix text at C.34/C.75; frozen `part_iv_candidate_and_evidence_route.tex` lines 49–147; `chapter_7_source_led_archive.tex` C.75 ladder at 3702–3760. Direct product differentiation supplies M; the safe-real Euler linearization supplies the conditional negative term. | Correct for the explicitly stated target and normalization. It does not settle nominal-risk treatment or implement a full model. |
| C.25/C.77 replacement | Published appendix C.25/C.77; YAML lines 68 and 195; frozen Branch Two lines 151–244. YAML really uses bank-held weights and aggregate k,b deviations. The fixed-price transfer arithmetic is 0.1×20=2. | Correct source/code discrepancy and replacement. |
| C.79 replacement | Published appendix C.47/C.79; YAML line 74; frozen Boundary Four lines 335–365. Expanding the level payoff gives (18.6), with no extra steady Q factor. | Correct replacement; B1 concerns the subsequent dated inference. |
| Spread receiver timing | YAML lines 111–113 and 157 define `excessreturnkb=rk(+1)-rb(+1)` and GZSpread from it. Frozen receiver equations also use \(E_t r_{t+1}^b\). | B1 is a confirmed timing defect. |
| C.38 versus YAML | Published C.38; archive expanded C.38 at line 1656; YAML line 204; frozen Branch Five lines 450–473. Solving the stated scalar fixed point yields the displayed fraction. With persistence zero, the source's current payoff survives while the helper's numerator vanishes. | Correct distinction and conditional algebra. No common implementation is thereby validated. |
| Zero-liquidity units | Frozen Branch Five, source C.71 convention, and direct first-order expansion of a zero numerator divided by positive Y. | Correct level/share conversion. |
| Coordinate density and Hessian | Equation (19.1) follows change of variables. Differentiating \(f_\vartheta(T(z))+g(z)\) twice gives (19.2); the gradient-weighted transformation term vanishes at structural stationarity, not the log-Jacobian curvature. Logistic derivative is \(\rho(1-\rho)\). | Correct as written under smoothness and nonsingular-J assumptions; no claim that a particular sampler omitted it. |
| Local shims | D140 script functions `install_numba_cache_shim`, `install_compat_shims`, and `install_pydsge_symbol_shim`; its shim TSV records installed/present status. | The four stated local shims exist. Their wider semantic equivalence is not established by loading. |
| Matched-point objective numbers | D275 reconciliation record and D139A machine JSON. The three differences agree with the arithmetic; JSON has 45 parameters and 186 loaded rows. | Correct restricted matched-point description; not function equality. |
| Positive-liquidity anchor | D83–D86 `final_report_d83_d86.md` gives 0.149, 0.74106106027890639 and the two liquidity channels; it records the zero-effect runtime gate as blocked. | Correct anchor and current non-promotion. The manuscript's warning about recomputing the shadow value is necessary. |
| OBC numbers/status | Frozen scientific reader route lines 777–839 and technical source discussion around 11648–11685 preserve the 74 events, (6,64), sixteen failures, and 645.7162 difference. | Consistent with existing witnesses; I did not independently execute the selector or reproduce these numbers. |
| D140 status | Saved `counterfactual_preflight_result.json`, D140 result, and script: 2,000 draws, 409.692544 seconds; sim0/sim3/sim4 flags zero; sim1 and sim2 flags eight each. | Replay/independent-estimation distinction correct. P3 requests full wording for the two intermediate paths. |
| Appendix I–L limits | Frozen scientific reader route 898–935, technical Appendix K source-guard discussion around 12849–12899, and the chapter's explicit remaining definitions. | Consistent with retained bounded reconstruction evidence; no new variant or posterior claim. |

## Findings and requested disposition

**B1 — mathematical blocker, physical p354 / printed p339, final paragraph of 18.3.1.** The realized payoff test holds \(Q_{t-1}^b\) fixed and raises \(Q_t^b\), so \(\Delta r_t^b=(\kappa_b/R^b)\Delta q_t^b>0\). The immediately following claim that the capital-minus-bond spread must fall does not follow for the measured forward spread. That spread is \(spr_t^{KB}=E_t r_{t+1}^k-E_t r_{t+1}^b\). Raising Q at t also raises next period's acquisition price; holding the next payoff fixed would lower \(r_{t+1}^b\). Separate the realized-return test from the conditional statement that an increase in \(E_t r_{t+1}^b\), holding the expected capital return fixed, lowers the forward spread. State the price-path/expectations dependence rather than transferring the realized sign.

The same dependency occurs in frozen `part_iv_candidate_and_evidence_route.tex` lines 366–386: the prose introduces \(\Delta r_t^b\), the displayed receivers use \(E_t\Delta r_{t+1}^b\), and the final diagnostic asks all receivers to inherit the current-price perturbation's movement. Its displayed receiver equations are correctly dated. Repair the lead-in and diagnostic prose together with the chapter so the cited explanation does not reintroduce the ambiguity. This finding was sent to the author early; no manuscript was edited by this reviewer.

**P1 — typography polish, physical p364.** The `\code` macro visibly prints backslashes in `mvn\_logpdf` and `exp\_date`. Supply literal underscores to the detokenizing macro so these are accurate usable identifiers.

**P2 — table wording and spacing polish, physical pp348 and 363.** Both summary tables are readable, stay within the text block, and preserve complete rows. Fully justified narrow cells produce conspicuous spacing and hyphenation. Ragged-right cells would improve scanning. On p363, change the column heading “Observed problem” to include open checks, since the derived-parameter row explicitly says “may” and its body calls the mismatch suspected rather than proven.

**P3 — bounded factual completeness, physical p369.** “Eight flags for an intermediate path” is true but incompletely describes the saved D140 results. The no-monetary-shock-after-2007Q4 and no-CBL paths each have eight flagged draws out of 2,000. Name both; do not imply that the 74-event B16 findings transfer to them.

**P4 — useful local-runtime detail, physical p364.** The cited D38 result additionally records that `prep_estim(..., use_prior_transform=True)` forwarded an unsupported keyword to TEnKF and that a fresh-load retry without the keyword succeeded. A short sentence would make the D38 reference more useful. Preserve D38's explicit caveat: this compatibility success does not prove omission of that argument irrelevant for posterior replication.

**P5 — optional exposition polish.** The question/diagram scaffolding is frequent, and several diagrams restate surrounding prose without adding a discriminating case. This does not block the six answers. No diagram removal is required by this review. The wage remedy on p357 gives a correct general MRS definition but leaves its source-specific habit expression to an earlier chapter; a short source C.57 expansion would improve local usability if kept faithful to the frozen derivation.

## Rendering and separate ledgers

All 28 inspected pages were legible at the supplied normal resolution. The C.75, C.77 and C.79 replacement equations, the transformed-density/Hessian displays, and the two new tables show no clipping or equation-number collision. The split of C.75 between pp351–352 preserves the setup and replacement; the Chapter 19 summary table begins cleanly on p363. Page 371 has substantial whitespace after the timing conclusion, but it ends the chapter rather than leaving a broken table. Part openings on 346/372 and boundary prose on 347/373 remain navigable.

The final v12 LaTeX `.log` contains underfull boxes, including the new tables, but no matching undefined-reference/citation or overfull warning. The aggregate `console.log` includes first-pass undefined references; these are not the final-build state. No build was rerun by the reviewer.

| Ledger | Decision | Remaining action or limit |
| --- | --- | --- |
| Reader comprehension | All six frozen questions have concrete manuscript answers. | Clarify B1 so the usable repair does not carry a wrong spread implication. Human-reader acceptance remains pending. |
| Mathematical integrity | C.75/C.77/C.79 replacements, liquidity fixed-point distinction, unit conversion, density transform, and Hessian chain rule checked. | B1 blocks the bounded v12 mathematical pass. No new economic run or inference validation occurred. |
| Source fidelity | Correctly separates printed discrepancies, historical YAML, local loaders, matched-point accounting, and unresolved reconstruction. | P3/P4 improve exact historical reporting. No unique corrected BGS system is certified. |
| Typography/rendering | Complete ordered inspection of physical 346–373; tables and new equations usable. | Fix literal backslashes and consider table alignment. No whole-book typography verdict. |

## Exact inputs and hashes

Paths below are relative to `docs/AIpostdoc/finalBGS/release_2026_10_21/` unless stated otherwise. Hashes were computed during review, not copied from the request.

| Input | SHA256 |
| --- | --- |
| `build_evidence/integrated_v12/bgs_release_candidate_2026_10_21.pdf` | `03417932500b8760747ec0bb8cfcf02803c6b9ac2c047be0ce5adc75034aa812` |
| v12 `source/paper_appendix_mathematical_issues_reader_chapter.tex` | `6bce0066bcd374cefbe58e8640e45a2bc03907fefa223accad91ce12f86cfe0b` |
| v12 `source/bgs_mathematical_economic_teaching_reconstruction.tex` | `b8bb4f7f411c591028fb5a9e8d93fbd56d97cd53496466170c7b73b06d737567` |
| v12 active Chapter 19 block, text strictly between newline marker lines | `eaeef09e7e141756cdd8d55aa5d0b25d0fcef8154351e998db979d09f6b82bff` |
| v12 `source/bgs_forensic_opening_repaired_main.tex` | `2a040e9e5f3ec93fd853d8e2e633dc8ad206f251777ea301f8c872f140d91c20` |
| v12 `source/part_iv_candidate_and_evidence_route.tex` | `60a2093dc1e078e8744294e944edf8624be0c4bea26c693e49acd76c4102247e` |
| v12 `source/chapter_7_source_led_archive.tex` | `27444eb9fbea33c0989d1dbabb6400a47288b8f3ee626e8952de6d3981031f3c` |
| v12 `source/parts_v_vi_scientific_reader_route.tex` | `dc20ac123608a7a9900c0fbc4b567bcb07845c968178a2a9309e4eaeb3d5e164` |
| v12 final LaTeX log | `af3f1286f59e524910577edd517a0a40dfd2f28d97256ede72173e424b5dcf19` |
| v11 full PDF | `dfd10087ef7dd7aced5763678ce002520173c16f9dd19a08a944975b7e0a8ce5` |
| v11 Chapter 18 source | `513fff5daae3b4dfbba7a9ffc573dff956b7fbc276595ffd154a5c008cab9c31` |
| v11 full reconstruction source | `f13e106b0a09e80f8a35b84343e6d547046f0b0034089552f1c7236389a5cc51` |
| v11 active Chapter 19 block | `b555cd108a2dbc30d23045b06be43d320b7f24216c60cc57b2113de4f25f409b` |

For the rendered inputs `revisions/chapters_18_19_2026_10_22/rendered_v12/page_N.png`, N=346 through 373, the SHA256 of the ordered UTF-8 manifest formed as `N + space + sha256(file) + newline` is `25f65b2323a5ade3576eb982c91ee3293e14936b22b3e2c4bde51ea38552233f`. They were inspected individually in the batches recorded above.

External-to-release durable witnesses are under `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/`:

| Witness | SHA256 |
| --- | --- |
| `03_code_and_replication_sources/bgs_rnk_exo.yaml` | `23219ecb3171a812bd38d0430184cc10ed44dec357153e9dce13bbc2cfa8f9d7` |
| `08_foundation_model/bgs_d266_published_results_graph_table_replication_dossier_2026_06_30/extracted_official_text/res_appendix_published_text.txt` | `cb44c20a583fd115b79667cc273c7ecd07c33929b26f6013b52c9ec06b6ea593` |
| D140 `run/d140_counterfactual_author_path_preflight.py` | `03f0d48a0d8a359cd3f6304fbb91b233bc9b830996aa6d4da09eef84857affc4` |
| D140 `run/counterfactual_preflight_result.json` | `34f0e6b79440d175551d19067f143e3c450c5d5ef60a632aef81bfbbe8e4440e` |
| D275 `d275_reconciliation_record.md` | `c1f6b47485b1381fdede72b09121378172b84633f68af035cedfe6f0a3786ae4` |
| D38 `d38_result.md` | `ccb8ae3f6de8ac5b2de16b03f6a4b815c661afa7c8a2afd1a8093a027459b61e` |

No whole-paper technical read, exhaustive historical-result reproduction, new Monte Carlo evidence, or whole-document acceptance is claimed. The next review is the single authorized focused follow-up on B1 and the actual accompanying source/PDF delta, including the cited Boundary Four and any source-specific wage expansion.
