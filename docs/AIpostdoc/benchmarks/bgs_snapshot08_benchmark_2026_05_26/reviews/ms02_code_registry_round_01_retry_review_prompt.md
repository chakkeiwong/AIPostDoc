Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS02 code registry/certificate retry after inspection-failure rejection.

This review can certify only the MS02 code-registry micro-step. It does not certify later BGS
micro-steps, foundation prose, local executable baseline, pydsge/Dynare execution, BGS benchmark
success, Snapshot 08 authorization, AI-PostDoc product capability, or unseen-paper benchmark
execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms02_code_registry_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry_review.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/no_mod_foundation_certificate.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms02_code_registry_round_01_claude_review.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms02_code_registry_round_01_close.md`

Reject if:
- the MS02 contract is missing or does not define output and non-claims;
- code rows lack stable benchmark code IDs, inherited code IDs, or linked benchmark source IDs;
- inspected code blocks lack stable benchmark block IDs;
- executable status is missing, ambiguous, or overclaimed;
- `cited_not_run` is promoted to local executable evidence;
- external raw URL code is treated as cloned, installed, or run;
- BGS YAML or diagnostic `.mod` is treated as canonical baseline, corrected model, or
  implementation-ready model;
- pydsge/Dynare/MCMC/HMC/posterior/likelihood execution is claimed;
- the next safe frontier is Snapshot 08 rather than MS03 primary foundation choice;
- product capability or BGS benchmark success is claimed.

If direct file reads fail, use the embedded live inspection transcript below. The transcript
includes the complete code source and code block rows from `bgs_code_registry.md`. Do not reject
solely for read failure if the transcript supports every required check; state that the verdict is
based on the embedded transcript plus any direct inspection that succeeded.

## Embedded Live Inspection Transcript

### MS02 contract

```text
Micro-step ID: MS02
Product-level objective served: preserve inspectable code/model witnesses for the BGS benchmark
path without running pydsge, Dynare, MCMC/HMC, posterior, or likelihood jobs and without treating
BGS code as the canonical foundation.
Artifact under construction: `bgs_code_registry.md`
Layer classification: audit_substrate
Inputs:
- `bgs_source_registry.md` | MS01 accepted
- inherited `executable_code_registry.md`
- inherited `executable_code_registry_review.md` | ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT
- inherited `no_mod_foundation_certificate.md`
- local BGS YAML witness
- local diagnostic `.mod` witness
What this step does not certify:
- local executable baseline exists;
- OccBin/Dynare code was cloned, installed, or run;
- pydsge was run;
- BGS diagnostic `.mod` is corrected or implementation-ready;
- Snapshot 08 authorization;
- AI-PostDoc product capability.
Pass criteria:
- code rows have stable `benchmark_code_source_id`, inherited `code_source_id`, and linked
  `benchmark_source_id`;
