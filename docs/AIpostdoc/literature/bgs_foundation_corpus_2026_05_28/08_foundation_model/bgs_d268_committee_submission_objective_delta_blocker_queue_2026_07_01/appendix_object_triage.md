# D268 Official Appendix Object Triage

Date: 2026-07-01

Source:

```text
docs/A Structural Investigation of Quantitative Easing RES Appendix Boehl(24).pdf
```

The official appendix has 60 pages. This triage records the appendix objects
that matter for a committee-submission replication dossier beyond Appendix C's
equation reconstruction. It is not a regeneration pass. It is a row-level map
of what must be regenerated, what inputs are needed, and what can or cannot be
claimed now.

## Method And Data Appendices

1. Appendix A, Data.
   Role: defines the data construction used by the estimation and figures.
   Current status: not independently reconstructed from raw sources. The
   current work uses captured estimation-data witnesses and author-output
   objects.
   Required next evidence: raw data script audit, data vintage record, FRED and
   manually downloaded source provenance, and a comparison to
   `BGS_est_data.csv`.
   Nonclaim: current report cannot claim raw-data replication.

2. Appendix B, Likelihood tempering.
   Role: describes likelihood tempering used for inference.
   Current status: not independently reproduced as an estimation procedure.
   Required next evidence: code-path audit for tempering schedule, sampler
   settings, likelihood calls, and relationship to stored posterior objects.
   Nonclaim: current report cannot claim full estimation-method replication.

3. Appendix M, AR(2) peak-response calculation.
   Role: normalizes QE shock sizes in IRFs by matching peak responses of AR(2)
   purchase processes.
   Current status: used conceptually by the figure replay discussion, but not
   independently audited as a reusable normalization module.
   Required next evidence: derive Appendix M formula, map it to `irfs1.py` and
   `irfs2.py`, and test the shock-scaling calculation against generated IRFs.
   Nonclaim: current IRF figures are author-path diagnostics, not independently
   validated shock-normalization results.

## Benchmark Estimation Objects

4. Table D.1, exogenous shock-process parameters.
   Role: completes the baseline posterior parameter table beyond main-paper
   Tables 1--2.
   Current status: D270 continuation compares the printed RES Appendix D.1
   rows with the exact sampler-backed `mcmc_summary()` output and matches all
   19 rows at three decimals.
   Required next evidence: none for the narrow printed-table comparison;
   retain exact-summary and HDF provenance.
   Nonclaim: this does not validate OBC effect sizes, remaining appendix
   figures, or independent estimation from raw data.

5. Figures E.1--E.3, additional benchmark IRFs.
   Role: central bank liquidity, government bond purchases, and conventional
   monetary policy IRFs for the benchmark model.
   Current status: not regenerated in D266/D267; main-paper Figures 4--5 only.
   Required next evidence: identify author script path, run public-output
   author path or exact sampler-backed path, and compare with official
   rendered appendix figures.
   Nonclaim: current report cannot claim appendix IRF replication.

6. Figures F.4--F.5, historical shock decompositions.
   Role: explains macroeconomic context and shock contributions.
   Current status: not regenerated.
   Required next evidence: smoothed-state and shock-decomposition source
   objects, author script path, plotted decomposition comparison.
   Nonclaim: current counterfactual replay does not validate historical
   decomposition figures.

7. Figure G.6, model-implied expected ZLB durations.
   Role: supports the paper's lower-bound duration interpretation.
   Current status: not regenerated; separate local OBC diagnostics show the
   official counterfactual masks remain structurally unresolved.
   Required next evidence: map expected-duration calculation, identify stored
   state/draw inputs, regenerate distribution panels, compare to rendered
   figure, and connect to OBC validation ledger.
   Nonclaim: current report cannot claim ZLB-duration figure replication.

8. Figures H.7--H.8, comparison of QE and interest-rate policy.
   Role: compares QE shocks to conventional monetary policy shocks.
   Current status: not regenerated.
   Required next evidence: author-path IRF scripts and shock-size contract;
   rendered comparison.
   Nonclaim: current main-paper replay does not validate these policy-comparison
   figures.

## Endogenous-QE Extension Objects

9. Tables I.2--I.3, endogenous-QE parameter estimates.
   Role: posterior estimates for the endogenous-QE robustness model.
   Current status: not regenerated or compared.
   Required next evidence: model variant identification, posterior result
   object, exact or stored-draw table comparison.
   Nonclaim: current report cannot claim endogenous-QE posterior replication.

10. Figure I.9, endogenous-QE counterfactual simulations.
    Role: robustness of main counterfactuals when QE follows endogenous rules.
    Current status: not regenerated.
    Required next evidence: variant model files, counterfactual masks/rules,
    generated graph, rendered comparison, OBC/approximation status.
    Nonclaim: current main-paper counterfactual replay does not validate this
    robustness exercise.

