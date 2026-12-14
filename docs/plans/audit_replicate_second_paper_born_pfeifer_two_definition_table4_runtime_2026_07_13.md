# Born-Pfeifer Two-Definition Table 4 Runtime Plan

Date: 2026-07-13

Status: `RUNTIME_COMPLETE_REPORT_AND_MATERIAL_REVIEW_PENDING`

Lane: `audit_replicate_controller`

Milestone: `arc_milestone_07_second_paper_generalization_pilot`

## Objective

Run a bounded, CPU-only Dynare 5 diagnostic on isolated generated copies of
the Born-Pfeifer welfare model to answer two separate questions:

1. Does the corrigendum/current same-slope definition reproduce every
   corrected Table 4 composite welfare cell at the table's printed
   three-decimal precision?
2. How do those same cases change under the Gali cross-weight definition that
   cancels the real-wage-gap term in Gali (2015), equation (36)?

The run is a source/result alignment and scientific-comparator experiment. It
is not a contest in which whichever definition lies closer to corrected Table
4 is declared mathematically correct.

## Entry Conditions

- The independent Table 2 result has 28/28 printed-cell matches and maximum
  slope-identity residual `1.734723475976807e-18`.
- The static derivation establishes that Gali cross-weights cancel the
  real-wage gap and corrigendum/current same-slope weights leave coefficient
  `lambda_p-lambda_w` under unequal slopes.
- Current and historical source objects are pinned and remain immutable.
- Octave `6.4.0` and Debian Dynare `5.0` are installed at
  `/usr/lib/dynare/matlab`; no package installation is needed.
- The bounded design and implementation reviews are complete. All material
  findings were repaired and the final local independent verdict is `AGREE`.
- Explicit Tier C authority for the generated-copy Octave/Dynare execution is
  required before any model is preprocessed or solved. The user supplied that
  bounded authority on 2026-07-13 for exactly 12 preflight processes and a
  conditional 14-case expansion if every preflight veto clears.

## Skeptical Plan Audit

The initial proposal to run 16 cases had four material ambiguity risks:

- `16 cases` could be misread as the complete run, although it denotes only
  the two definitions across four model blocks and two policy regimes;
- corrected Table 4 has price, wage, and composite columns, but only the 32
  composite welfare cells are affected by the definition change;
- a current-code match could be promoted from source/result alignment to
  mathematical validation; and
- finite welfare roots could be accepted even when Dynare solution or root
  diagnostics fail.

The repaired design freezes 16 composite invocations, adds a paired price/wage
preflight for attribution, and treats all solver/root checks as vetoes. The
same-slope branch alone is compared to corrected Table 4 because that table is
reported by the corrigendum for that definition. The cross-weight branch is a
scientific comparator with no corrected-table promotion criterion.

The installed runtime differs from the runner comment's Dynare 4.5 target and
from current Dynare releases. This is a compatibility hypothesis, not a
reviewed default. The plan therefore passes skeptical audit for a one-case
preflight followed by a bounded expansion only; it does not pass for a blind
execution of the retrieved full runner.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Scientific question | Does the current same-slope branch reproduce corrected Table 4's composite welfare values, and what paired numerical delta follows when only the composite definition is replaced by Gali cross-weights? |
| Exact baseline | Corrigendum/current same-slope generated copy of pinned current model SHA-256 `be99a5d117a63b359aef241f6aa375e4460c3e0a42eb6f1308c3e42ebe94c297`. |
| Comparator | Gali cross-weight generated copy differing only at the strict and flexible composite target expressions; historical code is a static witness, not the execution base. |
| Primary promotion criterion | All 32 corrected Table 4 composite welfare cells from the same-slope branch match at printed three-decimal precision, with a complete case-to-cell map and all vetoes clear. |
| Veto diagnostics | nonzero process exit; preprocessing/model error; non-finite moments or welfare roots; Dynare solution failure; failed root residual; wrong case/cell mapping; generated-copy diff outside the two composite expressions plus explicit harness instrumentation; price/wage invariant mismatch across definition copies; or source hash drift. |
| Explanatory only | raw unrounded differences below printed precision, moment changes, runtime, warnings that do not invalidate solution, and Gali-branch distance from corrected Table 4. |
| Not concluded | that either definition is unqualifiedly correct or erroneous; that the corrigendum is wrong; article-equation identity beyond the corrigendum report; welfare validity outside this implementation; global Calvo/Rotemberg equivalence; exact author-runtime replication; final scientific truth; or product capability. |
| Preserved artifact | `08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/` with generated-copy manifest, per-case logs, machine-readable results, comparison CSV, checks, and consolidated result note. |

