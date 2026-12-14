# BGS Candidate D9 OccBin Shock-Sequence Injection Repair Plan

Date: 2026-06-18

Master-program row: `0.859CW`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate
`cand_l64a_l68a_eq8a` by repairing the D8 OccBin shock-sequence injection failure in a fresh
isolated copy.

D9 is still a diagnostic runtime step. It is not a BGS correctness, policy-IRF, or QE-transmission
validation step.

## Scientific / Engineering Question

Can a Dynare 5.0 OccBin simulation for the isolated D8 adapter receive a nonzero monetary-policy
shock sequence on `e_r`, and, once the shock reaches `occbin.solver`, does the model produce an
initial `rn < x_bar` path that activates the ZLB regime?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| predecessor | `docs/plans/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_plan_2026_06_18.md` |
| D8 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/d8_solver_smoke_result.md` |
| D8 isolated copy | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d8_tiny_dynare_occbin_solver_smoke_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d8.mod` |
| Dynare OccBin implementation witness | `/usr/lib/dynare/matlab/+occbin/setup.m` |
| Dynare OccBin example | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/dynare_occbin_example.mod` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
isolated_d9_copy_record.md
run/cand_l64a_l68a_eq8_occbin_d9.mod
run/d8_adapter.sha256
run/d9_adapter.sha256
run/logs/
run/command_results.tsv
d9_shock_sequence_repair_result.md
d9_local_check_record.md
d9_close_record.md
d9_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | D9 starts from the D8 isolated copy that already preprocesses and calls `occbin.solver`. |
| proxy metric promoted | PASS WITH HARD GUARD | Nonzero shock injection is a plumbing criterion, not proof of BGS correctness or policy dynamics. |
| missing stop condition | PASS | Stop after shock injection is classified, binding-regime evidence is classified, and result artifacts are written. |
| unfair comparison | PASS WITH GUARD | D9 only tests planning-leading candidate plumbing; all eight finite candidates remain retained. |
| hidden assumption | PASS WITH DIAGNOSTIC | Octave/Dynare 5.0 `occbin.setup` may mishandle a one-period shock matrix; D9 tests the smallest supported repair first. |
| stale context | PASS | D8 result and current Dynare source are inspected in this plan. |
| environment mismatch | PASS WITH GUARD | Use the same Dynare 5.0 / Octave path as D8; environment warnings are classified separately from model blockers. |
| command artifact would not answer question | PASS | The saved `.mat` must expose `oo_.occbin.simul.shocks_sequence`, `exo_pos`, `rn`, `r`, `x_bar`, and regime history. |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D9_OCCBIN_SHOCK_SEQUENCE_INJECTION_REPAIR_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| repair by two-period `shocks(surprise)` block | Dynare `occbin.setup.m` reads `M_.surprise_shocks`; Octave probe shows one-row `~all(temp==0)` collapses to scalar | reviewed diagnostic repair | solver still receives wrong shock column or zero path | inspect `options_.occbin.simul.SHOCKS`, `exo_pos`, and saved `shocks_sequence` |
| keep `e_r=-2.0` in period 1 and `0` in period 2 | D8 diagnostic shock plus minimum matrix-shape repair | diagnostic hypothesis | shock too strong or too weak for useful economics | non-claim; inspect `rn` and regime only |
| use isolated copy only | D8/D7 runtime boundary | required guard | source candidate or YAML accidentally edited | hash source and isolated copy; grep no source edit |
| use Dynare OccBin before pydsge | D7b decision and D8 solver surface | reviewed debug choice | pydsge later differs | D9 claims only Dynare OccBin plumbing |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Did the intended nonzero `e_r` shock reach the Dynare OccBin solver, and what regime classification follows? |
| exact baseline/comparator | D8 saved result had `shocks_sequence=0` and `exo_pos=1`; D9 must improve or classify why it cannot. |
| primary criterion | saved `oo_.occbin.simul.shocks_sequence` is nonzero and `oo_.occbin.simul.exo_pos` identifies `e_r` (`5`) or a deliberately documented equivalent manual override. |
| veto diagnostics | source `.mod` or YAML edit; candidate-family pruning; uncaptured command; missing `.mat`; shock still zero without blocker classification; treating D9 as policy/BGS correctness. |
| explanatory diagnostics | parser exit, Dynare exit, `M_.surprise_shocks`, `options_.occbin.simul.SHOCKS`, `oo_.occbin.simul.shocks_sequence`, `exo_pos`, `rn` path, `r` path, `x_bar`, `min(rn-x_bar)`, regime history. |
| not concluded even if pass | no branch truth, no singleton corrected model, no final BGS model, no QE transmission validation, no policy IRF validation, no pydsge validation, no estimation readiness, no BGS correctness. |
| artifact | D9 output package listed above. |

## Forbidden Actions

```text
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_L64C_AUTHORING
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
NO_EXECUTABLE_READINESS_CLAIM_BEYOND_D9_CLASSIFICATION
```

## Execution Steps

1. Create the D9 package and copy the repaired D8 isolated `.mod` file.
2. Patch only the D9 isolated copy so the `shocks(surprise)` block has period `1:2` values
   `-2.0, 0`. This is the smallest Dynare-supported repair for the one-row shock-index collapse
   seen in Octave.
3. Record D8 and D9 hashes.
4. Run parser-only preflight.
5. Run bounded Octave/Dynare OccBin command.
6. Extract saved result fields: shock sequence, exogenous position/name, `rn`, `r`, `x_bar`,
   `min(rn-x_bar)`, and regime history.
7. If the two-period repair still fails to inject `e_r`, try a second isolated D9b copy that
   manually sets `options_.occbin.simul.SHOCKS=[-2;0]` and `exo_pos=5` after `occbin_setup`,
   with the same forbidden-action guard.
8. Write result, local check, close record, senior PI readout, and next boundary.
9. Use Claude as read-only reviewer if the D9 classification is surprising, ambiguous, or proposed
   as a stopping/final answer.
10. Update master row `0.859CW`.
