# D86 Phase Close Record

Date: 2026-06-24

## Verdict

```text
D86_H2_H3_POSTERIOR_PREFLIGHT_FINITE_BUT_CONVERGENCE_BLOCKED
D86F_FINAL_LENGTH_FINITE_BUT_BROAD_RHAT_BLOCKED
D86G_FINAL_OFFENDERS_EXTRACTED_POSTERIOR_READINESS_BLOCKED
```

D86 reached a resolved blocked state for the H2/H3 paper-zero posterior
protocol preflight. It did not reach posterior/model-choice readiness.

This is a phase close only. It is not overall BGS project completion.

## What Changed

D85 repaired the H2/H3 replay artifact blocker with the documented
`lyapunov_db` backend. D86 carried that repair into a reviewed H2/H3
posterior-protocol preflight and showed that both paper-zero variants can run
fresh finite two-block Dynare MH diagnostics.

The runtime barrier is now gone for this restricted H2/H3 family. The live
blocker is convergence: split R-hat remains far above the declared readiness
gate after bounded tuning and length-discrimination diagnostics.

No installed Dynare source, source YAML, source data, or source model file was
edited.

## Main Evidence

| node | result |
| --- | --- |
| D86 base preflight | fresh replay and two-block MH400 artifacts for H2/H3 under `lyapunov_db`; finite chains; split R-hat failed badly |
| D86B proposal-scale ladder | `mh_jscale=0.15`, `0.25`, and `0.40` all finite; best common scale was `0.15`, but readiness failed |
| D86C longer chain | MH1200 at `mh_jscale=0.15` materially improved R-hat but still failed: H2 max `2.2636`, H3 max `1.9676` |
| D86D chain geometry audit | read-only audit found acceptance around `0.42-0.48`, positive proposal covariance, and material D86B-to-D86C improvement |
| D86E tail R-hat audit | dropping 25/50/75 percent of each chain made R-hat worse; the block is not just startup/burn-in accounting |
| D86F final length discrimination | MH4000 finite for both candidates but broad R-hat failure persisted: H2 max `1.8773`, H3 max `1.8769` |
| D86G final offender extraction | parameter-level blockers extracted for the close record |

## Current Best Artifacts

| role | path |
| --- | --- |
| D86 plan | `docs/plans/bgs_d86_h2_h3_posterior_protocol_preflight_plan_2026_06_24.md` |
| D86 package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d86_h2_h3_posterior_protocol_preflight_2026_06_24/` |
| D86 base runner | `run/d86_h2_h3_posterior_preflight.py` |
| D86B proposal-scale runner | `run/d86b_proposal_scale_ladder.py` |
| D86C longer-chain runner | `run/d86c_longer_chain_at_best_scale.py` |
| D86D chain-geometry audit | `run/d86d_chain_geometry_audit.py` |
| D86E tail R-hat audit | `run/d86e_tail_rhat_audit.py` |
| D86F final length runner | `run/d86f_final_length_discrimination.py` |
| D86G final offender extraction | `run/d86g_final_offender_extraction.py` |
| final D86F summary | `run/d86f_final_length_discrimination_summary.tsv` |
| final D86G offender table | `run/d86g_final_offenders.tsv` |
| H2 MH4000 `.mod` | `local_inputs/d86053240f15_h2_mh4000.mod` |
| H3 MH4000 `.mod` | `local_inputs/d86053240f15_h3_mh4000.mod` |

## Final D86 Diagnostics

| candidate | finite chain gate | max split R-hat | R-hat > 1.1 | R-hat > 1.2 | acceptance range | readiness |
| --- | --- | ---: | ---: | ---: | --- | --- |
| H2: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL cashflow retained | pass | `1.8773479144548897` | `26/45` | `14/45` | `0.43275-0.44125` | fail |
| H3: `lamb_cbl=0`, `NU_CBL=0`, lagged CBL cashflow removed | pass | `1.876851259925212` | `27/45` | `16/45` | `0.41000-0.43350` | fail |

Both final chains are fresh and finite:

```text
H2 x2: 4000x45 per block, 180000/180000 finite per block; logpo2 4000/4000 finite per block.
H3 x2: 4000x45 per block, 180000/180000 finite per block; logpo2 4000/4000 finite per block.
```

## Leading Convergence Offenders

| candidate | top offenders after MH4000 |
| --- | --- |
| H2 | `rho_lk=1.877`, `theta=1.759`, `LEV=1.710`, `e_z=1.439`, `kap_tau=1.339`, `rho_r=1.333` |
| H3 | `phi_pi=1.877`, `theta=1.597`, `rho_u=1.563`, `mean_l=1.496`, `phi_y=1.467`, `e_i=1.435` |

## Interpretation

D86 demonstrates that H2 and H3 are mechanically runnable under the D85
runtime repair and can produce finite bounded MH artifacts. It also
demonstrates that the current random-walk Metropolis protocol is not
posterior-ready for H2/H3 model choice under the declared split-R-hat gate.

The stop rule now applies. The next step should not be another blind chain
lengthening rung. The next source-backed nodes are:

1. inspect proposal covariance scaling and transformed-parameter geometry for
   the persistent offender blocks;
2. investigate parameter blocking or staged sampler/proposal policy in Dynare
   or closest source models;
3. only after a reviewed sampler/proposal repair, rerun a bounded convergence
   protocol.

## Nonclaims

```text
No posterior validity.
No posterior convergence.
No model selection between H2 and H3.
No economic comparison.
No full active 54-row BGS model.
No pydsge-Dynare equivalence.
No shock extraction.
No counterfactual readiness.
No QE/CBL headline replication.
No final unique BGS truth claim.
No overall project completion claim.
```