### Printed-Precision Rule

The model stores each welfare root as a raw consumption-equivalent fraction
`raw_lambda` and Table 4 displays `display_value = 100 * raw_lambda` (model
lines 619-621 and 654-656). For each corrected cell with displayed value `d`
at three decimals, the computed result passes only when decimal half-up
rounding of `display_value` to three decimals equals the displayed decimal
string. Binary `round()` behavior is not the oracle. The machine-readable
result must store `raw_lambda`, `display_value`, `d`, the formatted rounded
string, raw and display-scale absolute residuals, and pass/fail state.

Table 4 contains four composite cases per model block:

- technology shock, unconditional welfare;
- technology shock, conditional welfare;
- demand shock, unconditional welfare; and
- demand shock, conditional welfare.

Across four model blocks and strict/flexible policies this gives exactly 32
corrected composite target cells.

## Frozen Case Graph

Definitions:

- `same_slope`: price exponent `lambda_p/(lambda_p+lambda_w)`, wage exponent
  `lambda_w/(lambda_p+lambda_w)`;
- `gali_cross_weight`: price exponent
  `lambda_w/(lambda_p+lambda_w)`, wage exponent
  `lambda_p/(lambda_p+lambda_w)`.

Model blocks:

| block_id | `Calvo` | `SGU_framework` |
| --- | ---: | ---: |
| `ehl_calvo` | 1 | 0 |
| `ehl_rotemberg` | 0 | 0 |
| `sgu_calvo` | 1 | 1 |
| `sgu_rotemberg` | 0 | 1 |

For each block, run `strict_targeting` in `{1, 0}` under both definitions,
with fixed flags:

```text
price_targeting=0
wage_targeting=0
composite_targeting=1
Ramsey_policy=0
fixed_WPC_slope=1
```

This is `4 blocks x 2 policies x 2 definitions = 16` composite invocations.
Each invocation yields five technology-shock and five demand-shock outputs;
the four welfare outputs are primary or comparator evidence and the six moment
outputs are diagnostic evidence.

## Corrected Table 4 Composite Targets

The following strings are transcribed from the corrigendum and are the frozen
same-slope comparator. Each cell order is `tech_unc`, `tech_cond`,
`demand_unc`, `demand_cond`.

| block_id | strict | flexible |
| --- | --- | --- |
| `ehl_calvo` | `0.372, 0.357, 0.000, 0.000` | `0.442, 0.408, 0.063, 0.062` |
| `ehl_rotemberg` | `0.367, 0.357, 0.000, 0.000` | `0.436, 0.408, 0.062, 0.062` |
| `sgu_calvo` | `0.397, 0.357, 0.000, 0.000` | `0.475, 0.408, 0.065, 0.062` |
| `sgu_rotemberg` | `0.367, 0.357, 0.000, 0.000` | `0.436, 0.408, 0.062, 0.062` |

Before execution, the harness test must independently parse or compare these
32 strings against corrigendum extract lines 63-93. A transcription mismatch
is a pre-run veto.

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| current code as execution base | current author repository plus corrigendum | contains current Dynare compatibility edits and same-slope definition | unrelated post-2018 edits drive the match | exact source hash and generated diff | source/result baseline, not author-2018 runtime |
| Gali cross-weight branch | Gali Ch. 6 derivation and pre-fix code | preserves equation (36) cancellation comparator | nonlinear target justification differs from linear argument | static coefficient test and paired runtime | scientific comparator |
| fixed WPC slope | retrieved Table 4 runner | isolates Calvo/Rotemberg at common slope | inherited hard-coded slope masks calibration sensitivity | independent `lambda_w` derivation already passed | reviewed Table 4 baseline |
| `Ramsey_policy=0` | retrieved runner line 24 | Table 4 runner disables unimplemented order-2 planner objective | table actually used another reference | source runner and table layout check | reviewed runner default |
| order 2 | welfare model lines 596 and 631 | required by source welfare calculation | pruning/version semantics alter values | one-case finite-solution preflight | source default, compatibility hypothesis |
| Dynare 5.0 / Octave 6.4.0 | installed environment | smallest available no-install runtime | differs from required Dynare 4.5 semantics or current author runtime | generated-copy preflight with logs | convenience runtime, not promoted |
| two shocks run separately | source model | reproduces Table 4 row construction | state leaks between shock blocks | per-invocation fresh process and output checks | source default |
| `csolve` tolerance `1e-8`, max `1000` | source model | preserves source computation | penalty return or false convergence treated as root | recompute objective residual at returned root | inherited baseline with veto |
| single deterministic run | model contains theoretical moments, no Monte Carlo draws | no seed uncertainty in the declared calculation | hidden nondeterminism or stale generated files | repeat paired preflight in fresh directories | sufficient for deterministic diagnostic only |

