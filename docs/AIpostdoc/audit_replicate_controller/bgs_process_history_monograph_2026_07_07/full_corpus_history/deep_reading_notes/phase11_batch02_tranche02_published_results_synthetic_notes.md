# Phase 11 Batch 02 Tranche 02 Notes: Published Results, Synthetic Recovery, And Source-Led Branch Substrate

Date: 2026-07-07

Scope:

```text
phase11_batch02 rows 5-20
macro buckets: M11, M14, M13
theme: published-result replay, synthetic recovery, same-surface accounting, and source-led candidate substrate
```

These notes are a tranche note for Phase 11. They do not complete Batch 02,
Phase 11, lesson saturation, or V5 readiness.

## Main Finding

The deeper read sharpens a lesson that V4 only stated in broad form: the BGS
process had to learn the difference between several superficially similar
objects:

- regenerating stored or author-path output;
- matching pydsge and Dynare on one same-surface likelihood object;
- recovering known parameters from synthetic data;
- validating the published paper's empirical claims;
- selecting a unique corrected BGS model.

The artifacts show that these are not interchangeable. A future automatic
replication tool must keep them as separate gates. Otherwise it will promote a
real but narrow success, such as author-path graph replay or fixed-R likelihood
parity, into a much stronger scientific claim.

## Evidence Read

### `estimation_summary.py`

This author-code witness loads `bgs_final0_meta.npz` through `DSGE.load(...,
force_parse=False)`, calls `mod0.mcmc_summary()`, and prints a LaTeX table.

Lesson: the public author path can expose a table route, but this script is a
stored-object route through a pydsge object. It is not by itself an independent
re-estimation, a sampler-convergence certificate, or a structural validation of
the model equations.

### `counterfactual_summary_stats.tsv`

The counterfactual table is a high-value stored-output witness. It records
state and observable differences such as the combined author-path effect
`ALL_author_state_sim0_minus_sim4`, with investment reaching about `7.9447`,
inflation reaching about `-0.8965` at its minimum, and observable GZ spread
effects reaching about `-1.1108`.

Lesson: stored author-output summaries are useful empirical targets and
sanity-check magnitudes. But their scientific status is author-path replay,
not independent proof that the reconstructed model and sampler generate the
same object from first principles.

### `candidate_family_table.tsv`

The candidate table preserves all eight finite candidates. It names
`cand_l64a_l68a_eq8a` as a planning lead while explicitly refusing branch-truth,
final-model, and pruning claims for the retained comparators.

Lesson: the candidate-family machinery was not indecision. It was the correct
response to source ambiguity when basic diagnostics did not discriminate among
the branches. V5 should tell this as a scientific narrowing step, not as a
failure to decide.

### `bgs_appendix_c_source_annotated_row_table_execution_plan_2026_06_16.md`

This plan makes the source-led substrate explicit. It requires Appendix C
C.22-C.96 row coverage, a best-source equation inclusion audit, and a BGS
derivation ladder before candidate authorship. It also records the crucial
correction that row counts are insufficient unless every row has source role,
derivation status, ambiguity status, and next action.

Lesson: the process learned that debugging must not begin from labels such as
"line 64 issue" alone. It must begin from a row-by-row source ladder and a
best-source inclusion audit.

### `d266_author_path_graph_table_dossier.py`

The D266 script says in its own docstring that it regenerates main-paper graph
artifacts from captured public author witnesses while deliberately separating
exact author-path graph regeneration from independent structural validation,
exact `mcmc_summary()` table regeneration, and appendix-wide replication.

Lesson: this is the right pattern for the future tool. It should generate
author-path artifacts when possible, but label them as author-path replay
unless the independent structural and sampler gates also pass.

### `d196s19603_local_best.mod`

This model file is a dense lineage witness. Its header records D196, D170,
D139A, D76, D75, D74, D64, D63, D62, D61, and D56F ancestry. It explicitly
labels the run as a bounded fixed-R synthetic replay, with no posterior
recovery or final BGS truth claim.

Lesson: generated code headers became a historical memory system. A future
replication tool should require candidate model files to carry provenance,
purpose, forbidden claims, and nonclaim boundaries in the file itself.

### `d178_local_search_summary.tsv`

The synthetic local-search table shows a decisive warning sign: bounded local
profile winners beat the known truth by large amounts, including roughly
`59` to `117` log units in the read rows.

Lesson: a same-surface implementation can still have weak or ridge-like
parameter recovery. Synthetic data did not simply certify the reconstructed
surface; it revealed geometry that blocks a publication-grade recovery claim.

