# BGS Candidate D10 OccBin Shock-Size Regime Sanity Ladder Plan

Date: 2026-06-18

Master-program row: `0.859CX`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate `cand_l64a_l68a_eq8a` after D9
repaired Dynare OccBin shock injection. D10 runs a small predeclared shock-size ladder to determine
whether ZLB binding is bracketed and monotone under increasingly negative `e_r` shocks.

This is still a diagnostic runtime ladder, not a policy-IRF, QE-transmission, pydsge, or BGS
correctness validation.

## Scientific / Engineering Question

Once the intended `e_r` shock reaches `occbin.solver`, do progressively more negative diagnostic
monetary-policy shocks produce an interpretable transition from slack to binding ZLB regimes, as
measured by `min(rn-x_bar)`, binding-period count, and `r=max(x_bar,rn)` behavior?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| predecessor | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/d9_shock_sequence_repair_result.md` |
| D9 isolated adapter | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d9_occbin_shock_sequence_injection_repair_2026_06_18/run/cand_l64a_l68a_eq8_occbin_d9.mod` |
| runtime ladder contract | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d10_occbin_shock_size_regime_sanity_ladder_2026_06_18/
```

Required artifacts:

```text
runbook.md
input_manifest.md
shock_ladder_manifest.tsv
run/
run/logs/
run/ladder_results.tsv
d10_shock_size_regime_sanity_result.md
d10_local_check_record.md
d10_close_record.md
d10_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | starts from D9 adapter that already proved intended `e_r` injection and binding under `-2.0` |
| proxy metric promoted | PASS WITH HARD GUARD | monotone binding diagnostics are only OccBin sanity evidence, not BGS correctness |
| missing stop condition | PASS | stop after fixed ladder, result table, and next-boundary classification |
| unfair comparison | PASS WITH GUARD | no pruning of the eight finite candidates; D10 only tests planning-leading candidate regime sanity |
| hidden assumption | PASS WITH DIAGNOSTIC | shock ladder may be artificial; magnitude labels remain diagnostic |
| environment mismatch | PASS WITH GUARD | same Dynare 5.0/Octave context as D9 |
| command artifact would not answer question | PASS | result table must include exit, `exo_pos`, shock sequence, `min(rn-x_bar)`, binding count, clamp error, path magnitudes, and regime history |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D10_OCCBIN_SHOCK_SIZE_REGIME_SANITY_LADDER_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| shocks `0, -0.25, -0.5, -0.75, -1.0, -1.25, -1.5, -1.75, -2.0` | D9 used `-2.0`; ladder brackets smaller magnitudes | diagnostic hypothesis | threshold lies outside grid or response nonmonotone | inspect `min(rn-x_bar)` and binding count |
| keep period-2 zero | D9 shock-injection repair | reviewed default for Dynare/Octave 5.0 | zero period affects solver horizon | all candidates use same two-period format; classify as interface repair |
| `simul_periods=8`, `check_ahead=8` | D8/D9 smoke horizon | convenience diagnostic | too short for convergence | path magnitude and regime-history diagnostics; D11 can lengthen horizon if needed |
| run generated isolated files | project runtime guard | required | accidental source edit | use package-local copies only |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does the D9-repaired OccBin adapter show a coherent slack-to-binding transition as `e_r` shock size changes? |
| exact baseline/comparator | D9 `e_r=-2.0` pass with binding spell; D10 compares smaller predeclared shock magnitudes against zero and D9. |
| primary criterion | every successful ladder member has `exo_pos=5`, nonzero intended shock where applicable, and extracted path/regime metrics; binding status weakly increases with more negative shocks, or nonmonotonicity is classified. |
| veto diagnostics | source `.mod` or YAML edit; hidden equation edits across ladder members; missing logs/results; shock injection regression; treating ladder as BGS/policy correctness. |
| explanatory diagnostics | parser/Dynare exit, shock sequence, `min(rn-x_bar)`, binding count, first binding period, max absolute path magnitude, clamp error when binding, regime history. |
| not concluded even if pass | no branch truth, no singleton corrected model, no final BGS model, no QE transmission validation, no policy IRF validation, no pydsge validation, no estimation readiness, no BGS correctness. |
| artifact | D10 package listed above. |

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
NO_EXECUTABLE_READINESS_CLAIM_BEYOND_D10_CLASSIFICATION
```

## Execution Steps

1. Create D10 package.
2. Generate isolated `.mod` copies from the D9 adapter for shock sizes:
   `0, -0.25, -0.5, -0.75, -1.0, -1.25, -1.5, -1.75, -2.0`.
3. For each copy, preserve the D9 two-period shock-block format: period 1 has the ladder shock,
   period 2 has zero.
4. Run parser and bounded Dynare/OccBin for each copy.
5. Extract standardized metrics into `run/ladder_results.tsv`.
6. Classify monotonicity, binding threshold bracket, path magnitude, and any solver failures.
7. Write result, local check, close record, senior PI readout, and next boundary.
8. Use Claude as read-only reviewer if ladder evidence is surprising or if the D10 result is used
   as the final answer for this loop.
9. Update master row `0.859CX`.
