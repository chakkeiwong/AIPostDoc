# `dsge_hmc` Maliar Companion-Notebook Shock-Order Repair Handoff

Date: 2026-07-30

Audience: the `dsge_hmc` implementation and review agent.

Status: `CLOSED_NO_EXISTING_ADAPTER_NO_REPAIR_REQUIRED`

## Closure Update

The `dsge_hmc` review found no current Maliar consumption-saving adapter and no
matching permanent/transitory shock wiring in active code. The terminal
classification is:

```text
no_existing_maliar_adapter_repair_deferred_to_any_future_stage_a
```

No implementation is requested by the present literature-survey campaign.
The deterministic mapping requirements below are retained only as future
validation guidance if a source-faithful adapter is separately authorized.
Absence of an adapter is not a pre-fix test failure, and no test should be
manufactured against unrelated code.

## Requested Outcome

Prevent the permanent- and transitory-income innovations from being exchanged
in any current or future `dsge_hmc` reproduction of the Maliar--Maliar--Winant
consumption-saving benchmark.

The defect is confirmed in the captured companion notebook. It is **not yet a
confirmed `dsge_hmc` bug**: no source-faithful Stage A adapter was identified in
the current foundation audit. Inspect the active repository before deciding
whether this is an existing-code repair or a regression guard for the first
adapter.

Do not edit the archived notebook. It is a provenance record of the source
implementation. Correct the mapping in the `dsge_hmc` reproduction and record
the departure from the notebook.

## Confirmed Defect

The captured notebook is:

```text
docs/AIpostdoc/literature/
  maliar_neural_solver_foundation_corpus_2026_07_29/
  03_code_and_replication_sources/pablo_winant-dl_notebook.ipynb
```

Cell 21 declares:

```python
Residuals(e_r, e_delta, e_q, e_p, r, delta, q, p, w)
```

Its body then uses:

```python
pnext = p * rho_p + e_p
qnext = q * rho_q + e_q
```

Cell 24 calls the function twice as:

```python
Residuals(e1_r, e1_delta, e1_p, e1_q, r, delta, q, p, w)
Residuals(e2_r, e2_delta, e2_p, e2_q, r, delta, q, p, w)
```

The third and fourth positional arguments are reversed. Consequently, the
notebook's `e_p` draw enters `qnext` and its `e_q` draw enters `pnext`.

This is **wrong relative to the notebook's shock definitions, function body,
and the published state-transition mapping**. It is material because permanent
income `p` and transitory income `q` have different persistence parameters and
innovation scales. The required mapping is:

```text
p_next = rho_p * p + e_p
q_next = rho_q * q + e_q.
```

## Source Anchors

Use the published paper as the mathematical authority and the notebook only as
an implementation witness. The relevant local records are:

- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/08_foundation_model/canonical_study_copy/canonical_to_code_alignment.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/08_foundation_model/derivation_based_baseline_specification.md`
- `docs/AIpostdoc/literature/maliar_neural_solver_foundation_corpus_2026_07_29/08_foundation_model/canonical_study_copy/typo_and_inconsistency_log.md`
- Maliar, Maliar, and Winant (2021), Section 4, especially the exogenous-state
  transitions in equations (20)--(23) and the AiO construction in Section 2.3.

Do not conflate this positional shock swap with the separate SmallNK
extra-innovation target mismatch documented in:

```text
docs/plans/maliar_dsge_hmc_target_mismatch_handoff_2026_07_29.md
```

That document concerns a different model and a different mathematical target.
No SmallNK target or selector should change in this repair.

## Skeptical Preflight And Evidence Contract

The preflight has the following fixed interpretation:

| Item | Required interpretation |
| --- | --- |
| Engineering question | Does any `dsge_hmc` code exchange `e_p` and `e_q`, and can the intended mapping be made mechanically hard to misuse? |
| Scientific target | The paper's permanent- and transitory-income state transitions, not the notebook's faulty positional call |
| Baseline/comparator | A paper-equation evaluator independent of the training residual implementation |
| Primary pass criterion | With distinct deterministic shocks, `e_p` changes only `p_next` and `e_q` changes only `q_next`, and the candidate kernel matches the independent evaluator |
| Promotion vetoes | Ambiguous source mapping, shared faulty helper in both evaluator and candidate, failed source parity, non-finite values, wrong shapes, non-independent AiO draws, unexpected retracing, or unrelated target changes |
| Explanatory diagnostics only | Random smoke output, training-objective values, runtime, and notebook-output resemblance |
| What passing does not establish | Policy accuracy, successful training, benchmark superiority, filtering or likelihood validity, posterior correctness, HMC readiness, or a new default |
| Result artifact | A source-grounded repair record with the failing and passing regression evidence specified below |

The notebook is a wrong baseline for shock order. Training loss is also the
wrong criterion because a network can optimize a misspecified transition.
Begin with the deterministic transition test; do not begin with training or a
random smoke.

Material defaults and assumptions are limited as follows:

| Choice | Provenance and status | Failure mode | Early diagnostic |
| --- | --- | --- | --- |
| `e_p -> p_next`, `e_q -> q_next` | Published transitions and notebook function body; reviewed target | Positional exchange silently changes the stochastic problem | Distinct deterministic sentinel shocks |
| Two AiO shock streams | Paper Section 2.3; source baseline | Reusing a draw invalidates the independent-product identity | Inject separately labeled draw-1 and draw-2 tensors and check each path |
| Named shocks instead of raw positions | Repair hypothesis for API safety | Names can still be ignored or internally remapped | Independent equation-evaluator parity plus one-at-a-time perturbations |
| Stable fixed-shape TensorFlow graph | Repository TensorFlow policy | Retracing or eager-only success hides the repeated-kernel contract | Trace-count and repeated-call test for each supported signature |
| CPU-only bounded smoke | Convenience diagnostic, not scientific evidence | A smoke may pass despite a wrong target | Run only after deterministic source-parity tests pass |

## Worktree And Scope Boundary

The shared `/home/chakwong/python/dsge_hmc` checkout is concurrently modified
and must not be edited. Its last observed HEAD was
`c4b922f0297e026dfc95b42990bee6f54dfb4d03`; treat that only as a historical
observation and record the actual starting commit used.

Perform implementation only in a dedicated clean `dsge_hmc` worktree created
from an agreed current commit. Before editing:

1. record the worktree path, starting commit, branch, and `git status --short`;
2. search all active and planned Maliar adapters, transition kernels, residual
   functions, AiO samplers, fixtures, and tests for positional `e_p`/`e_q`
   wiring;
3. classify each hit as correct, swapped, ambiguous, inactive, or unrelated;
4. write the failing regression test before changing implementation; and
5. stop if concurrent work overlaps the files selected for repair.

Allowed scope is the smallest Maliar consumption-saving transition/residual API
and its focused tests or documentation. If no adapter exists, add only the
minimal source-mapped transition interface and regression guard required by
the already authorized Stage A reproduction design. Do not use this issue to
refactor neural-solver infrastructure or change another economic target.

Keep all material training, GPU work, filtering, likelihood construction, HMC,
posterior work, hyperparameter searches, package installs, default promotion,
commit, and push closed.

## Required Implementation Shape

Prefer named arguments or a typed shock container over a long positional
signature. The API must make permanent and transitory shocks distinguishable
at call sites and inside the transition function. A compatibility wrapper, if
needed, must map names explicitly and have its own regression test.

Implement a paper-equation evaluator separately from the production/training
residual. It must directly evaluate the source transitions and must not call
the candidate transition helper. Otherwise identical faulty wiring could make
a parity test pass falsely.

For the AiO objective, preserve two independent future-shock streams
conditional on the same current state:

```text
current state s
  + independently supplied shock draw epsilon_1 -> R(s, epsilon_1)
  + independently supplied shock draw epsilon_2 -> R(s, epsilon_2).
