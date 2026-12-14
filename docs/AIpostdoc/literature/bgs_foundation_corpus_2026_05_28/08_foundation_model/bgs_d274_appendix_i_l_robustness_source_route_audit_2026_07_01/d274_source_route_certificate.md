# D274 Appendix I--L Source-Route Certificate

Date: 2026-07-01

## Certificate

The Appendix I--L robustness/model-extension lane is not reproducible from the
baseline author sampler alone. The correct classification is
`SOURCE_ROUTE_BLOCKED_FOR_I_L_SAME_OBJECT_REPLICATION`.

This is a source-route blocker, not evidence that the published appendix is
wrong. It means the available public/captured artifacts do not include the
same model variants, sample-window variants, posterior objects, and plotting
routes required to regenerate those appendix objects.

## Source Evidence

Official appendix anchors:

- Appendix I starts at official appendix line 1268 and reports Tables I.2--I.3
  and Figures I.9--I.10.
- Appendix J starts at official appendix line 1473 and reports Tables J.4--J.5
  and Figures J.11--J.12.
- Appendix K starts at official appendix line 1633 and reports Tables K.6--K.7
  and Figures K.13--K.15.
- Appendix L starts at official appendix line 1790 and reports Table L.8 plus
  Figures L.16--L.17 after adding borrowing households and private-loan bank
  assets.

Author-code/public package evidence:

- Live public `qe_bgs/code` listing captured in
  `public_source_snapshots/github_qe_bgs_code_listing_2026_07_01.json`.
  It lists only `bgs_rnk_exo.yaml`, `counterfactuals.py`, `estimation.py`,
  `estimation_current_pydsge.py`, `estimation_summary.py`, `fed_bs_data.py`,
  `irfs1.py`, `irfs2.py`, and `shock_decomposition.py`.
- The live GitHub contents API for `qe_bgs/output` returned a 404 response,
  consistent with no tracked public output directory in GitHub. The readme
  separately lists only external baseline files `bgs_final0_meta.npz`,
  `bgs_final0_res.npz`, and `bgs_final0_sampler.h5`.
- Captured author witnesses under D140 contain the same baseline code family
  and baseline YAML; no same-object I--L script or sampler was captured.

YAML/model evidence:

- The baseline YAML includes endogenous-QE rule terms on lines 140--141, but
  the parameter block sets `phi_qeb = 0` and `phi_qek = 0` on lines 262--263.
  Therefore the baseline sampler is the exogenous-QE benchmark, not Appendix I
  endogenous-QE estimation.
- The baseline estimation script loads data from `1998Q1` and estimates the
  benchmark observable set. This is not Appendix J's pre-crisis sample or
  Appendix K's extended sample.
- Appendix L adds a different household and banking structure. No captured
  public YAML/model implements that borrowing-household extension.

Local-work evidence:

- D35/D48 demonstrate that a package-local activated-QE diagnostic can expose
  the Appendix-I feedback direction when `phi_qeb` and `phi_qek` are set to
  nonzero diagnostic values. Those diagnostics are explicitly non-benchmark,
  non-posterior, and not Appendix I published-object replication.
- D131 records that Appendix J's no-CBL/removed-observable pre-crisis branch is
  source-backed as a robustness target. It does not provide the same
  pre-crisis sampler or published IRF route.
- D272/D273 demonstrate that baseline historical-decomposition and expected
  duration machinery can run in bounded form. They do not provide
  same-variant I--L posterior objects.

## Decision

The final scientific replication ledger should state that Appendix I--L is
resolved as a precise source-route blocker:

1. Appendix I requires an endogenous-QE model variant and posterior/output
   objects that are not in the captured/public package.
2. Appendix J requires a pre-crisis data window, removed balance-sheet shocks
   and observables, fixed QE-root treatment, and its own posterior objects.
3. Appendix K requires an extended-sample estimation and its own posterior
   and counterfactual objects.
4. Appendix L requires a different borrowing-household model and its own
   posterior/counterfactual route.

No I--L object should be regenerated or compared using the baseline sampler
as if it were the same object.

## Nonclaims

D274 does not claim that Appendix I--L is false, unreproducible in principle,
or absent from private author materials. It claims only that the currently
available public/captured route is insufficient for same-object replication.

## Next Work If I--L Becomes Mandatory

The next source-backed step is not more baseline plotting. It is to create
separate package-local variants:

1. an endogenous-QE variant for Appendix I, beginning with a parse/setup/mode
   audit;
2. a pre-crisis no-QE-observable/no-CBL variant for Appendix J;
3. an extended-sample variant for Appendix K;
4. a source-led borrowing-household model package for Appendix L.

Each variant needs its own data window, observable contract, prior/parameter
contract, posterior protocol, OBC/counterfactual contract, and figure/table
comparison standard.
 
