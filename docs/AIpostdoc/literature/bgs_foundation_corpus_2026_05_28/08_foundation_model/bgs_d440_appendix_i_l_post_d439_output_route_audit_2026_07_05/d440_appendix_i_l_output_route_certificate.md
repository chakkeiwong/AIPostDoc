# D440 Appendix I--L Output-Route Certificate

Date: 2026-07-05 HKT

Verdict: `APPENDIX_I_L_SAME_OBJECT_OUTPUT_ROUTE_NOT_FOUND_AFTER_D439`

## Question

After D439 sharpened Appendix J, did any already captured public author output,
public script, YAML, recovered code, or package-local output contain a
same-object posterior, draw, table, or figure route for Appendices I--L?

## What Was Inspected

The audit inspected the official Appendix I--L targets, the D274/D292 route
matrices, the captured author baseline outputs, and the public replication
scripts/YAML captured in the durable corpus.

Captured author outputs inspected:

- `bgs_final0_meta.npz`
- `bgs_final0_res.npz`
- `bgs_final0_sampler.h5`

Their exposed keys are baseline-style keys such as `yaml_raw`, `model_dump`,
`data`, `obs`, `prior_names`, `pars`, `resid`, and `mcmc/chain`. The key names
do not identify separate endogenous-QE, pre-crisis, extended-sample, or
borrowing-household appendix variants.

Captured public scripts inspected:

- baseline estimation script using `bgs_rnk_exo.yaml` and start `1998Q1`;
- baseline counterfactual, IRF, and shock-decomposition scripts using
  `bgs_final0_*`;
- a generic estimation template with placeholder paths and `end='2019Q4'`;
- the captured baseline `bgs_rnk_exo.yaml`.

The generic template is Appendix-K-adjacent because of the 2019Q4 end date,
but it does not name or supply a same-object Appendix K posterior/output file,
model route, or extraction route.

## Lane Verdicts

| Lane | Same-object target | D440 route status |
| --- | --- | --- |
| Appendix I | Tables I.2--I.3 and Figures I.9--I.10 from the endogenous-QE model | No same-variant posterior/draw/output route found. |
| Appendix J | Tables J.4--J.5 and Figures J.11--J.12 from the pre-crisis no-balance-sheet-observable model | No same-endpoint posterior/draw/output route found. D439 remains a local covariance-frontier diagnostic, not a posterior route. |
| Appendix K | Tables K.6--K.7 and Figures K.13--K.15 from the extended-sample benchmark model | No same-object extended-sample posterior/draw/output route found. The generic 2019Q4 estimation template is not sufficient. |
| Appendix L | Table L.8 and Figures L.16--L.17 from the borrowing-household model | No borrowing-household posterior/draw/output route found. |

## Nonclaims

This certificate does not prove that private author artifacts do not exist. It
does not prove the published Appendix I--L results are false. It only states
that the public/package-local evidence currently available here does not supply
the same-object posterior/output routes required for Appendix I--L replication.

## Preserved Artifacts

- `run/d440_appendix_i_l_output_route_inventory.tsv`
- `run/d440_captured_output_key_inventory.json`
- `docs/plans/bgs_d440_appendix_i_l_post_d439_output_route_audit_plan_2026_07_05.md`
