# Phase 11 Batch 02 Tranche 03 Notes: CBL, Posterior Diagnostics, And Appendix I--L Reconstruction

Date: 2026-07-07

Scope:

```text
phase11_batch02 rows 21-38, plus D444 successor context for Appendix I--L
macro buckets: M01, M09, M02
theme: active CBL semantics, posterior diagnostic contracts, and best-available appendix reconstruction
```

These notes are a tranche note for Phase 11. They do not complete Batch 02,
Phase 11, lesson saturation, or V5 readiness.

## Main Finding

The deeper read shows three separate kinds of "debugging" that V5 must not
blur:

1. Active CBL debugging was a semantic model-contract problem, not a numerical
linear-algebra nuisance.
2. Posterior debugging was a diagnostic-contract problem: what sampler, what
coordinate system, what convergence diagnostic, and what claim class?
3. Appendix I--L debugging became scientifically productive only after the
project stopped treating exact same-object failure as an endpoint and moved to
best-available, falsifiable reconstruction.

This tranche is especially important for the future automatic tool because it
records how a cautious nonclaim can be correct but still scientifically
under-ambitious.

## Evidence Read

### `d83h1zeromh.mod`

The D83/D86 H1 model file records a "current-code zero" CBL variant: it sets
`lamb_cbl=0` but retains the current `NU_CBL` formula and lagged CBL
net-worth cashflow. Its header explicitly names the interpretation and
forbids final truth, posterior convergence, and shock/counterfactual claims.

Lesson: zero-CBL was not one switch. Different zero-effect worlds exist:
current-code zero, total-incentive zero, and full-bank-dynamics zero are
economically different because the contemporaneous loan-supply term, the
derived `NU_CBL` term, and the lagged net-worth cashflow can be zeroed in
different combinations.

### `d21 path_signature_summary.tsv`

The D21 mechanism table is a technical witness for branch-local shock
signatures. QE and CBL shocks produce finite path signatures across the
candidate family; for example CBL shocks produce large `lamb_k` responses
while macro responses are small.

Lesson: branch diagnostics can localize mechanisms without validating policy
effects. The future tool should classify such tables as mechanism signatures,
not as empirical replication.

### `candidate_family_report_d65.md`

D65 makes the CBL blocker readable. It reports two runnable candidate families:
D63 with active `phi_y` and `LEV`, and D64 with active `pac` and `theta`. The
hard blocker is active `lamb_cbl`, which collapses to the source-meaningful
zero boundary with a nonfinite Hessian row and column.

Lesson: CBL was not a failure of all candidate modeling. It was a specific
boundary-identification problem that forced the project to separate usable
restricted families from a fully active 54-parameter claim.

### `claude_review_result.md` for D34

The D34 Claude review is not a negative scientific review. It is a
workspace-data-exposure policy block. No alternate route to Claude was used.

Lesson: review gaps need typed causes. "No Claude review" can mean disclosure
policy, not weak evidence. The future controller should record that distinction
so a later historian does not mistake policy routing for scientific doubt.

### `final_report_d80.md`

D80 directly answers the earlier SVD/Cholesky question. The active
`lamb_cbl` Hessian is not merely semidefinite; it has nonfinite entries with
the full `lamb_cbl` row/column localized. SVD can diagnose the problem but
cannot turn an undefined covariance row into a valid posterior covariance.

D80 also profiles fixed `lamb_cbl` values from 0 to 3. The profile worsens as
`lamb_cbl` rises, while `lamb_cbl=0.149` remains usable as a restricted,
paper-posterior anchor.

Lesson: numerical rescue proposals must be audited against the mathematical
object. SVD regularization is legitimate for rank deficiency; it is not a
scientific fix for a nonfinite boundary/identification row.

### `bgs_d119_restricted_fixed_low_lambcbl_longer_posterior_protocol_plan_2026_06_27.md`