No target-specific tuning is permitted after seeing Table 4 residuals. A
runtime compatibility repair may change the harness or generated-copy syntax
only if it preserves the model equations, flags, evidence contract, and both
definitions, and is recorded visibly before rerun.

## Generated-Copy Contract

Retrieved originals are immutable. The harness may copy required `.mod` and
helper `.m` files into a new per-run directory and generate exactly two model
variants from the pinned current `.mod` file.

Allowed semantic model changes:

1. `same_slope`: no target-expression change relative to current code;
2. `gali_cross_weight`: swap only the price/wage exponents at the strict
   composite equation and flexible composite policy-rule expression; and
3. bounded instrumentation that serializes inputs, Dynare `info`, moments,
   welfare roots, and recomputed root objectives without changing equations,
   parameters, shocks, solver tolerances, or policy flags.

The manifest must include source and generated hashes, a unified diff, exact
replacement counts, runtime versions, git commit, dirty-worktree status,
command, environment, CPU/GPU status, elapsed time, and artifact paths. It must
fail closed if either source expression is absent, duplicated unexpectedly, or
if any non-whitelisted semantic diff occurs.

## Execution Ladder

### Stage 0: Static Harness Checks

Without invoking Octave or Dynare:

- validate all pinned source hashes;
- create and hash isolated generated copies;
- assert exactly two source-expression locations per definition;
- assert the variants differ only at those two expressions and instrumentation;
- validate the 16-case graph has no duplicate or missing keys;
- validate all 32 corrected target strings and case-to-cell keys;
- test the exact `display_value = 100 * raw_lambda` scaling, printed-decimal
  comparison, finite checks, root-residual checks, output parsing, and negative
  controls for both welfare helpers;
- confirm no generated output path resolves inside the retrieved source tree.

Stage 0 is Tier A/B implementation and test work. It does not authorize model
preprocessing or execution.

Stage 0 completed on 2026-07-13 without invoking Octave or Dynare. The final
`static_v4` artifact validates the pinned source hashes, exact two-expression
definition diff, 16-case composite graph, six-case preflight graph, 14-case
conditional expansion, and 32 corrected targets. The focused suite reports
`33 passed`. A material implementation review found that the first comparator
version did not require root residuals and status fields to remain invariant;
the repaired comparator now covers both result vectors, all four root
residuals, root and solver codes, flags, return status, and case identity where
required. The reviewer returned `VERDICT: AGREE`.

### Stopped Stage 1 Attempt And Repair Branch

The authorized Stage 1 attempt stopped after 3 of 12 planned processes. Both
price-control cases passed every runtime veto and matched exactly across the
two definition copies. The first wage-control process failed after Dynare
preprocessing but before model-driver execution with the exact error:

```text
error: 'Born_Pfeifer_2018_welfare' undefined near line 1, column 1
error: called from dynare at line 289 column 5
```

This is classified as an Octave/Dynare generated-package dispatch
compatibility failure, not a model, numerical, root, welfare, or scientific
rejection. The harness correctly stopped; no preflight certificate exists and
no expansion case ran. The partial manifest and result note preserve the
three attempts under executed harness SHA-256 `ef375a8e42ddd814aa94b4806d377c696f90a4009a19b86d5e3f1c390456af10`.

The original authorization is consumed and stopped. It cannot be resumed
after changing the harness because combining old- and new-hash processes would
not constitute the planned two fresh repetitions. The conditional expansion
authority did not activate because the preflight veto did not clear.

The smallest repair is an exact-error, same-process fallback. It activates
only for identifier `Octave:undefined-function`, the exact observed message,
and an existing generated package driver; all other errors rethrow. It calls
the generated driver in the same Octave process and cannot bypass process,
solution, root, finiteness, flag, invariant, mapping, or scaling vetoes. A
fixed `dispatch-probe` mode exposes only
`same_slope/ehl_calvo/strict/wage`, attempts exactly one model process, cannot
accept a preflight certificate, and cannot unlock expansion.

