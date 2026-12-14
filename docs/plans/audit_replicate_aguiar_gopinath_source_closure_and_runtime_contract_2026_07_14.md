# Aguiar-Gopinath Source Closure And Runtime Contract Plan

Date: 2026-07-14

Status: `SOURCE_CLOSURE_COMPLETE_RUNTIME_CONTRACT_FROZEN_AUTHORITY_REQUIRED`

Proposed milestone: `arc_milestone_10_aguiar_gopinath_source_closure_and_runtime_contract`

## Objective

Close the minimum technical source and code-identity obligations needed to
choose a defensible Aguiar-Gopinath scientific surface, then freeze a
target-specific runtime evidence contract. This plan authorizes bounded public
source capture and local static analysis only. It does not authorize execution
of the retrieved `.mod`, Dynare/Octave model runtime, empirical estimation,
data authoring, or scientific promotion.

## Skeptical Plan Audit

Jumping directly to `Aguiar_Gopinath_2007.mod` would conflate a third-party
100,000-period simulation with the paper's theoretical moments and would hide
that specification-1 fits two target moments by construction. Conversely,
demanding the full empirical GMM/data pipeline before any diagnostic would make
the first rung unnecessarily broad. The smallest defensible next step is to
resolve method and code lineage, classify Table 5 cells by fitted versus
non-fitted status, and decide whether Figure 3 or Table 5 specification 1 is the
first discriminating surface.

The plan passes for source closure and contract design. It does not pass for
runtime until the comparator, seeds, Monte Carlo policy, tolerances, runtime
version, and exact command are frozen and separately authorized.

After the target matrix was built, the source obligation was narrowed. The
selected first diagnostic uses the already reported Table 4 column-1
parameters to compute published Table 5 specification-1 moments. It does not
re-estimate GMM parameters, construct the random-walk share, or run the J-test.
Schmitt-Grohe and Uribe's debt-elastic closure is therefore technically
required and was read from the existing local NBER copy. Hansen (1982),
Cochrane (1988), and Beveridge-Nelson (1981) remain required for later
estimation/decomposition claims but are not prerequisites for this narrower
diagnostic. Their closed public access routes are recorded rather than treated
as technical readings.

## Evidence Contract

| Field | Contract |
| --- | --- |
| Question | Which smallest source-grounded Aguiar-Gopinath surface can distinguish paper equations, a theoretical-moment target, and the third-party simulated comparator without treating fitted moments or public code as truth? |
| Baseline ladder | paper printed Table 5 values and equations; recovered working-paper `agtrend.mod` as an excluded historical comparator; static published-paper Pfeifer implementation; paper-beta and code-beta paired simulated paths only after authority; analytical moments remain the stronger later comparator |
| Primary criterion | one target surface has closed source identities, explicit fitted/non-fitted cells, equation/code mapping, numerical vetoes, uncertainty policy, commands, and nonclaims |
| Vetoes | unresolved target definition; fitted cell promoted as validation; analytical and simulated moments treated as identical; missing seed/Monte Carlo policy; third-party code treated as author code; runtime before explicit authority |
| Explanatory only | source count, search hits, code freshness, importability, speed, and one simulated draw |
| Not concluded | paper correctness, GMM replication, data replication, exact historical-code replication, runtime feasibility, universal capability, or product readiness |
| Artifact | source-closure note, target-surface matrix, frozen runtime contract, and one consolidated phase result |

## Default And Assumption Audit

| Choice | Provenance | Justification | Failure mode | Earliest diagnostic | Status |
| --- | --- | --- | --- | --- | --- |
| Table 5 specification 1 candidate | overlap of paper and pinned code | smallest quantitative paper/code surface | two fitted cells masquerade as validation | classify every row as fitted/non-fitted | hypothesis |
| Figure 3 alternative | both paper and code | no empirical data needed | visual/IRF agreement is weak evidence | define pointwise/timing invariants before selection | alternative hypothesis |
| first-order solution | paper and code | shared method class | implementation conventions differ | recover historical code and derive timing map | source-supported baseline |
| analytical moment comparator | paper method statement | closest paper numerical object | derivation or filter treatment may be wrong | independent formula and limiting checks | proposed strong baseline |
| 100,000 simulated periods | Pfeifer code | existing public comparator | seed and Monte Carlo error unreported | multi-seed uncertainty design | convenience comparator, not default |
| HP lambda 1600 | paper/code quarterly convention | standard quarterly choice and shared value | finite-sample initialization drives differences | filter implementation parity check | source-supported baseline |
| `beta=0.98` versus `1/1.02` | paper Table 3 versus code | real source/code difference | silent value choice changes moments | two-value static/numerical sensitivity | unresolved branch |

## Source-Only Phases

1. Capture and technically inspect the required debt-elastic closure in
   Schmitt-Grohe and Uribe (2003). Record Hansen (1982), Cochrane (1988), and
   Beveridge-Nelson (1981) as deferred access/source obligations for later GMM
   and decomposition claims.
2. Continue a bounded historical Dynare release/tag search for `agmodel.mod`;
   preserve a precise blocker if unresolved.
3. Build a Table 5 target matrix marking fitted inputs, non-fitted outputs,
   transformations, paper values, code values, and missing data/method blocks.
4. Derive or source the normalized resource, debt, and moment equations needed
   for the chosen surface; review the `beta` and mean-growth conventions.
