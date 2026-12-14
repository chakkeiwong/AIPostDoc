# D81 Run Manifest

Date: 2026-06-23

Purpose: preserve the commands and artifacts used to clear or narrow blockers
2-6 before any decision between `lambda_CBL=0` and `lambda_CBL=0.149`.

| field | value |
| --- | --- |
| git commit | `91d1bdc4a8289fe93caf7c66d44e01d5812d04c9` |
| plan | `docs/plans/bgs_d81_pre_model_choice_blocker_clearance_plan_2026_06_23.md` |
| package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d81_pre_model_choice_blocker_clearance_2026_06_23/` |
| Python | `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`, Python 3.11.15 |
| CPU/GPU | not material; no GPU computation used |
| data version | inherited BGS/D75-D/D76/D77 package-local data and modes |
| random seeds | no new stochastic posterior run in D81 |
| posterior/MCMC | not run beyond existing D77 MH200 smoke inspection |
| source YAML/data/model edits | none |

## Commands

```text
python3 run/d81_blocker_clearance_audit.py
python3 run/d81_clean_profile_replay_probe.py
```

The second command generated a package-local clean replay probe at
`local_inputs/d81p0149_clean.mod` and invoked the Dynare parser/runtime on that
copy. It did not edit source YAML, source data, or source model files.

## Primary Outputs

| artifact | role |
| --- | --- |
| `run/d81_artifact_manifest.tsv` | hashes of inherited D75-D/D76/D77/D80 artifacts |
| `run/d81_eight_fixed_row_audit.tsv` | provenance and risk audit for eight non-`lamb_cbl` fixed/deferred rows |
| `run/d81_objective_residual_certificate.tsv` | compact D76 objective-residual certificate |
| `run/d81_posterior_chain_smoke.tsv` | parser for existing D77 MH200 chain; mechanics only |
| `run/d81_profile_replay_quarantine.tsv` | D80 profile replay quarantine record |
| `run/d81_clean_profile_replay_probe.tsv` | one-point clean replay probe showing `-11` persists |
| `run/d81_shock_counterfactual_readiness_gate.tsv` | future shock/counterfactual prerequisites |

## Nonclaims

```text
No decision between lambda_CBL=0 and lambda_CBL=0.149.
No posterior convergence or posterior validity.
No shock/counterfactual runtime or readiness.
No full 54-row BGS model.
No final BGS truth or QE/CBL headline replication.
```
