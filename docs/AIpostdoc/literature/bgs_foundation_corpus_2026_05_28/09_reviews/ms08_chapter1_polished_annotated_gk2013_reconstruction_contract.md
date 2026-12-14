# MS08 Chapter 1 Polished Annotated GK2013 Reconstruction Contract

Date: 2026-06-03

Micro-step:

```text
MS08_CHAPTER1_POLISHED_ANNOTATED_GK2013_RECONSTRUCTION
```

Target artifact:

```text
docs/AIpostdoc/thesis_snapshots/thesis_snapshot_08/thesis_snapshot_08.tex
```

Review target:

```text
chapter1_polished_annotated_gk2013_reconstruction_review
```

## Objective

Revise the existing Snapshot 08 Chapter 1 so it becomes a reader-facing polished annotated
reconstruction of GK2013's two-asset LSAP model, derived from the accepted MS00D2 study-copy layer.
This step must improve the existing TeX body; it must not create a new snapshot or claim thesis
progress before render/delta review.

## Required Inputs

| input | status | role |
| --- | --- | --- |
| `09_reviews/ms00d2_canonical_model_study_copy_close.md` | `ACCEPTED_MS00D2_LEARNER_SUBSTRATE_ONLY` | authorizes study-copy-to-Chapter-1 rewrite |
| `08_foundation_model/canonical_study_copy/canonical_equation_sequence.md` | accepted by MS00D2 | GK2013 order and source locations |
| `08_foundation_model/canonical_study_copy/canonical_notation_map.md` | accepted by MS00D2 | notation defaults and ambiguity controls |
| `08_foundation_model/canonical_study_copy/annotated_source_equations.md` | accepted by MS00D2 | hard-point annotations |
| `08_foundation_model/canonical_study_copy/learner_reconstruction_notes.md` | accepted by MS00D2 | reader-facing writing plan |
| `08_foundation_model/model_reconstruction.md` | accepted by MS07 | mechanism reconstruction |

## Output Contract

The revised Chapter 1 must:

- preserve GK2013 equation order and notation by default;
- add a canonical household primitive/budget/labor/SDF setup before spreads;
- introduce private-security and long-bond returns before the bank balance sheet;
- expand bank net-worth timing and banker franchise value;
- explain the incentive constraint as a depositor participation constraint;
- explain why the bank SDF differs from the household SDF;
- explain the `\lambda_t/(1+\lambda_t)` spread terms without pretending to fully rederive the
  Lagrangian if the derivation is only sketched;
- state binding/slack cases for the adjusted leverage restriction;
- show the substitution behind the QE purchase-effect inequality;
- explain household arbitrage limits and the `\kappa` limiting cases;
- add enough DSGE closure equations to show transmission to investment, prices, policy, and
  resource allocation;
- bridge to BGS only after the GK2013 foundation is clear;
- keep raw audit metadata, code tables, typo logs, and sidecar IDs out of reader-facing prose.

## Fake-Progress Modes

| mode | veto |
| --- | --- |
| study-copy artifacts substituted for Chapter 1 prose | REJECT |
| generic DSGE primer not controlled by GK2013 | REJECT |
| only old Chapter 1 lightly touched | REJECT |
| raw audit metadata in main prose | REJECT |
| BGS extension displaces GK2013 foundation | REJECT |
| no visible source citations around displayed equations | REJECT |
| no rendered/PDF/text delta inspected | REJECT_FOR_PROGRESS_CLAIM |
| static BGS code treated as executable validation | REJECT |
| prose copied verbatim from GK2013 | REJECT |

## Non-Claims

This step may certify only the local reader-facing Chapter 1 reconstruction if review accepts.
It does not certify:

```text
thesis_progress
Snapshot_08_final
executable_validation_passed
BGS_empirical_replication_started
posterior_likelihood_MCMC_HMC_authorized
AI_PostDoc_product_capability
```