- inspected code blocks have stable `benchmark_code_block_id`;
- executable status is explicit and honest;
- no pydsge/Dynare/MCMC/HMC/posterior/likelihood run is claimed;
- BGS YAML and diagnostic `.mod` are project variation/local diagnostic witness only;
- output points to MS03 primary foundation choice, not Snapshot 08.
```

### Full benchmark code source rows

```text
| benchmark_code_source_id | inherited_code_source_id | benchmark_source_id | code_path_or_url | code_type | exact_files_or_blocks_inspected | executable_status | benchmark role | caveats/non-claims |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| BGS-CODE-001 | CODE-001 | BGS-SRC-002 | https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk.mod | Dynare `.mod` | model equations 1-19; rate equation `r = rnot`; parameters in `paramfile_dnk.m`; steady state in `dnk_steadystate.m` | cited_not_run | primary external code substrate | Inspected by raw URL in inherited substrate; not cloned, copied wholesale, installed, or run. |
| BGS-CODE-002 | CODE-002 | BGS-SRC-002 | https://raw.githubusercontent.com/lucaguerrieri/occbin/master/occbin_20130531/model_dnk/dnk_zlb.mod; `runsim_dnk.m` | Dynare `.mod` plus OccBin driver | constrained model line `r = 0`; driver constraints `r<-(1/BETA-1)` and `rnot>-(1/BETA-1)` | cited_not_run | primary external constrained-code substrate | Inspected by raw URL in inherited substrate; no Dynare/OccBin run claim. |
| BGS-CODE-003 | CODE-003 | BGS-SRC-005 | docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml | pydsge YAML model specification | declarations with `constrained: [r]`; model equations for consumption Euler, investment Euler, Phillips curves, banking block, market clearing, policy rule `rn`, QE rules, constraint `r = rn`, observables | cited_not_run | BGS project-variation witness | Local BGS YAML is not canonical baseline and was not executed. |
| BGS-CODE-004 | CODE-004 | BGS-SRC-005 | docs/FullRealLifeCaseStudy/05_candidate_mods/branches/bgs-branch-iter07-b/diagnostic_candidate_mod.mod and nearby branch reports | local diagnostic Dynare `.mod` reconstruction | diagnostic branch file and named model-equation slice presence inspected | blocked | local diagnostic witness | Not a corrected BGS model, not implementation-ready, not canonical baseline, and not run here. |
```

### Full benchmark code block rows

```text
| benchmark_code_block_id | inherited_code_block_id | benchmark_code_source_id | exact_location | block_purpose | linked_source_equation_ids | benchmark notes |
| --- | --- | --- | --- | --- | --- | --- |
| BGS-CB-001 | CB-001 | BGS-CODE-001 | `dnk.mod`, model equation 2: `exp(uc) = BETA*exp(r-dp(+1)+uc(+1))` | household Euler / intertemporal demand | SEQ-002 | primary code correspondence, cited not run |
| BGS-CB-002 | CB-002 | BGS-CODE-001 | `dnk.mod`, model equation 8 | price Phillips curve | SEQ-003 | primary code correspondence, cited not run |
| BGS-CB-003 | CB-003 | BGS-CODE-001 | `dnk.mod`, model equation 10: `rnot = ...` | notional Taylor rule | SEQ-004 | primary code correspondence, cited not run |
| BGS-CB-004 | CB-004 | BGS-CODE-001 | `dnk.mod`, line `r = rnot` | slack regime actual/notional rate equality | SEQ-005 | primary slack-regime witness |
| BGS-CB-005 | CB-005 | BGS-CODE-002 | `dnk_zlb.mod`, line `r = 0` | binding ZLB regime | SEQ-006 | primary binding-regime witness |
| BGS-CB-006 | CB-006 | BGS-CODE-002 | `runsim_dnk.m`, `constraint = 'r<-(1/BETA-1)'`; `constraint_relax ='rnot>-(1/BETA-1)'` | OccBin regime switching constraints | SEQ-007 | driver-level OBC witness |
| BGS-CB-007 | CB-007 | BGS-CODE-001 | `dnk.mod`, model equation 1 | resource / budget-style equilibrium condition | SEQ-008 | primary resource-row witness |
| BGS-CB-008 | CB-008 | BGS-CODE-001 | `dnk.mod`, model equations 5-7 | production and factor-price equations | SEQ-009 | primary production/factor witness |
| BGS-CB-009 | CB-009 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, declarations `constrained: [r]` and constraint block `r = rn` | BGS pydsge OBC witness | SEQ-020 | project variation only |
| BGS-CB-010 | CB-010 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `rn = rho*rn(-1)+...` | BGS notional Taylor rule | SEQ-020 | project-specific richer policy rule |
| BGS-CB-011 | CB-011 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `cbl = rho_cbl*cbl(-1)+e_cbl` | BGS central-bank liquidity process | SEQ-021 | project-specific liquidity extension |
| BGS-CB-012 | CB-012 | BGS-CODE-003 | `bgs_rnk_exo.yaml`, `eps_qe_b_GDP = ...` and `eps_qe_k_GDP = ...` | BGS QE rules | SEQ-022, SEQ-023 | project-specific QE witness |
```

### No-run and inherited review status

```text
No pydsge, Dynare, OccBin, MCMC/HMC, posterior, likelihood, or long compute job was run for this
benchmark micro-step.

Permitted statement: baseline code correspondence = cited_not_run external code.
Forbidden statements:
- local executable baseline exists;
- external code was cloned or installed;
- Dynare/OccBin run succeeded;
- pydsge model executed;
- BGS diagnostic `.mod` is corrected or implementation-ready.

Inherited review:
`executable_code_registry_review.md` = ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT.
PASS: at least two code/model sources inspected.
PASS: primary baseline has code pair.
PASS: BGS code not counted as canonical baseline.
PASS: code block IDs assigned.
PASS: execution status honest.
PASS: no forbidden run performed.

`no_mod_foundation_certificate.md` says external baseline code was inspected through raw GitHub URLs,
not cloned, installed, copied wholesale, or run.
```

### Minimum floors and next frontier

```text
Minimum floors:
- code/model sources inspected >= 2 when code is relevant: 4, PASS.
- inspected blocks have stable IDs = 100%: 12/12, PASS.
- primary baseline has external code pair: PASS_WITH_NO_RUN_CAVEAT.
- BGS project code counted as canonical baseline: 0, PASS.
- local run/execution claims: 0, PASS.

Next safe frontier: MS03 primary foundation choice.
Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.

Review budget after first inspection-failure review:
rounds_used = 1
rounds_remaining = 4
```
