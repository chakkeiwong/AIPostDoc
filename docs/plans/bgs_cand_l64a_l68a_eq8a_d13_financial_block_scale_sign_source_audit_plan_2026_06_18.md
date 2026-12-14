# BGS Candidate D13 Financial Block Scale Sign Source Audit Plan

Date: 2026-06-18

Master-program row: `0.859DA`

## Objective

Continue the Decision-2 debug ladder for planning-leading candidate
`cand_l64a_l68a_eq8a` after D12 found a financial-block magnitude blocker:
large `mu` and bank net-worth responses in representative OccBin/ZLB paths.

D13 is a source-and-scale audit, not a model repair. It inspects NRP-011 to
NRP-017, the BGS Appendix C.69-C.77 source rows, the YAML witnesses, prior
baseline derivation notes, and the saved D12 runtime paths. It decides whether
the D12 blocker is best classified as a scale/unit issue, L64/L68 branch issue,
shock-size artifact, or acceptable diagnostic magnitude with limits.

## Scientific / Engineering Question

Do the D12 financial-block magnitudes reveal a source/sign/unit defect in the
planning-leading candidate, or are they explainable as diagnostic-shock
responses amplified by the BGS linearized financial-block normalization?

## Baseline And Comparator

| role | artifact |
| --- | --- |
| D12 result | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/d12_dynamic_path_plausibility_result.md` |
| D12 paths | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d12_dynamic_path_plausibility_observable_guard_audit_2026_06_18/run/path_summary.tsv`; `run/path_values.tsv`; saved Dynare result `.mat` files |
| candidate row source | D12 isolated `.mod` copies; NRP-011--NRP-017 |
| BGS source anchor | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/04_text_extracts/bgs_qe_primary_pdftotext.txt` around C.69-C.77 |
| YAML witness | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/03_code_and_replication_sources/bgs_rnk_exo.yaml` lines 52-68 |
| L64 dependency package | `docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_l64a_sdf_dependency_propagation_2026_06_12/` |
| branch/derivation chapter | `docs/AIpostdoc/thesis_snapshots/thesis_snapshot_09_sw_occbin_boehl_bgs_delta/` branch and row-table materials |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_cand_l64a_l68a_eq8a_d13_financial_block_scale_sign_source_audit_2026_06_18/
```

Required artifacts:

```text
runbook.md
source_anchor_map.md
financial_block_equation_map.md
run/d12_financial_path_extract.tsv
run/steady_state_scale_coefficients.tsv
d13_financial_block_scale_sign_source_audit_result.md
d13_local_check_record.md
d13_close_record.md
d13_next_boundary.md
senior_pi_readout.md
```

## Skeptical Plan Audit

| risk | verdict | repair / guard |
| --- | --- | --- |
| wrong baseline | PASS | starts from the D12 blocker, not from a new candidate or broad governance artifact |
| proxy metric promoted | PASS WITH GUARD | `mu`/`n` magnitudes classify debug risk only; they do not certify economics or BGS correctness |
| missing stop condition | PASS | stop after source row map, coefficient map, D12 financial-path extraction, verdict, and next boundary |
| unfair comparison | PASS WITH GUARD | no candidate family pruning and no branch truth; L64/L68 are classified only as possible next checks |
| hidden assumption | PASS WITH DIAGNOSTIC | D12 shocks are diagnostic and may be several-sigma events; D13 records this before interpreting magnitude |
| stale context | PASS | uses D12 result, D12 next boundary, source/YAML anchors, and L64/L68 branch notes |
| command artifact would not answer question | PASS | extracts missing `mu`, `nu_k`, `lamb_k`, `nu_b`, `nu_n`, `omeg`, `n`, `nn`, `lev` paths plus steady-state coefficients |

Skeptical audit verdict:

```text
PLAN_PASSES_FOR_D13_FINANCIAL_BLOCK_SCALE_SIGN_SOURCE_AUDIT_WITH_LIMITS
```

## Default And Assumption Audit

| choice | provenance | status | failure mode | early diagnostic |
| --- | --- | --- | --- | --- |
| inspect NRP-011--NRP-017 only | D12 blocker localizes to bank multiplier and net-worth block | reviewed scope | misses macro or policy-row origin | D12 already showed ZLB and QE/CBL guards; D13 can nominate broader next check if needed |
| use D12 representative shocks | D12 saved paths | diagnostic evidence | diagnostic shocks too large for economic interpretation | record shock-size artifact status and avoid policy claims |
| extract saved `.mat` results | D12 produced Dynare output | evidence extraction | extraction order/name mismatch | use `M_.endo_names` lookup by variable name |
| no source/YAML/model repair | user and master-program boundaries | hard guard | premature corrected-model claim | result can only choose next boundary, not edit source candidate |

## Evidence Contract

| field | contract |
| --- | --- |
| question | Are D12 `mu` and `n` magnitudes a source/sign/unit defect, branch issue, shock-size artifact, or acceptable diagnostic magnitude with limits? |
| exact baseline/comparator | D12 representative OccBin paths for `cand_l64a_l68a_eq8a`, source/YAML NRP-011--NRP-017, and prior L64/L68 derivation notes. |
| primary criterion | Produce a row-level source/YAML/candidate map; extract missing financial variables from saved D12 paths; compute steady-state scale coefficients; classify the blocker without editing source/YAML/model files. |
| veto diagnostics | source `.mod` edit; YAML edit; branch pruning; model repair disguised as audit; policy IRF/QE/BGS correctness claim; verdict not tied to source rows and coefficients. |
| explanatory diagnostics | coefficient size for `LAMB_K/(LAMB_K-NU_K)`, `NU_K`, shadow-value division coefficients, D12 path maxima and first periods for `mu`, `nu_k`, `lamb_k`, `nu_n`, `omeg`, `n`, `nn`, `lev`, `rd`, `rk`, `rb`, `q`, `qb`, `kb`, `bb`. |
| not concluded even if pass | no branch truth, no singleton corrected model, no final BGS model, no policy IRF validation, no QE transmission validation, no pydsge validation, no estimation readiness, no BGS correctness. |
| artifact | D13 package listed above plus updated master-program row. |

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
NO_EXECUTABLE_READINESS_CLAIM_BEYOND_D13_CLASSIFICATION
```

## Execution Steps

1. Create the D13 package and source/run manifests.
2. Map NRP-011--NRP-017 to BGS C.69-C.77, YAML lines 52-68, and candidate row labels.
3. Extract D12 financial-block paths from saved Dynare result files by endogenous variable name.
4. Extract steady-state scale parameters and implied coefficients from the saved model object.
5. Compare D12 impact signs/magnitudes against the financial-block equations.
6. Classify whether the blocker is scale/unit, L64 branch, L68 branch, shock-size artifact, or acceptable diagnostic magnitude with limits.
7. Write result, local check, close record, senior PI readout, and next boundary.
8. Use Claude as read-only reviewer because this verdict controls the next debug frontier.
9. Update master row `0.859DA` from active to completed or completed-with-blocker.