5. Select Figure 3 or Table 5 specification 1 as the first runtime surface and
   freeze a baseline ladder, seeds, Monte Carlo intervals, filter semantics,
   tolerances, environment, exact command, output directory, and stop rules.
6. Write a consolidated source-closure result and request separate Tier C
   authority only if the runtime contract passes.

## Frozen Runtime Contract

The selected target is published-paper Mexico Table 5 panel A,
specification 1. `sigma(y)` and `sigma(c)/sigma(y)` are calibration checks
because column 1 fits output and consumption volatility. The other eight rows
are diagnostic outputs. The older `agtrend.mod` is excluded because it targets
the 2004 working-paper/GHH object, not this published Cobb-Douglas surface.

The future runtime uses ten paired seeds
`2026071401` through `2026071410` under two discount-factor branches:

- paper branch: `beta=0.98`;
- code branch: `beta=1/1.02`.

This is exactly 20 model processes. The first pair is a two-process preflight;
the remaining 18 processes run only if both preflight cases clear every
process and numerical veto. Each process retains the source 100,000-period
simulation, HP lambda 1600, Mexico flag, order 1, and published specification-1
shock standard deviations. Seeds are paired across beta branches.

Dynare 5.0 resets its RNG during global initialization, and its integer
`set_dynare_seed` route fails locally because `isint` is missing. Authorized
generated copies must therefore set Octave-native `rand('state', SEED)` and
`randn('state', SEED)` immediately before the 100,000-period `stoch_simul`.
A no-model probe already confirmed deterministic equality under this route.

The only generated-copy changes permitted are:

1. select one of the two frozen beta values;
2. inject the assigned paired seed immediately before the Table 5 simulation;
3. disable plotting/earlier IRF work that is outside the selected target;
4. emit machine-readable moment values, environment, seed, branch, and veto
   fields; and
5. write only to a fresh generated/run directory.

Retrieved originals remain byte-unchanged. The generated harness and copies
require explicit Tier C authority before creation because they are model/runtime
authoring for a scientific run.

For each moment and beta branch, report all ten seed values, the mean, standard
deviation, standard error, and a two-sided Student-t 95% Monte Carlo interval
for the mean. Treat the paper's two-decimal value as the rounding interval
`[value-0.005, value+0.005)`. Interval overlap is a compatibility diagnostic,
not a veto or proof. Also report paired code-beta minus paper-beta deltas per
seed with a paired 95% interval.

The primary scientific deliverable is a complete, reproducible classification
of all ten rows after numerical vetoes: fitted calibration check or non-fitted
diagnostic; compatible, discrepant, or Monte-Carlo-inconclusive; plus beta
sensitivity. No arbitrary cell-distance threshold determines whether the run
is scientifically valid.

## Prospective Runtime Vetoes

These must be finalized before execution:

- source and implementation hash drift;
- Dynare preprocessing, steady state, residual, or determinacy failure;
- nonfinite IRFs or moments;
- trend reaccumulation or `G_{t-1}` timing mismatch;
- country flag mismatch;
- fitted/non-fitted cell misclassification;
- analytical/simulation transformation mismatch;
- missing or unstable Monte Carlo interval;
- seed or environment omission; and
- result interpreted after a veto fails.

Exact runtime environment: CPU-only with `CUDA_VISIBLE_DEVICES=-1`, Octave
6.4.0, Debian Dynare 5.0 at `/usr/lib/dynare/matlab`, no install, and one
process at a time. Each process has a 180-second timeout. The future output
root must be a fresh absent directory under
`08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/`.

The future harness path is frozen as:

```text
docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/generated_dynare5/aguiar_gopinath_table5_runtime.py
```

After explicit authority, the implementation must first pass static
allowlist/source-hash checks and focused synthetic tests that execute no model.
The single model-runtime invocation is then:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/generated_dynare5/aguiar_gopinath_table5_runtime.py \
  --mode full \
  --execute-models \
  --output-dir docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/08_foundation_model/runs/table5_spec1_mexico_dynare5_2026_07_14/full_v1
```

`--mode full` means exactly the frozen two-process first-seed preflight followed
conditionally by the remaining 18 processes. It is not permission to add
branches, seeds, countries, specifications, periods, or retries. The output
directory must be absent before launch. A failed preflight preserves partial
evidence and creates no expansion certificate or expansion processes.

Scientific stop rules: stop on the first preprocessing, steady-state,
residual, determinacy, nonzero exit, timeout, missing-output, nonfinite-value,
seed-identity, branch-identity, transformation, or source-hash veto. Preserve
the failing process artifacts and do not combine partial seeds across changed
harness hashes.

## Stop Conditions

Stop before private/paywalled access, credentials, unusually large downloads,
broad clones, package installs, execution of retrieved code, Dynare/Octave
model runtime, source/model/data authoring, GPU, long/broad experiments,
publication, claim/default/product promotion, commit/push, or destructive
action. Ask for explicit authority after the frozen runtime contract exists.

## Handoff

If source closure and the target-surface contract pass, hand off one exact
CPU-only runtime authorization request with process count, timeout, environment,
hashes, commands, output location, and first-veto behavior. If they fail,
classify the blocker as source identity, mathematical alignment, target
definition, data availability, or evidence-budget insufficiency and preserve
the best source-only reconstruction.