```

Independence concerns draw 1 versus draw 2. It does not permit exchanging the
`p` and `q` components within either draw.

Repeated TensorFlow numerical kernels must use `tf.function` with explicit,
stable `input_signature` declarations. Bound and test retracing. Do not use
`tf.vectorized_map`, `GradientTape.jacobian`, `batch_jacobian`, or another
implicit or explicit pfor path without the prior written approval required by
repository policy.

## Required Test Sequence

Run the smallest deterministic checks first. The repair is not accepted unless
the result record includes the pre-fix failure and post-fix pass.

1. **Pre-fix regression:** use unequal, nonzero sentinel values for `e_p` and
   `e_q`, with all other innovations controlled. Show that the test fails on
   the affected implementation or, if no adapter exists, that the test fails
   because the required source-mapped interface is absent. Do not manufacture
   a failure against unrelated code.
2. **One-at-a-time source mapping:** vary only `e_p` and verify only `p_next`
   receives that innovation; then vary only `e_q` and verify only `q_next`
   receives it. Compare both results with direct paper equations.
3. **Distinct-value batch test:** use multiple rows, unequal `rho_p` and
   `rho_q`, unequal current `p` and `q`, and distinct shock tensors. This must
   detect both argument exchange and accidental broadcasting.
4. **Residual parity:** compare the production residual with the independent
   paper-equation evaluator at deterministic states and shocks. Check each
   residual component rather than only a summed loss.
5. **Shape and dtype checks:** cover the supported batch shape and dtype; reject
   silently broadcast, transposed, or truncated shock inputs.
6. **Finiteness checks:** establish finite transitions and residuals on bounded
   source-domain fixtures. This is a veto only, not accuracy evidence.
7. **AiO independence checks:** inject distinguishable draw-1 and draw-2 shock
   containers, prove that each residual receives its own stream, and include a
   negative control that detects accidental stream reuse.
8. **Graph checks:** call the compiled kernel repeatedly at the declared shape
   and verify the expected bounded trace count and eager/graph numerical parity.
9. **Checkpoint round trip:** if the adapter contains a policy/module state,
   save and reload an untrained deterministic fixture and verify identical
   named-shock mapping and residual output. If no checkpoint-bearing object is
   in scope, record `N/A` with that exact reason rather than adding one.
10. **Bounded CPU smoke:** only after all preceding applicable tests pass, run
    one short CPU-only integration smoke with GPU devices deliberately hidden.
    Do not interpret it as training or scientific validation.

Use repository-standard test commands discovered in the clean worktree. Record
the exact commands rather than substituting an unbound generic command here.

## Stop Conditions

Stop without expanding scope if any of the following occurs:

- the `dsge_hmc` implementation has no Maliar adapter and adding the minimal
  Stage A transition interface would conflict with its active architecture;
- paper and local notation cannot be reconciled without a scientific choice;
- the independent evaluator cannot be kept implementation-independent;
- the affected files overlap concurrent work;
- deterministic parity, shape, finiteness, independence, graph, or applicable
  checkpoint checks fail after a focused repair; or
- completion would require training, GPU use, a package install, or alteration
  of SmallNK, filtering, likelihood, HMC, or posterior code.

A stop is a bounded repair result, not authority to switch targets or run a
larger experiment.

## Requested Result Record

Return a concise result file in the `dsge_hmc` repository, preferably:

```text
docs/results/maliar_companion_notebook_shock_order_repair_result_2026_07_30.md
```

The record must contain:

- actual worktree, branch, starting commit, environment, CPU/GPU status, seed
  status, wall time, and output paths;
- every inspected Maliar shock-wiring location and its classification;
- exact files and lines changed;
- the failing regression command and relevant pre-fix output;
- the post-fix commands and complete pass/fail summary;
- the paper-equation-to-code mapping for `p_next` and `q_next`;
- evidence that the two AiO draws remain independent conditional on the same
  state;
- confirmation that the archived notebook and all unrelated targets,
  especially SmallNK, were not changed;
- remaining uncertainty and the strongest alternative explanation; and
- a direct final classification:
  `existing_dsge_hmc_swap_repaired`,
  `no_existing_swap_regression_guard_added`, or
  `repair_blocked_with_reason`.

Do not claim that this repair establishes a trained Maliar solver. The current
foundation status remains `NO_STABLE_EXECUTABLE_FOUNDATION_YET` until the full
source-faithful baseline, independent accuracy evaluation, and later
target-specific evidence gates pass.
