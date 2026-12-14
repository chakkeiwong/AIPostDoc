# BGS D21 Targeted Lambda-K QE CBL Mechanism Diagnostic Plan

Date: 2026-06-18

Master-program row: `0.859DI`

## Objective

Continue from D17-D20 branch-observability diagnostics into the BGS-specific
mechanism shocks. D21 runs a bounded isolated OccBin ladder for shocks that
directly touch the remaining financial/QE/CBL channels:

```text
e_lk
e_qe_b
e_qe_k
e_cbl
```

The goal is to classify which live branch ambiguities matter for these
mechanism channels. It is not a policy IRF, QE transmission validation, or final
BGS model test.

## Scientific / Engineering Question

Across the eight finite executable candidates, which branch dimensions
(`L64`, `L68`, `EQ8`) materially affect lambda-k, QE bond, QE capital, and CBL
shock signatures under the same bounded OccBin adapter?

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

## Shock Ladder

| shock label | variable | value | reason |
| --- | --- | ---: | --- |
| `lk_p005` | `e_lk` | 0.05 | small lambda-k shock; model row uses `lamb_k = rho_lk*lamb_k(-1) + 10*e_lk` |
| `lk_m005` | `e_lk` | -0.05 | sign-symmetry check |
| `qeb_p025` | `e_qe_b` | 0.25 | small QE-bond observable/mechanism shock |
| `qeb_m025` | `e_qe_b` | -0.25 | sign-symmetry check |
| `qek_p025` | `e_qe_k` | 0.25 | small QE-capital observable/mechanism shock |
| `qek_m025` | `e_qe_k` | -0.25 | sign-symmetry check |
| `cbl_p025` | `e_cbl` | 0.25 | small CBL/liquidity shock under visible convention flags |
| `cbl_m025` | `e_cbl` | -0.25 | sign-symmetry check |

## Baseline And Comparator

| role | artifact |
| --- | --- |
| isolated candidate source | D20/D19 isolated `run/*_base.mod` files, copied into D21 |
| guard contract | `bgs_planning_leading_candidate_debug_contract_2026_06_17/guard_and_convention_checklist.md` |
| runtime evidence ladder | `bgs_planning_leading_candidate_debug_contract_2026_06_17/runtime_evidence_ladder_contract.md` |
| D17-D20 result spine | D17 L64 one-branch comparator, D19 all-eight L64 hotspot, D20 EQ8 investment discriminator |

## Output Package

```text
docs/AIpostdoc/literature/bgs_foundation_corpus_2026_05_28/08_foundation_model/bgs_d21_targeted_lambdak_qe_cbl_mechanism_diagnostic_2026_06_18/
```

Required artifacts:

```text
input_manifest.md
candidate_hash_manifest.tsv
adapter_transfer_contract.md
shock_manifest.tsv
run/command_results.tsv
run/path_signature_summary.tsv
run/branch_delta_summary.tsv
run/mechanism_group_summary.tsv
d21_result.md
d21_local_check_record.md
d21_close_record.md
d21_next_boundary.md
senior_pi_readout.md
```

## Evidence Contract

| field | contract |
| --- | --- |
| question | Which branch dimensions materially affect BGS-specific lambda-k, QE, and CBL shock signatures? |
| exact baseline/comparator | L64-B minus L64-A, L68-B minus L68-A, and EQ8-B minus EQ8-A at fixed other branch corners and shock labels. |
| primary criterion | All isolated candidate-shock files pass parser/runtime or produce classified blockers; branch-delta tables identify mechanism-specific sensitivities without pruning. |
| veto diagnostics | source/YAML edit, unplanned candidate equation edit, candidate pruning, branch-truth wording, policy/QE validation wording, or CBL/QE measurement convention overclaim. |
| explanatory diagnostics | parser exit, Dynare exit, binding count, clamp error, maxima for financial, macro, QE/CBL, capital/investment, and branch deltas by mechanism. |
| not concluded | no branch truth, no final BGS model, no policy IRF validation, no QE transmission validation, no pydsge validation, no empirical/measurement validation, no BGS correctness. |
| preserving artifact | this plan plus D21 package files above. |

## Default And Assumption Audit

| choice | provenance | justification | failure mode | early diagnostic | status |
| --- | --- | --- | --- | --- | --- |
| all eight finite candidates | D19/D20 retained all eight | mechanism shocks may interact with L64/L68/EQ8 differently | 64 runs rather than a tiny lead-only probe | bounded timeout and command table | reviewed default |
| `e_lk = +/-0.05` | model row multiplies `e_lk` by 10 | keeps impact `lamb_k` movement moderate | too small to stress financial constraint | report raw lambda-k and financial maxima; D21 may nominate larger follow-up | diagnostic choice |
| QE/CBL shocks `+/-0.25` | D20 small shock scale | comparable small-shock mechanism probe | measurement units not validated | preserve QE/CBL convention flags and non-claims | diagnostic choice |
| horizon/check-ahead 32 | D17-D20 | comparable path window and adapter semantics | slower than needed | timeout and command table | baseline adapter |
| D20/D19 isolated base files | D19/D20 all parser/runtime pass | avoids source/D6 edits and keeps adapter lineage intact | adapter artifact propagates | parser preflight before every runtime | reviewed default |

## Skeptical Plan Audit

| audit item | verdict |
| --- | --- |
| wrong baseline risk | CONTROLLED: D21 compares branch deltas at fixed other branches using the same isolated base family. |
| proxy metric risk | CONTROLLED: path signatures classify mechanism sensitivity only; no branch pruning or correctness promotion. |
| missing stop condition | CONTROLLED: stop on source/YAML edit need, unclassified parser/runtime failure, or overclaiming CBL/QE semantics. |
| unfair comparison risk | CONTROLLED: identical shock values, horizon, adapter, and extraction fields for all candidates. |
| hidden assumption risk | RECORDED: small shocks may be nonbinding and may not reveal ZLB/QE policy interactions; that limits interpretation rather than failing the run. |
| stale context risk | LOW: D17-D20 controlling artifacts are dated 2026-06-18. |
| artifact-answer mismatch | PASS: lambda-k/QE/CBL shocks directly answer the next mechanism-coverage gap after monetary and investment diagnostics. |

Execution may proceed after this audit, beginning with isolated-copy generation
and parser preflight.

## Runtime Failure Classification Amendment

If exactly one isolated run fails after parser success, D21 may continue only
after a same-file retry/classification pass. The retry must:

```text
use the same isolated `.mod` file;
use the same Dynare/Octave adapter and output package;
record original and retry exits separately;
classify the failure as transient wrapper/workspace artifact only if retry
runtime succeeds and a results `.mat` is produced;
otherwise write a D21 blocker result before any mechanism conclusion.
```

This amendment does not authorize source `.mod` edits, YAML edits, branch
pruning, shock resizing, or branch-truth claims.

## Forbidden Actions

```text
NO_SOURCE_MOD_EDIT
NO_YAML_EDIT
NO_CANDIDATE_FAMILY_PRUNING
NO_POLICY_IRF_VALIDATION
NO_QE_TRANSMISSION_VALIDATION
NO_CBL_POLICY_VALIDATION
NO_ESTIMATION
NO_LIKELIHOOD_OR_POSTERIOR
NO_MCMC_OR_HMC
NO_PYDSGE_VALIDATION
NO_BRANCH_TRUTH
NO_FINAL_BGS_MODEL
NO_BGS_CORRECTNESS_CLAIM
```
