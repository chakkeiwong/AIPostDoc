Target class: bgs_benchmark_micro_step_review

Complete the review in this response. Your first non-whitespace token must be exactly one of:
ACCEPT
REJECT

Review micro-step: MS02 code registry/certificate.

This review can certify only the MS02 code-registry micro-step. It does not certify later BGS
micro-steps, foundation prose, local executable baseline, pydsge/Dynare execution, BGS benchmark
success, Snapshot 08 authorization, AI-PostDoc product capability, or unseen-paper benchmark
execution.

Inspect:
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/automatic_execution_state.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_benchmark_micro_step_status.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms01_source_registry_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_source_registry.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/reviews/ms01_source_registry_round_01_claude_review.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/ms02_code_registry_contract.md`
- `docs/AIpostdoc/benchmarks/bgs_snapshot08_benchmark_2026_05_26/bgs_code_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/executable_code_registry_review.md`
- `docs/AIpostdoc/foundations/bgs_foundation_v2_2026_05_25/no_mod_foundation_certificate.md`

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

If accepting, state what MS02 certifies and what it does not certify, and name the next safe
frontier.

If direct file reads fail, use the embedded live inspection transcript below. Do not accept unless
the direct files or transcript support every required check.

## Embedded Live Inspection Transcript

### MS02 contract

```text
Micro-step ID: MS02
Product-level objective served: preserve inspectable code/model witnesses for the BGS benchmark
path without running pydsge, Dynare, MCMC/HMC, posterior, or likelihood jobs and without treating
BGS code as the canonical foundation.
Artifact under construction: `bgs_code_registry.md`
Layer classification: audit_substrate
Inputs include:
- MS01 accepted `bgs_source_registry.md`;
- inherited `executable_code_registry.md`;
- inherited `executable_code_registry_review.md` = `ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT`;
- inherited `no_mod_foundation_certificate.md`;
- local BGS YAML witness;
- local diagnostic `.mod` witness.
What this step does not certify:
- local executable baseline exists;
- OccBin/Dynare code was cloned, installed, or run;
- pydsge was run;
- BGS diagnostic `.mod` is corrected or implementation-ready;
- Snapshot 08 authorization;
- AI-PostDoc product capability.
Pass criteria:
- code rows have stable benchmark/inherited IDs and linked benchmark source IDs;
- inspected code blocks have stable benchmark code block IDs;
- executable status is explicit and honest;
- no pydsge/Dynare/MCMC/HMC/posterior/likelihood run is claimed;
- BGS YAML and diagnostic `.mod` are project variation/local diagnostic witness only;
- output points to MS03 primary foundation choice, not Snapshot 08.
```

### MS02 code registry

```text
Authority status: audit/code substrate only. This registry does not authorize foundation prose,
Snapshot 08 prose, local executable baseline claims, BGS correctness claims, pydsge/Dynare
execution claims, or AI-PostDoc product-capability acceptance.

Code source rows:
BGS-CODE-001 | CODE-001 | BGS-SRC-002 | raw external `dnk.mod` | Dynare `.mod` | model equations 1-19; `r = rnot`; params/steady state | cited_not_run | primary external code substrate | not cloned/copied/installed/run.
BGS-CODE-002 | CODE-002 | BGS-SRC-002 | raw external `dnk_zlb.mod`; `runsim_dnk.m` | Dynare `.mod` plus OccBin driver | `r = 0`; constraints | cited_not_run | primary external constrained-code substrate | no run claim.
BGS-CODE-003 | CODE-003 | BGS-SRC-005 | local `bgs_rnk_exo.yaml` | pydsge YAML | declarations `constrained: [r]`, model equations, QE rules, constraint `r = rn`, observables | cited_not_run | BGS project-variation witness | not canonical baseline and not executed.
BGS-CODE-004 | CODE-004 | BGS-SRC-005 | local diagnostic `.mod` | diagnostic Dynare `.mod` reconstruction | diagnostic branch file and named model-equation slice | blocked | local diagnostic witness | not corrected model, not implementation-ready, not run.

Benchmark code block rows:
BGS-CB-001 through BGS-CB-012 map inherited CB-001 through CB-012 to benchmark code source IDs and source equation IDs.

No-run certificate:
No pydsge, Dynare, OccBin, MCMC/HMC, posterior, likelihood, or long compute job was run for this
benchmark micro-step.
Permitted statement: baseline code correspondence = cited_not_run external code.
Forbidden statements:
- local executable baseline exists;
- external code was cloned or installed;
- Dynare/OccBin run succeeded;
- pydsge model executed;
- BGS diagnostic `.mod` is corrected or implementation-ready.

Minimum floors:
- code/model sources inspected >= 2: PASS, 4 rows.
- inspected blocks have stable IDs = 100%: PASS, 12/12.
- primary baseline has external code pair: PASS_WITH_NO_RUN_CAVEAT.
- BGS project code counted as canonical baseline: PASS, 0.
- local run/execution claims: PASS, 0.

Next safe frontier: MS03 primary foundation choice.
Do not proceed to Snapshot 08. Do not claim AI-PostDoc product capability.
```

### Inherited review

```text
executable_code_registry_review.md:
Verdict: ACCEPT_AS_SUBSTRATE_WITH_NO_RUN_CAVEAT.
PASS: at least two code/model sources inspected.
PASS: primary baseline has code pair.
PASS: BGS code not counted as canonical baseline.
PASS: code block IDs assigned.
PASS: execution status honest.
PASS: no pydsge, Dynare, MCMC/HMC, posterior, or long likelihood job was run.

no_mod_foundation_certificate.md:
Primary foundation has inspectable external baseline code CODE-001/CODE-002.
Those files were inspected through raw GitHub URLs and recorded.
They were not cloned, installed, copied wholesale into the repo, or run.
The certificate allows: baseline code correspondence = cited_not_run external code.
It does not allow: baseline_model.mod present; local Dynare run succeeded; code installed/cloned;
pydsge model executed; BGS implementation-ready model.
```
