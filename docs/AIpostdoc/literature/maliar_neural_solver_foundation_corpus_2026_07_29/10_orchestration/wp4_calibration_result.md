# WP4 Fixed-Baseline Calibration Result

Date: 2026-07-29

Status: `PASSED_ENGINEERING_CALIBRATION_SCIENTIFIC_PROMOTION_BLOCKED`

## Research Question

Can the repaired fixed-parameter solver train reproducibly for 1,000 epochs on
each explicitly named residual target while preserving finite fresh residual
diagnostics, one compiled graph, and checkpoint reload parity?

## Run Manifest

| Field | Value |
| --- | --- |
| Source commit | `66a2bdfa75e4ed563817d4fc9802cd9448b8788e` |
| Execution source | Commit-pinned archive at `/tmp/dsge_hmc-maliar-baseline`; dirty shared tree not edited |
| Environment | `/home/chakwong/miniconda3/envs/tfgpu/bin/python`, TensorFlow `2.20.0-dev0+selfbuilt` |
| Device | CPU-only; `CUDA_VISIBLE_DEVICES=-1` set before TensorFlow import |
| Graph | XLA enabled; explicit fixed `[64,2]` signatures; one concrete function per run |
| Seeds | `20260729`, `20260730`, `20260731`; TensorFlow and sampling seeds set |
| Budget | 1,000 epochs, batch 64, tanh `(32,32)`, Adam `1e-3` |
| Fresh diagnostics | 32 states, 1,024 independent draws per stream and target |
| Reload | Direct variable assignment into a fresh same-architecture module; max policy difference `0` |
| Source hash | `e1e4c2117c6de2c7193789c9a9e0cd2d8b2a05251b3f16e2251eff7db4447439` |
| Plans | `docs/plans/maliar_neural_solver_research_autonomy_program_2026_07_29.md`; `docs/plans/maliar_fixed_parameter_baseline_experiment_2026_07_29.md` |

The JSON artifacts record commands, compiled-library hashes, per-seed values,
fresh target residuals, canonical cross-target residuals, graph counts, and
runtime.

## Results

| Target | Final loss, seed 729 | Final loss, seed 730 | Final loss, seed 731 | Descriptive mean (SD) | Hard engineering screen |
| --- | ---: | ---: | ---: | ---: | --- |
| `canonical_small_nk_target` | 5.271e-5 | 9.081e-4 | 1.527e-3 | 8.292e-4 (7.402e-4) | clear |
| `neural_aio_target` | 5.854e-4 | 2.311e-4 | 5.769e-4 | 4.645e-4 (2.021e-4) | clear |

Every arm had finite losses and held-out policy values, one concrete graph,
zero reload-policy discrepancy, and finite fresh AiO/nested estimates on its
declared target and on the canonical cross-target screen.

The fresh residual screen is diagnostic rather than a promotion gate. With
1,024 draws per stream, the AiO-minus-nested differences remain noisy and were
not equipped with the family-wise MCSE test used in the earlier dedicated AiO
equivalence experiment. Some AiO estimates are negative, which is possible for
an unbiased cross-product estimator at finite Monte Carlo size even though the
population squared-mean target is nonnegative.

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| Accept both branches as engineering-viable calibration arms | Three finite seeds, one graph, reload parity, finite fresh diagnostics | Engineering vetoes clear | Training and fresh residual variation remain large | Build a dedicated target-accuracy evaluator with MCSE and an independent canonical reference | No economic solution accuracy |
| Do not rank target branches | The neural-AiO mean final loss is descriptively lower, but the targets differ and no uncertainty comparison was predeclared | Ranking veto active | Different mathematical objects and only three seeds | Report each target separately | No superiority claim |
| Keep WP5 family selection closed | Literature campaigns are provider-blocked; no competitor was technically inspected | Source-closure veto active | Missing neural competitor and downstream source | Resume technical source closure when access is available | No literature-supported improvement family |

## Inference Status

| Evidence class | Status |
| --- | --- |
| Hard veto screen | Clear for engineering finiteness, graph count, reload parity, and diagnostic finiteness |
| Statistically supported ranking | None |
| Descriptive-only differences | Per-seed/final losses, held-out policy maxima, and fresh residual estimates |
| Default readiness | Not evaluated; blocked |
| Next evidence needed | MCSE-calibrated target accuracy, independent canonical reference agreement, technically inspected competitor/source closure, then downstream likelihood/posterior recovery |

## Negative-Result Discipline

No candidate failed scientifically in this rung. The observed variation is a
tuning/budget and evidence-precision question, not evidence against neural
residual learning. Conversely, a finite pass does not establish convergence or
economic correctness.

## Post-Run Red Team

The strongest alternative explanation is that the network simply overfits the
fixed LHS state grid while appearing finite on a small Gaussian held-out set.
A redrawn-state control and a wider state-domain accuracy map would distinguish
that from genuine target accuracy. The result would also be overturned by a
family-wise MCSE audit showing the fresh estimator paths disagree, or by an
independent canonical solution showing materially wrong policy/residuals.

## Non-Claims

- no method or target superiority;
- no canonical global accuracy or convergence theorem;
- no parameter-derivative, filter, likelihood, posterior, or HMC validity;
- no default, publication, or AI Junior PI product-readiness claim.