The repaired candidate is static-only and unexecuted. `static_v6` binds
implementation SHA-256 `6120beeb93100d78a2f52e4fe0bb1c09dad03dec73a70d42deeec233f9d0aa81`,
focused-test SHA-256 `165fe726ad51a259d346cca32ffb2f4d5a8432fa53927cb83a1cd61f2e4d49ca`,
and `38 passed`. It does not inherit the runtime acceptance of either price
case.

#### Dispatch-Probe Evidence Contract

| Field | Contract |
| --- | --- |
| Engineering question | Does the exact-error fallback permit the previously failing same-slope wage case to reach the generated driver and produce a payload that passes every existing runtime veto? |
| Exact case | `same_slope__ehl_calvo__strict__wage` only. |
| Primary pass criterion | One fresh CPU-only process exits zero, records fallback use if the exact dispatch failure recurs, produces the expected payload, and passes all existing per-case runtime validation. |
| Veto diagnostics | Any other exception; absent driver; nonzero exit; missing payload; wrong case/flags; solution/root/finiteness/mapping failure; or any source hash drift. |
| Explanatory only | Whether fallback use is observed, stdout/stderr details, and wall time. |
| Not concluded | Paired-preflight acceptance, repeat determinism, Table 4 reproduction, welfare validity, either definition's correctness, or expansion authority. |
| Artifact | New `dispatch_probe_v1/` directory with static substrate, per-process logs/payload/validation, and `dispatch_probe_result.json`. |

On 2026-07-14 the user authorized exactly one CPU-only model process for this
fixed probe under `static_v6`. The pre-execution skeptical audit passes because
the command answers only the dispatch-compatibility question, retains every
runtime veto, has a one-process stop, and cannot issue a preflight certificate
or unlock expansion. If it passes, retain it as diagnostic-only evidence and seek a
fresh complete 12-process preflight budget in a new directory. If it fails,
preserve the artifact and reclassify before any further runtime request.

The probe passed without invoking the fallback. A later user instruction to
create the remaining-program runbook and continue the immediately identified
next execution phase authorized exactly one fresh complete 12-process CPU-only
preflight under `static_v6`. That `preflight_v2` run accepted all 12 processes,
all numerical and attribution vetoes, and exact deterministic replay. The
authority is consumed. The accepted certificate does not authorize expansion.

### Stage 1: Paired Runtime Preflight

After explicit Tier C authorization, use fresh CPU-only processes for one
selected case: `ehl_calvo`, strict targeting. Run six invocations:

- price-only under both generated copies;
- wage-only under both generated copies; and
- composite under both definitions.

The price and wage pairs must match on all serialized scientific outputs to a
declared absolute tolerance of `1e-12` and on rounded Table 4 values exactly.
This is the attribution control. Each composite run must satisfy every solver,
finite, mapping, and root-residual veto. Repeat this paired preflight once in a
second fresh directory; all scientific payloads must match to `1e-12`.

Stop before expansion if a control changes, a run fails, results are
nondeterministic, or compatibility repair would alter model semantics.

### Stage 2: Composite Expansion

Run the remaining 14 composite invocations, one fresh process and directory
per case. Do not invoke the retrieved aggregate runner. Stop on the first veto
failure, preserve the partial manifest, classify the failure, and repair only
if the evidence contract remains unchanged.

### Stage 3: Evaluation And Result

- evaluate all 32 same-slope cells against corrected Table 4;
- report all paired same-slope versus cross-weight deltas, without ranking the
  cross-weight branch against the same-slope table as a correctness test;
- separate engineering correctness, numerical validity, and scientific
  interpretation ledgers;
- classify failures as implementation, runtime compatibility, numerical/root,
  target-definition, or evidence against a scientific proposition;
- write the run manifest, decision table, post-run red team, exact nonclaims,
  and next justified action into one consolidated result note; and
- obtain one result review only if a material scientific conclusion will be
  promoted.

## Runtime Veto Details

Every invocation must record and pass:

- process exit status zero;
- exact compile-time flags and case ID;
- no Dynare/Octave error or unhandled warning indicating failed solution;
- finite `oo_.var`, `values_technology`, and `values_demand` entries;
- real, finite raw welfare roots with `lambda <= 1` and exact display scaling
  `display_value = 100 * raw_lambda`;
- no `1e5 + lambda^2` penalty value interpreted as a root;
- absolute unconditional and conditional welfare objective residual at each
  returned root `<= 1e-7`, evaluated afresh;
- successful decision-rule/solution info for both shock blocks and root
  evaluations;
- exact output length and case-to-cell mapping; and
- source/generated hashes and fresh output directory.