D119 repairs an important posterior diagnostic contract. It demotes
walker-wise R-hat for coupled emcee/DIME output and replaces it with
finite/movement, integrated-time, and independent-replicate compatibility
diagnostics. It also explicitly keeps active `lamb_cbl` in a separate
model-design lane.

Lesson: sampler diagnostics are not interchangeable across samplers. The
future tool must know when a standard diagnostic is the wrong object for the
sampler geometry.

### `d56d_freeze_rho_g.mod`

The D56D model file is an early boundary-repair diagnostic. It removes
`rho_g` from estimated parameters while preserving package-local lineage and
forbidding production posterior or pydsge-Dynare equivalence claims.

Lesson: parameter-freezing variants were diagnostic probes, not hidden
production priors. V5 should explain this distinction because otherwise the
reader sees only a swarm of ad hoc `.mod` files.

### `d88_stage_b_bounded_diagnostic_summary.tsv`

D88 compares H2 and H3 paper-zero CBL variants under bounded sampler-option
diagnostics. Heavy-tailed random-walk variants produce finite chains but fail
diagnostic readiness; independent-MH variants show extreme covariance and
R-hat pathologies. The table distinguishes finite mechanics from diagnostic
readiness.

Lesson: finite chains are necessary but weak evidence. The process matured by
recording exactly why a sampler option is finite-but-not-promotable.

### `final_restricted_candidate_report_d127.md`

D127 closes with a defensible restricted endpoint: a runnable
package-local restricted BGS candidate family with reportable two-replicate
posterior diagnostics, plus explicit blockers for active `lamb_cbl`, full-54,
and shock/counterfactual replication. It states that the posterior diagnostics
are reportable but not strong enough for broad convergence or posterior-moment
claims.

Lesson: the project learned to produce a resolved-or-blocked scientific
endpoint rather than continuing indefinite debugging. The endpoint is useful
because it separates "the restricted model can be run and diagnosed" from
"the unresolved part is active CBL/full-BGS interpretation."

### `HH_BANK_BRIDGE_06_final_typo_nonclaim_certificate.md`

This early Trial 1 certificate blocks final typo and paper-error accusations
for C.57 and C.75 while admitting rankable source-generation worlds and local
dominance claims.

Lesson: the "bold but bounded" standard has roots in the early work. It did
not ban interpretation; it banned final paper-error rhetoric without source
or convention closure.

### `d56d_d57_work_order.md`

The D56D-D57 work order is a strong supervised-worker artifact. It tells the
worker to keep pydsge and Dynare evidence classes separate, repair or localize
the covariance blocker, and continue across subgates while safe phases remain.

Lesson: the stop/go failure was not lack of a written work order. It was the
incomplete enforcement of that order across sessions and agents.

### `bgs_d86_h2_h3_posterior_protocol_preflight_plan_2026_06_24.md`

D86 is a rich posterior-debugging ladder. It moves from replay preflight to
proposal-scale tuning, longer chains, chain-geometry audit, tail R-hat
sensitivity, final bounded length-discrimination, and final offender
extraction. It explicitly forbids using failed short-chain output as model
choice.

Lesson: the posterior work was not simply "try longer MCMC." It was an
iterative diagnostic contract that asked which failure mode each run was meant
to distinguish.

### `d398_v8_dynamic_budget_bbp_stock.yaml`

Appendix L's YAML is visibly conjectural and annotated. It adds borrower/
private-loan variables, a dynamic budget with lagged debt service, private
loan price and excess return, and a smoothing diagnostic for private-loan
stock. Comments label these as D394/D397/D398 approximation nodes, not
author-equivalent Appendix L code.

Lesson: a recovered-code conjecture can be valuable if it is labeled as a
conjecture. The future tool should support such reconstructed variants, but it
must keep source-certified, code-witnessed, and conjectural equations distinct.

### `d350_constrained_extension_final_cloud.tsv`

