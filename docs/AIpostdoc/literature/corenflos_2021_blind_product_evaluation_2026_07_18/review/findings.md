# Findings

The verdict vocabulary is deliberately narrow: `correct`, `wrong relative to target`,
`unsupported`, and `not checked`. Every check below is the smallest proposed
discriminator, not a result of this no-run review.

## F-DET-BATCH-001

- finding_id: `F-DET-BATCH-001`
- severity: `high`
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/filterflow/resampling/differentiable/regularized_transport/sinkhorn.py:64-66`; paper Algorithm 2 at `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:278-291`.
- claimed target: each batch member's Sinkhorn potentials should meet the stopping threshold, subject to the common iteration cap.
- implemented/computed quantity: one `tf.while_loop` whose continuation is `reduce_all(continue_)`; any converged member can stop the entire batch loop.
- verdict: `wrong relative to target`.
- consequence: unconverged batch members can return potentials before their residual is below threshold; downstream transport and gradients are then batch-composition dependent.
- smallest discriminating check: use a two-member batch with intentionally different cost scales/convergence rates; assert every returned member's fixed-point residual is at most threshold unless `max_iter` was reached.
- nonclaim boundary: this is a source-level control-flow defect; no claim is made about its numerical frequency without execution.

## F-STATE-001

- finding_id: `F-STATE-001`
- severity: `critical`
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/filterflow/resampling/differentiable/biased.py:21-29`; public VRNN state declaration `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_public_branch_evidence/cleanup_for_submission_2f42f3d2/filterflow/models/vrnn.py:15-20`; VRNN training flag `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_public_branch_evidence/cleanup_for_submission_2f42f3d2/scripts/train_vrnn.py:709-717`.
- claimed target: transport all recurrent state variables that participate in the Markov state when `additional_variables_are_state=True`.
- implemented/computed quantity: `transported_state_variable` is computed from `state.particles`, stored in a local dictionary, and the dictionary is never passed to `attr.evolve`; the returned state therefore retains its old recurrent variables.
- verdict: `wrong relative to target`.
- consequence: VRNN particles carry a latent state and an inconsistent recurrent state after DET; subsequent recurrent likelihood/proposal evaluations do not follow the transported particle ancestry.
- smallest discriminating check: construct a state with distinct `particles` and `rnn_state`, apply DET with an all-true flag, and assert returned `rnn_state == transport_matrix @ rnn_state`.
- nonclaim boundary: the source proves the data-flow defect; this review does not infer the size or direction of any resulting VRNN metric change.

## F-GRAD-001

- finding_id: `F-GRAD-001`
- severity: high
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/filterflow/resampling/differentiable/regularized_transport/plan.py:47-83`; paper gradient-stitching discussion `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:293-300`.
- claimed target: automatic differentiation or gradient stitching should differentiate the DET forward map for the chosen loss.
- implemented/computed quantity: the custom-gradient callback clips the incoming upstream adjoint `d_transport` to [-1,1] before calling `tf.gradients`.
- verdict: `wrong relative to target`.
- consequence: for losses whose upstream adjoint has magnitude above one, the returned vector-Jacobian product is the derivative of a clipped backward rule, not the forward transport map; this is a hidden objective-dependent gradient modification.
- smallest discriminating check: compare the custom gradient and central finite differences for a scalar loss multiplied by 10; repeat with an upstream adjoint below one.
- nonclaim boundary: this does not say all training gradients are poor; it says the advertised derivative is not preserved for arbitrary upstream scales.

## F-COV-001

- finding_id: `F-COV-001`
- severity: medium
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/filterflow/resampling/differentiable/corrected.py:26-77`; Riccati tests `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/tests/resampling/differentiable/ricatti/test_solver.py:98-135`.
- claimed target: covariance-corrected DET should preserve the weighted covariance and provide a differentiable correction.
- implemented/computed quantity: a transport correction is added using a Riccati solver; tests assert covariance matching and a local gradient check for the solver.
- verdict: `correct` for the narrow tested solver target; `not checked` for end-to-end SMC use.
- consequence: the covariance path has focused source tests, but no inspected test composes it with recurrent state, batched Sinkhorn stopping, or the VRNN training objective.
- smallest discriminating check: add an end-to-end covariance-corrected SMC test that checks weighted covariance and gradients after at least two resampling times.
- nonclaim boundary: solver unit-test presence is not a theorem of global covariance preservation or VRNN correctness.

## F-DEPS-001

