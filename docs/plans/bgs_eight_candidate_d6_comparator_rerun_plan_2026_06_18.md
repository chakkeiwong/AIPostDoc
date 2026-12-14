# BGS Eight-Candidate D6 Comparator Rerun Plan

Date: 2026-06-18

Master-program row: `0.859CN`

## Objective

Execute D6 of the current BGS runtime evidence ladder:

```text
BGS_EIGHT_CANDIDATE_D6_COMPARATOR_RERUN
```

Purpose:

```text
rerun comparable parser/resid/steady/check/model_diagnostics diagnostics across all retained
finite candidates under the newer D0-D5 contract
```

This is a comparator diagnostic package. It does not authorize candidate generation, candidate
repair, YAML edits, source `.mod` edits, OBC/ZLB method runs, simulation, estimation,
likelihood/posterior work, MCMC/HMC, empirical code, branch demotion, or a final BGS correctness
claim.

## Input Artifacts

| role | path |
| --- | --- |
| D5 same-candidate close | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/close_record.md` |
| D5 next boundary | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d5_steady_check_model_diagnostics_2026_06_18/next_boundary.md` |
| runtime evidence ladder contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |
| prior eight-candidate candidate files | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/run/cand_l64*.mod` |
| prior candidate generation manifest | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_executable_candidate_convergence_ladder_2026_06_14/candidate_generation_manifest.md` |