D350 supplies constrained Appendix I/J/K continuation evidence. It shows
source-guarded local moves across endpoints and appendix variants, with
constraint rejections recorded explicitly rather than hidden.

Lesson: best-available reconstruction used constrained search with source
guards. It was not blind optimizer branching.

### `d444_pass4_irf_array_summary.tsv`

D444 pass 4 records finite small-shock IRF mechanics for Appendix I, J, K, and
L candidate objects. Every row labels candidate use as `figure_style_irf_
mechanics_candidate` and nonclaims posterior-band or published-figure
replication.

Lesson: figure-like outputs are useful for reader comprehension and mechanism
inspection, but they require exact labels. A generated figure can be a
candidate proxy without being a published-figure replication.

### `bgs_d440_appendix_i_l_final_freshness_consistency_review_bundle_2026_07_05.md`

D440 asks a bounded review question: whether Appendix I--L can honestly close
as report-integrated blocked/partial without claiming overall BGS completion.
It preserves public-route evidence and nonclaims about private artifacts.

Lesson: D440 was a useful freshness and consistency check, but its target
class was too conservative for the later scientific-progress standard.

### `appendix_k_committee_report_insert_d361_d368.md`

The Appendix K insert states that Appendix K is mechanically runnable under a
repaired proposal, but the full posterior remains a mixing/non-identification
frontier and is not a replicated posterior result.

Lesson: "runs" and "replicates posterior" are different statuses. This
distinction must be visible in any final process history.

### `bgs_d435_appendix_i_l_24h_supervised_closure_plan_2026_07_05.md`

D435 encodes same-object criteria and true-blocker certificates for Appendix
I--L. Its close update labels I, J, K, and L as blocked or partial under
public/package-local evidence.

Lesson: D435 was scientifically honest, but later evidence shows it closed too
narrowly if read as the final scientific endpoint. It asked "can we
same-object replicate?" more strongly than "what best reconstruction can we
still defend?"

### `senior_pi_readout_d435.md`

The D435 senior-PI readout is clear that same-object replication was not
achieved and that public-route blockers do not prove absence of private author
materials. It also records that a Claude review found and helped repair stale
Appendix J overclaim.

Lesson: D435 is a good nonclaim-and-freshness artifact. It is not the final
scientific reconstruction artifact.

### `d444_pass9_appendix_i_l_frontier_synthesis.md`

D444 pass 9 converts Appendix I--L evidence into ranked scientific positions:
Appendix I has candidate outputs with a live exact-posterior gap; Appendix J
has a ranked dual-endpoint conjecture; Appendix K has candidate output with a
true posterior and nonlinear boundary; Appendix L has a ranked finite contract
conjecture with true exact blockers.

Lesson: this is the key correction to D435. The lane should not end at
"blocked/partial." It should end by telling the reader the best defended
scientific reconstruction and what evidence would overturn it.

### `senior_pi_readout_d444.md`

D444 summarizes the improvement plainly: Appendix I--L are no longer a vague
blocked list; each lane has a defended best-available object and a named
falsifier.

Lesson: V5 should make this a central turning point in the process-history
story. It is the moment when scientific progress replaced administrative
nonclaiming as the lane objective.

## Tranche-Level Corrections To V4

V5 should add or strengthen these claims:

1. Active CBL was a five-object semantic contract: contemporaneous incentive
   effect, lagged cashflow, state process, observable, and `NU_CBL` recursion.
2. Posterior debugging required sampler-specific diagnostic contracts; failed
   R-hat or finite chains alone were never allowed to choose the model.
3. D435 and D444 should be narrated together: D435 represents honest
   same-object closure, while D444 represents the scientifically stronger
   best-available reconstruction correction.

## Nonclaims

This tranche does not claim:

- completion of Batch 02;
- completion of Phase 11;
- V5 readiness;
- active `lamb_cbl` repair;
- full 54-parameter BGS posterior;
- Appendix I--L exact same-object replication;
- posterior convergence;
- final BGS truth.