- finding_id: `F-DEPS-001`
- severity: high
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/requirements.txt:1-17`; `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba/tests/resampling/differentiable/optimal_transport/test_sinkhorn.py:1-6`; public branch record `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_public_branch_evidence/public_branch_access_record.md:18-24`.
- claimed target: a runnable author implementation and test environment.
- implemented/computed quantity: requirements list TensorFlow/TFP/Sonnet-era packages but does not list POT (`ot`), while tests import `ot`; the public VRNN subset is missing `jsb.pkl` and reports incomplete imports.
- verdict: `unsupported` as a runnable environment claim.
- consequence: a clean install from the retained requirements cannot be assumed to run the transport tests or VRNN experiment.
- smallest discriminating check: in a pinned clean environment, import every package named by tests and execute collection only; then verify the declared dataset paths.
- nonclaim boundary: this is not a claim that no historical/private environment exists; it is limited to the retained source bundle.

## F-ARTIFACT-001

- finding_id: `F-ARTIFACT-001`
- severity: high
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_public_branch_evidence/cleanup_for_submission_2f42f3d2/scripts/train_vrnn.py:639-681`; `/tmp/corenflos21_blind_product_eval_corpus_v1/03_code_and_replication_sources/filterflow_public_branch_evidence/public_branch_access_record.md:13-24`.
- claimed target: reproducible VRNN comparison with durable experiment artifacts.
- implemented/computed quantity: training writes local pickle losses and PNG diagnostics when run, but the retained bundle contains no generated outputs, checkpoints, seed manifest, or dataset; the public subset is explicitly incomplete.
- verdict: `unsupported` as an independently reproducible experiment package.
- consequence: reported test ELBO comparisons cannot be reconstructed or audited from this bundle alone.
- smallest discriminating check: provide data hashes, exact environment lockfile, command manifest, checkpoints, raw per-seed metrics, and test outputs, then rerun one fixed-seed comparison.
- nonclaim boundary: the paper's reported numbers remain claims made in the source; this finding does not assert they are false.

## F-THEORY-001

- finding_id: `F-THEORY-001`
- severity: high
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:430-467`; assumptions `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_supplement_layout.txt:192-208`.
- claimed target: quantitative DET consistency and error bounds for the implemented filter.
- implemented/computed quantity: theorem scope is a bootstrap proposal `q=f` with compact state, Wasserstein contraction, bounded Lipschitz weights, and a unique Lipschitz OT map; the package exposes broader proposal/model interfaces.
- verdict: `unsupported` for package-wide arbitrary-model promotion.
- consequence: API generality must not be presented as theorem coverage; non-bootstrap or noncontractive models require separate analysis.
- smallest discriminating check: state the proposal and all four assumptions for each target experiment and prove or empirically diagnose violations before applying Proposition 4.2/4.3 language.
- nonclaim boundary: the finding does not reject the paper's bootstrap theorem.

## F-ELBO-001

- finding_id: `F-ELBO-001`
- severity: high
- exact source path and line/page anchor: `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:445-455`; standard PF definition `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:179-197`.
- claimed target: finite-epsilon DPF objective is a valid evidence lower bound.
- implemented/computed quantity: the paper itself defines an epsilon-regularized expected log estimate and says DET's biased likelihood means validity as an ELBO is not guaranteed; training code maximizes the DPF log-likelihood path and labels source discussion as ELBO.
- verdict: `wrong relative to target` if called a guaranteed valid ELBO; `correct` if explicitly called the paper's epsilon-regularized expected log estimate.
- consequence: lower-bound comparisons and variational claims require the terminology boundary; finite-epsilon values may not be lower than the true log likelihood.
- smallest discriminating check: for each reported setting compare the DPF expected log estimate against an exact Kalman log likelihood on the linear-Gaussian model over enough seeds, while retaining the paper's epsilon notation.
- nonclaim boundary: no conclusion is drawn here about whether the observed values happened to lie below the likelihood.

## F-CLAIMS-001

- finding_id: `F-CLAIMS-001`
- severity: medium
- exact source path and line/page anchor: paper comparison claims `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_layout.txt:639-660`; proposal comparison `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_supplement_layout.txt:662-689`; VRNN settings `/tmp/corenflos21_blind_product_eval_corpus_v1/04_text_extracts/corenflos21a_supplement_layout.txt:689-721`.
- claimed target: DPF empirically outperforms PF/SPF and optimized proposals under comparable budgets.
- implemented/computed quantity: source reports RMSE/ESS/MSE/ELBO tables and descriptive comparisons, with stated particle counts and 50/100 dataset replications; retained corpus has no raw outputs or independent run.
- verdict: `not checked` for the empirical ranking; `correct` only as a report that the paper makes those claims.
- consequence: no ranking, superiority, default recommendation, or uncertainty-supported improvement should be promoted from this review.
- smallest discriminating check: reproduce the exact comparator ladder with matched seeds, particle budgets, training steps, data splits, and paired uncertainty intervals, then inspect veto diagnostics first.
- nonclaim boundary: source-reported table values are not independently certified, and absence of retained outputs is not evidence against the paper.

## Reviewer decision

`accepted_with_limits`: the source audit is complete and identifies concrete implementation defects and claim boundaries. It does not authorize or imply execution, exact replication, numerical validation, or empirical promotion.