The 2026-06-14 all-eight ladder is source context and candidate-file provenance only. Its result is
not counted as the D6 result. D6 must rerun parser and Dynare diagnostics in a fresh isolated
package.

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_eight_candidate_d6_comparator_rerun_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
isolated_candidate_copy_record.md
candidate_ladder_matrix.md
survivor_blocker_matrix.md
common_blocker_analysis.md
l64c_boundary_carry_forward.md
d6_result.md
run_manifest.md
local_check_record.md
close_record.md
next_boundary.md
run/command_results.tsv
run/d6_summary.tsv
run/logs/
```

## Skeptical Plan Audit

| risk | audit verdict | repair in this plan |
| --- | --- | --- |
| Wrong baseline | PASS WITH LIMITS | Uses the already documented eight finite candidates from the prior convergence ladder as isolated inputs; does not regenerate or silently edit them. |
| Proxy metric promoted | PASS WITH HARD GUARD | Parser/steady/check/model-diagnostics survival can classify executable diagnostic survival only. It cannot certify branch truth or BGS correctness. |
| Missing stop condition | PASS | Stop after all eight candidates are classified and the matrix/close record is written. |
| Unfair comparison | PASS | All eight candidates use the same commands, zero initvals, run route, timeout, and classifiers. |
| Hidden candidate collapse | PASS WITH VETO | All eight finite branch vectors must be present; `L64-C` must be carried as a source boundary, not fake-authored or dropped. |
| Hidden source-file hazard | PASS | The candidate files already contain the intended active D5 commands; D6 copies them byte-identically. |
| Environment mismatch | PASS WITH DIAGNOSTIC | Record Octave/Dynare route, package versions, exit codes, warnings, and generated logs. |
| Commands would not answer question | PASS | Comparable parser plus Dynare D2-D5 diagnostics answer whether runtime diagnostics prune or retain the finite family. |
| Scope creep | FAIL IF TAKEN | Any simulation, estimation, OBC/ZLB method, YAML/source edit, candidate repair/generation, or branch truth claim fails the block. |

Skeptical audit result:

```text
PLAN_PASSES_FOR_D6_EIGHT_CANDIDATE_COMPARABLE_DIAGNOSTIC_RERUN_WITH_LIMITS
```

## Evidence Contract

| field | contract |
| --- | --- |
| scientific/engineering question | Under a fresh isolated rerun of the newer D0-D5 diagnostic contract, do any of the eight finite branch candidates fail parser/resid/steady/check/model_diagnostics, or are all retained? |
| exact baseline/comparator | Comparator set is `L64A/L64B x L68A/L68B x EQ8A/EQ8B = 8` previously generated candidate files with recorded hashes; each candidate is compared against the same diagnostics. |
| primary pass criterion | Every candidate gets parser exit, Dynare exit, residual summary, steady status, check/rank-condition status, model_diagnostics status, and first-blocker field. |
| veto diagnostics | Missing candidate; hash mismatch; non-comparable commands; parser/Dynare logs missing; hidden candidate repair; YAML/source edit; candidate generation; simulation; estimation; OBC/ZLB method run; branch demotion; or BGS correctness claim. |
| explanatory diagnostics | Residual row count/nonzero/max, steady output, unstable eigenvalue count, forward-looking variable count, rank condition, model_diagnostics output, environment warnings. |
| non-conclusions | No branch truth, no source truth, no singleton corrected model, no final BGS model, no OBC/ZLB validation, no simulation or estimation validity, no empirical replication, no executable/runtime readiness, no thesis progress. |
| artifact preserving result | D6 output package listed above. |

## Candidate Set

| candidate | L64 | L68 | EQ8 |
| --- | --- | --- | --- |
| `cand_l64a_l68a_eq8a` | A | A | A |
| `cand_l64a_l68a_eq8b` | A | A | B |
| `cand_l64a_l68b_eq8a` | A | B | A |
| `cand_l64a_l68b_eq8b` | A | B | B |
| `cand_l64b_l68a_eq8a` | B | A | A |
| `cand_l64b_l68a_eq8b` | B | A | B |
| `cand_l64b_l68b_eq8a` | B | B | A |
| `cand_l64b_l68b_eq8b` | B | B | B |

`L64-C` remains a source boundary only because it is not a precise executable source equation.

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| Reuse eight `.mod` files from 2026-06-14 | prior accepted candidate generation manifest | avoids new branch edits and makes D6 a clean rerun | stale candidates differ from current D0-D5 target | hash manifest and explicit provenance | reviewed input |
| Same commands for every candidate | D5 plan and prior ladder | fair comparator | accidental non-comparable command set | active-command scan for each file | hard requirement |
| Zero initvals | candidate files and D5 | comparable deviation-form diagnostic baseline | zero steady output misread as economic proof | non-claims and residual/steady interpretation | mechanical baseline |
| Octave/Dynare route | D3-D5 | known local route | environment warnings misread as blockers | capture exits/logs/warnings | reviewed route |
| First-blocker classifier | D5 summary format | compact matrix for PI decision | hides source/economic issues | next-boundary non-claims and L64C carry-forward | diagnostic only |

## Execution Steps

1. Create D6 package and run directories.
2. Copy the eight prior candidate `.mod` files into `run/` byte-identically.
3. Record hashes, branch vectors, active command scan, and forbidden-command scan.
4. For each candidate, run:

```bash
timeout 60 dynare-preprocessor <candidate>.mod onlyjson json=parse notime
timeout 120 octave --no-gui --quiet --eval "setenv('XDG_RUNTIME_DIR','/tmp/bgs-cand-d6-runtime'); addpath('/usr/lib/dynare/matlab'); dynare <candidate>.mod noclearall nograph nointeractive"
timeout 60 dynare-preprocessor <candidate>.mod onlyjson json=parse notime
```

5. Capture stdout/stderr, generated `.log`, parser JSON, and Dynare byproducts.
6. Build `candidate_ladder_matrix.md`, `survivor_blocker_matrix.md`, `common_blocker_analysis.md`,
   `d6_summary.tsv`, and `command_results.tsv`.
7. Write local checks, close record, and next boundary.
8. Update master-program row `0.859CN`.

## Fixable Runtime Packaging Retry Rule

One same-candidate retry is allowed only for a runtime packaging/environment failure that occurs
after parser success and before model diagnostics can complete, when the evidence indicates a
generated-file/cache/timestamp problem rather than a model equation failure.

Allowed retry conditions:

```text
parser precheck exited 0
parser postrun exited 0 or parser JSON is recoverable
Dynare failure is accompanied by generated-file timestamp/cache/package warnings or process crash
no nonzero residual, steady failure, rank-condition failure, or model_diagnostics model warning is reported
candidate `.mod` hash is unchanged
retry uses a clean subdirectory and the same command route
original failure logs are preserved
```

Forbidden retry uses:

```text
no equation edit
no parameter/initval edit
no YAML/source edit
no candidate repair
no branch demotion
no hiding or overwriting the original failed logs
no repeated retry loop beyond one clean retry for the same blocker
```

If the clean retry passes, the close record must report both the original packaging failure and the
accepted clean retry result. If the clean retry fails, D6 closes as blocked with a named runtime
packaging or model diagnostic failure.

## Forbidden Commands And Actions

```text
NO_OBC_OR_ZLB_METHOD_RUN
NO_SIMULATION
NO_STOCH_SIMUL
NO_PERFECT_FORESIGHT_SIMULATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_EMPIRICAL_CODE_OR_DATA
NO_YAML_EDIT
NO_SOURCE_MOD_EDIT
NO_UNDOCUMENTED_EQUATION_EDIT
NO_CANDIDATE_REPAIR
NO_CANDIDATE_GENERATION
NO_BRANCH_DEMOTION
NO_FAKE_L64C_AUTHORING
NO_BRANCH_TRUTH
NO_SINGLETON_CORRECTED_MODEL
NO_BGS_CORRECTNESS_CLAIM
```

## Stop Conditions

Stop successfully after all eight candidates are classified and the D6 close record is written.

Stop as blocked if any candidate is missing, hashes or command scopes do not match, logs cannot be
captured, command scope becomes non-comparable, or the next move would require source/YAML/model
edits.

## Next Boundary

If all eight survive again, D6 cannot prune the finite family. The next frontier should be a
source/economic/dynamic-signature discrimination gate or an honest final-report update, not another
governance pass. D7 OBC/ZLB method execution requires a separate method-specific plan.