Both source helpers lack an explicit `return` after their `lambda > 1` penalty
assignment. The harness must include negative tests for both helpers and must
record each final objective value and decision-rule `info` rather than trusting
the bound guard alone. This is a helper robustness diagnostic, not permission
to edit either retrieved helper in place.

## Pre-Mortem

- The same-slope branch could match because the target table was produced by
  essentially the same current code. That supports source/result alignment,
  not independent welfare validation.
- Both variants could differ outside the target expressions due to careless
  generation. The exact diff allowlist and price/wage controls veto this.
- Dynare could exit zero while a root solve used penalty values or an invalid
  decision rule. Fresh root-objective and `info` checks veto this.
- Three-decimal zeros could conceal economically nonzero values. They count as
  printed-table matches only; raw values and residuals remain visible.
- Dynare 5 compatibility could fail for implementation reasons unrelated to
  the economic definition. That is a runtime-compatibility result, not evidence
  against either target.
- The Gali branch could look farther from corrected Table 4 and be mislabeled
  inferior. Corrected Table 4 is not its promotion target; report deltas and
  mechanism implications without normative ranking.

## Planned Commands And Environment

Static harness command, to be finalized after implementation:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/test_born_pfeifer_table4_runtime.py
```

Runtime commands, forbidden until Tier C authorization:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/born_pfeifer_table4_runtime.py \
  --mode dispatch-probe \
  --execute-models \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/dispatch_probe_v1

CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/born_pfeifer_table4_runtime.py \
  --mode preflight \
  --execute-models \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight

CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/born_pfeifer_table4_runtime.py \
  --mode full \
  --execute-models \
  --preflight-certificate docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight/preflight_certificate.json \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full
```

Environment contract:

- `CUDA_VISIBLE_DEVICES=-1` set before Python/Octave startup;
- Octave `6.4.0`, Dynare `5.0`, `/usr/lib/dynare/matlab`;
- one process per invocation;
- no network, installs, GPU, MCMC, estimation, or broad sweep; and
- expected preflight under 15 minutes. Stop rather than expand if measured
  preflight time implies the full graph could exceed the authorized bounded
  runtime or 15 minutes per command.

## Required Artifacts

- generated-copy builder/runtime harness and focused tests;
- frozen 32-cell corrected Table 4 comparator;
- generated-copy provenance/diff manifest;
- per-invocation stdout, stderr, flags, timings, and machine-readable payload;
- paired preflight invariant certificate;
- full comparison CSV/JSON and run manifest;
- consolidated result note with decision table and post-run red team; and
- bounded material review record.

## Forbidden Claims And Actions

- Do not edit or execute retrieved originals in place.
- Do not invoke any `.m` or `.mod` model before explicit Tier C authority.
- Do not install packages, use GPU, start a broad sweep, estimation, MCMC, or
  a command expected to exceed 15 minutes.
- Do not tune model parameters or tolerances to the printed table after seeing
  residuals.
- Do not call either definition unqualifiedly correct or erroneous.
- Do not infer mathematical validity from a corrected-table match or infer
  invalidity from the cross-weight branch's distance from that table.
- Do not claim exact replication, author-runtime identity, publication
  readiness, final scientific truth, universal controller capability, or
  product readiness.
- Do not edit the concurrent AI Junior PI lane, publish, commit/push, or take a
  destructive action.

## Handoff And Stop Conditions

Stage 0, the dispatch probe, and the fresh paired preflight are complete with
limits. The accepted `preflight_v2` certificate binds 12/12 accepted processes,
zero maximum repeat and price/wage invariant deltas, and a maximum absolute
root residual of `2.767867268715918e-09` against the `1e-7` veto. Do not run
`dispatch-probe`, restart either preflight, or run expansion under consumed
authority.

On 2026-07-14 the user separately authorized exactly 14 remaining CPU-only
composite invocations using the accepted `preflight_v2` certificate and a fresh
`full_v1` directory. All 14 completed without a veto. The merged inventory is
16/16, every solver/root code is zero, the maximum expansion root residual is
`7.0516105177276245e-09 <= 1e-7`, and all 32 corrected same-slope printed
cells match. The one-shot expansion authority is consumed and disabled.

The next phase is the reader-facing Born-Pfeifer report and code package under
the live runbook. It must preserve the source/result alignment boundary,
numerical validity, both definition branches, and the unresolved normative
question, and it requires independent material review before milestone close.
No further model execution or claim/default/product promotion is authorized.