### `d429_phase05_synthetic_recovery_certificate.md`

D429 makes the warning explicit. D296 same-surface synthetic parity passed,
but known-truth recovery remained blocked by ridge/profile geometry. The note
states that this is not a pydsge-vs-Dynare mismatch story; it is a
ridge/profile-geometry story.

Lesson: parity and recovery are separate. The future report generator must not
promote fixed-object agreement into known-truth recovery or empirical
validation.

### `bgs_d73_d64_filter_state_space_measurement_accounting_repair_plan_2026_06_22.md`

D73 explains why D63 could nearly match while D64 still failed under the same
accounting harness. It identifies a state-space and measurement-accounting
repair frontier and warns that pydsge/Dynare may differ through constants,
Kalman-state conventions, covariance routes, or active/fixed parameter
surfaces.

Lesson: "same-surface matching" became a layered investigation. Matching one
candidate or one initialization route was not enough to certify the whole
surface.

### `d172_phase_result.md`

D172 records a fixed-measurement-covariance parity pass with absolute
likelihood residual about `4.96e-05`. The same note immediately states that
this is not posterior recovery, publication-grade synthetic validation,
committee readiness, or final BGS truth.

Lesson: this is the cleanest example of the narrow-success problem. The run
was a real engineering success and a real evidence brick, but it was not the
building.

### `d74_d63_matched_finite_family.mod`

The D74 model header preserves the D63 active phi-y/LEV family, source-fixed
support parameters, calibrated measurement variances, and a no-MCMC objective
comparison boundary.

Lesson: the candidate-code lineage shows that the finite-family endpoint was
not a prose artifact. It had executable diagnostic objects, but those objects
were explicitly mechanics-only.

### `d357_final_cloud.tsv`

The Appendix K continuation cloud records source-guarded local moves and
explicitly rejects some root moves for leaving source bands or violating root
gap guards.

Lesson: later "almost replication" work was not blind optimizer branching.
It used source guards to prevent a numerical search from escaping the published
or source-supported object.

### `lamb_cbl_identification_decision_audit.md`

The D65 audit classifies active `lamb_cbl` as a source-backed boundary and
identification blocker. It explains that the paper allows a zero-effect limit,
the posterior table has mass near zero, and the local active run collapses to a
near-zero boundary with nonfinite Hessian rows and columns.

Lesson: `lamb_cbl` was never just a Cholesky bug. It is a model-design and
identification contract involving the source equation, the CBL observable,
derived `NU_CBL`, and the economic meaning of a zero-effect liquidity channel.

### `common_sense_persona_review.md`

This file is valuable because it keeps the failed local persona pass, then
records that the actual reader override superseded it. The exact failure label
is `LOCAL_PERSONA_PASS_SUPERSEDED_BY_ACTUAL_READER_FAILURE`.

Lesson: review artifacts must record when they were wrong. The future tool
needs negative review memory, not just accepted review memory.

### `bgs_finite_family_report_update_after_d6.md`

The D6 update makes the finite-family story readable: all eight candidates
passed the diagnostic layer, so the result is stronger than a paper-only
family, but the diagnostics do not choose a singleton. It explicitly states
that basic diagnostics do not validate OBC/ZLB, CBL, QE, observables, flex
output gap, helper rows, or parafunc obligations.

Lesson: the finite-family result was a legitimate scientific endpoint for
that stage, but it was not a final-model endpoint.

### `bgs_source_math_baseline_delta_atlas_phase1_sw_zlb_subplan_2026_06_14.md`

The baseline-delta atlas subplan records the transition from candidate labels
back to source math. It requires SW/Pfeifer and ZLB/OBC layers around the
already-available GK layer, and it states that OccBin/Boehl method evidence
must not be promoted to economic truth.

Lesson: the foundation-first correction was not merely "write more
background." It was a guard against debugging the wrong object.

## Tranche-Level Corrections To V4

V5 should make three corrections or expansions:

1. Author-path replay and independent validation must be narrated as separate
   achievements with separate gates.
2. Synthetic evidence must be described as a mixed result: fixed-object
   parity succeeded, but known-truth recovery exposed ridge/profile geometry.
3. The source-led row table and baseline-delta atlas should be described as
   the scientific substrate that made later debugging interpretable, not as
   administrative overhead.

## Nonclaims

This tranche does not claim:

- completion of Batch 02;
- completion of Phase 11;
- V5 readiness;
- final BGS model recovery;
- pydsge-Dynare full equivalence;
- known-truth synthetic recovery;
- published-paper replication from first principles.
