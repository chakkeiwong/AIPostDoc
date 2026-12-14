# BGS D20 EQ8 Targeted Investment-Shock Discriminator Plan

Date: 2026-06-18

Master-program row: `0.859DH`

## Objective

Run a bounded, isolated OccBin diagnostic that excites the EQ8 capital-accumulation
branch directly with investment shocks. D17 and D19 showed that EQ8-A versus EQ8-B
is silent under `e_r`-only monetary-policy shocks. D20 asks whether the branch is
observable when the shock entering EQ8 is actually nonzero.

## Scientific / Engineering Question

Does the executable finite-candidate family produce measurable path differences
between `EQ8-A_BGS_SOURCE_YAML_FACTOR` and `EQ8-B_SW_PFEIFER_NO_FACTOR` when
`e_i` drives `eps_i`, holding L64/L68 corners fixed?

## Candidate Set

```text
cand_l64a_l68a_eq8a
cand_l64a_l68a_eq8b
cand_l64a_l68b_eq8a
cand_l64a_l68b_eq8b
cand_l64b_l68a_eq8a
cand_l64b_l68a_eq8b
cand_l64b_l68b_eq8a
cand_l64b_l68b_eq8b
```

## Baseline And Comparator

| role | artifact |
| --- | --- |
| isolated candidate source | D19 isolated `run/*_base.mod` files, themselves copied from D6 candidate files |
| EQ8 source witness | `bgs_historical_predecessor_baseline_2026_06_07/bgs_eq8_source_code_witness_package_2026_06_10/` |
| OccBin adapter | D17/D19 adapter with same-name `r = rn` / `r = x_bar` alternatives |
| D19 result | `bgs_d19_all_eight_occbin_interaction_ladder_l64_hotspot_2026_06_18/` |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d20_eq8_targeted_investment_shock_discriminator_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
adapter_transfer_contract.md
shock_manifest.tsv
run/command_results.tsv
run/path_signature_summary.tsv
run/eq8_pair_delta_summary.tsv
run/eq8_group_signature_summary.tsv
d20_result.md
d20_local_check_record.md
d20_close_record.md
d20_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Does an investment-shock diagnostic make EQ8-A/B path differences observable? |
| exact baseline/comparator | EQ8-A versus EQ8-B pairs at fixed L64/L68 corners, with identical shock size, horizon, adapter, and extraction fields. |
| primary criterion | All isolated candidate-shock files pass parser/runtime or produce classified blockers; pair deltas show whether EQ8 changes capital/investment/flex-output and downstream financial signatures. |
| veto diagnostics | source/YAML edit, unplanned candidate equation edit, candidate pruning, branch-truth wording, final-model wording, policy/QE validation wording. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, clamp error, maxima for capital/investment/output/flex variables, financial variables, and EQ8 pair deltas. |
| not concluded | no EQ8 truth, no final BGS model, no policy IRF validation, no QE transmission validation, no pydsge validation, no BGS correctness. |
| preserving artifact | this plan plus the D20 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| all eight finite candidates | D19 retained all eight | tests EQ8 observability across the already-live L64/L68 corners | doubles runtime compared with lead-pair only | bounded two-shock ladder, classified command table | reviewed default |
| `e_i` shocks | EQ8 appears only through `eps_i` in capital accumulation and flex capital | directly excites the disputed coefficient | investment shock may not bind ZLB or may produce tiny differences | include capital/investment/flex-output deltas, not only binding counts | reviewed default |
| shock sizes `p025=0.25`, `m025=-0.25` | small diagnostic scale relative to prior large `e_r` ladder | avoids immediate magnitude confusion while testing sign symmetry | too small to reveal downstream financial differences | report raw max deltas and ratios, allow result to nominate a larger D21 ladder | diagnostic choice |
| horizon/check-ahead 32 | D17/D19 | comparable extraction window and lower-bound semantics | slower than necessary | bounded timeout, command table | baseline adapter |
| D19 isolated base files | D19 all parser/runtime pass | avoids source/D6 edits and keeps adapter lineage intact | hidden D19 adapter artifact propagates | parser preflight before every runtime | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D20 compares EQ8-A/B pairs at fixed L64/L68, using D19 isolated base candidates. |
| proxy metric risk | CONTROLLED: path deltas only establish observability and debug pressure, not branch truth or correctness. |
| missing stop condition | CONTROLLED: stop on source/YAML edit need, unclassified parser/runtime failure, or result wording that prunes/certifies candidates. |
| unfair comparison risk | CONTROLLED: same shock sizes, horizon, adapter, and extraction fields for all candidates. |
| hidden assumption risk | RECORDED: small `e_i` shocks may not stress the OBC region; D20 can nominate a D21 larger ladder without claiming failure of EQ8 relevance. |
| stale context risk | LOW: D17-D19 controlling artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: direct `e_i` shocks answer the D19 EQ8-silence gap better than another `e_r` reread. |

Execution may proceed after this audit, beginning with isolated-copy generation
and parser preflight.

## Forbidden Actions

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