11. Figure I.10, historical decomposition of endogenous asset purchases.
    Role: explains government-bond and private-security purchases under the
    endogenous-QE rule model.
    Current status: not regenerated.
    Required next evidence: historical-decomposition code and variant-specific
    stored states/draws.
    Nonclaim: no endogenous-QE decomposition replication.

## Sample-Robustness Objects

12. Figures J.11--J.12, pre-crisis-sample QE IRFs.
    Role: shows private-security and government-bond purchase IRFs when the
    model is estimated only through 2008:II.
    Current status: not regenerated.
    Required next evidence: pre-crisis result objects, author IRF path, rendered
    comparison.
    Nonclaim: current report cannot claim pre-crisis-sample IRF replication.

13. Tables J.4--J.5, pre-crisis-sample parameter estimates.
    Role: posterior estimates for the pre-crisis sample.
    Current status: not regenerated or compared.
    Required next evidence: pre-crisis sampler/result object and table
    comparison.
    Nonclaim: no pre-crisis posterior-table replication.

14. Tables K.6--K.7, extended-sample parameter estimates.
    Role: posterior estimates for the 1983:I--2019:IV sample.
    Current status: not regenerated or compared.
    Required next evidence: extended-sample result objects and exact or
    stored-draw table comparison.
    Nonclaim: no extended-sample posterior-table replication.

15. Figure K.13, extended-sample counterfactual simulations.
    Role: robustness of the main QE counterfactuals in the extended sample.
    Current status: not regenerated.
    Required next evidence: extended-sample model/result objects, policy masks,
    graph generation, rendered comparison, OBC/approximation status.
    Nonclaim: current main-sample counterfactual replay does not validate this
    robustness result.

16. Figures K.14--K.15, extended-sample QE IRFs.
    Role: private-security and government-bond purchase IRFs under the extended
    sample.
    Current status: not regenerated.
    Required next evidence: extended-sample IRF source path and rendered
    comparison.
    Nonclaim: no extended-sample IRF replication.

## Borrowing-Household Extension Objects

17. Appendix L.1--L.2, borrowing/lending household model and parameters.
    Role: defines the model extension with borrowing households.
    Current status: not reconstructed in the current BGS derivation chapters.
    Required next evidence: source-led derivation of the borrowing-household
    extension, notation mapping, and code alignment.
    Nonclaim: current report cannot claim borrowing-household model
    reconstruction.

18. Table L.8, posterior estimates for the borrowing-household model.
    Role: parameter estimates for the borrowing/lending household extension.
    Current status: not regenerated or compared.
    Required next evidence: extension result objects and table comparison.
    Nonclaim: no borrowing-household posterior replication.

19. Figures L.16--L.17, borrowing-household counterfactual simulations.
    Role: QE counterfactuals under the borrowing-household model.
    Current status: not regenerated.
    Required next evidence: extension model, posterior objects, masks/rules,
    graph generation, rendered comparison, and OBC/approximation status.
    Nonclaim: no borrowing-household counterfactual replication.

## Convergence Objects

20. Figures N.18--N.24, traceplots of 200 DE-MCMC chains.
    Role: convergence diagnostics for the benchmark estimation.
    Current status: D270 captured the author-listed sampler, hashes it, and
    generated seven sampler-backed N.18--N.24 trace dossiers from the captured
    HDF backend. The HDF chain is `4500 x 199 x 54`, while the appendix text
    describes 5,000 total samples and 200 chains.
    Required next evidence: exact published-layout/pixel comparison only if
    the claim is upgraded beyond sampler-backed dossier; otherwise retain the
    HDF-structure caution and diagnostic nonclaims.
    Nonclaim: current report cannot claim pixel-identical traceplot
    reproduction, the missing 200th chain, or convergence certification under
    all diagnostics.

## Triage Decision

The appendix replication blocker is now concrete rather than vague. A
committee-submission package would need at least three additional appendix
lanes:

1. Baseline posterior and convergence lane:
   Table D.1 is matched at three decimals and Figures N.18--N.24 have
   sampler-backed trace dossiers with explicit structure/convergence cautions.

2. Benchmark mechanism lane:
   Figures E.1--E.3, F.4--F.5, G.6, H.7--H.8, and Appendix M's shock-scaling
   formula.

3. Robustness/model-extension lane:
   Tables/Figures I, J, K, and L, including source-led model-extension
   derivations where the object changes the model rather than merely the plot.

Until those lanes are executed, the report may claim partial main-paper
published-object replay and comparison plus a narrowed baseline
posterior/convergence appendix lane. It may not claim full published-paper and
appendix replication.
