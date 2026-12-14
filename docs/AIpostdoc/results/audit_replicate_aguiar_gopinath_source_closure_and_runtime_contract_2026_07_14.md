# Aguiar-Gopinath Source Closure And Runtime Contract Result

Date: 2026-07-14

Verdict:
`AGUIAR_GOPINATH_SOURCE_CLOSURE_COMPLETE_RUNTIME_CONTRACT_FROZEN_AUTHORITY_REQUIRED`

Milestone: `arc_milestone_10_aguiar_gopinath_source_closure_and_runtime_contract`

## Outcome

The minimum source and code-lineage obligations for the first
Aguiar-Gopinath diagnostic are closed. The selected object is the published
paper's Mexico Table 5 panel A, specification 1, under the paper's
Cobb-Douglas preference surface. `sigma(y)` and `sigma(c)/sigma(y)` are fitted
calibration checks; the remaining eight rows are diagnostic outputs.

Schmitt-Grohe and Uribe (2003) was technically read for the debt-elastic
stationarity closure. Hansen (1982), Cochrane (1988), and Beveridge-Nelson
(1981) remain explicit deferred dependencies because this fixed-parameter
diagnostic does not estimate GMM, run the J-test, construct the random-walk
share, or perform a permanent/transitory decomposition. They were not counted
as technically read.

Dynare 5.3 `agtrend.mod` was recovered and hash-bound. Its own header targets
the 2004 NBER working paper, defaults to GHH utility, and says that it is not a
full replication of the published JPE model. It is therefore excluded from the
selected runtime. The distinct `agmodel.mod` filename in Pfeifer's header
remains unresolved; it may be stale, but neither staleness nor absence is
claimed.

The future runtime contract is frozen to ten paired seeds under paper-beta and
code-beta branches: exactly 20 possible CPU-only model processes, one at a
time, with a two-process first-seed preflight and conditional 18-process
remainder. No model, generated model copy, or generated runtime harness was
created or executed in this milestone.

## Skeptical Preflight Result

The original apparent path of executing the public `.mod` directly would have
answered the wrong question. It would have conflated the paper's theoretical
moments with Pfeifer's finite simulated moments, hidden two fitted target rows,
silently selected a different beta, and treated third-party code as author
code. The repaired design separates these objects and branches before runtime.

The plan passes for source closure and experiment design. Runtime remains
blocked because first execution of the retrieved/generated scientific model
surface is a Tier C boundary.

## Evidence Contract Result

| Contract item | Result |
| --- | --- |
| Question | Frozen: can a controlled multi-seed Dynare 5.0 simulation provide a numerically valid reconstruction of the published Mexico Table 5 specification-1 surface, and how much do Monte Carlo noise and the beta difference explain? |
| Comparator ladder | Paper printed theoretical moments; static paper equations; excluded working-paper `agtrend.mod`; third-party published-paper code under paired paper-beta and code-beta branches; analytical moments remain the stronger later comparator. |
| Primary criterion | PASS for design only: target, row roles, branches, seeds, uncertainty, environment, exact command, and vetoes are frozen. |
| Vetoes | PASS for source-only work: no target conflation, fitted-row promotion, code-oracle claim, model execution, or hidden runtime branch. Runtime vetoes remain prospective. |
| Explanatory only | Source count, repository freshness, one seed, runtime speed, and interval overlap cannot promote the scientific result. |
| Not concluded | Numerical validity, runtime feasibility, GMM/data replication, exact analytical-moment replication, paper error, universal capability, or product readiness. |

## Frozen Scientific Design

- target: Mexico Table 5 panel A, specification 1;
- branches: `beta=0.98` and `beta=1/1.02`;
- paired seeds: `2026071401` through `2026071410`;
- process budget: exactly 20 possible model processes;
- launch graph: two-process preflight, then 18 only if both preflight cases
  clear every veto;
- cadence: one process at a time, 180-second timeout per process;
- simulation: 100,000 periods, order 1, HP lambda 1600, Mexico,
  specification-1 shocks;
- environment: `CUDA_VISIBLE_DEVICES=-1`, Octave 6.4.0, Debian Dynare 5.0;
- uncertainty: all seed values plus branch mean, SD, SE, Student-t 95% interval,
  and paired beta-delta interval;
- interpretation: fitted check or diagnostic, then compatible, discrepant, or
  Monte-Carlo-inconclusive only after all numerical vetoes pass.

The paper and simulation are different numerical objects. Compatibility is a
diagnostic, not proof of exact replication. No arbitrary cell-distance
threshold is a scientific-validity gate.

## Source Bindings

| Object | SHA-256 |
| --- | --- |
| Aguiar-Gopinath paper | `ddd00c11e7ae0ab60d5a9bbee0b6092b2df53d0e76a406343e1816148b33d21d` |
| Pfeifer published-paper `.mod` | `4e16b74227230481b6fe92715d8555c919962cf97bdb9ede4aa55dea4aec7d07` |
| recovered Dynare 5.3 `agtrend.mod` | `e026cc5984188df93ea9e8a112edadab413c142eefbc44954a2408604c5adf3a` |
| SGU NBER working-paper PDF | `ea8f3111a8adb737c74fef508ec0b8a7e5b65a415bb45cc443dae0f153f4c881` |
| corpus manifest | `5b4a4a17da64c27d8f72a24c837d6dba56c90570f7f434ad1d3799d928c36867` |
| source-closure plan | `2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92` |
| frozen runtime contract | `f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf` |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `850ded4d82ebfd95b8a0bf18b184dd88c703f1dc` |
| Commands | bounded static source/code inspection; SHA-256 checks; JSONL parse/unique-ID check; `octave --version`; Dynare package-version query; mission validators |
| Environment | repository shell; Python 3.11.15; GNU Octave 6.4.0; Debian Dynare 5.0-1build1; x86_64 |
| CPU/GPU | metadata and static-analysis work only; no scientific model or numerical framework run; future runtime freezes `CUDA_VISIBLE_DEVICES=-1` |
| Data version | paper/code/method bindings in the source table; no empirical dataset executed |
| Random seeds | N/A for this source-only phase; future paired seeds are frozen above |
| Wall time | N/A, no consequential scientific runtime |
| Output | updated durable corpus, frozen runtime contract, and this result note |
| Plan | `docs/plans/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md` |
| Result | this file |

## Decision Table

| Decision | Primary criterion status | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| close Milestone 10 and hold R10 at human authority | source closure and design pass | all source-only vetoes clear; runtime vetoes untested | whether the third-party simulation is numerically valid and compatible with the paper surface | obtain exact Tier C authority, implement only the frozen harness/copies, run static tests, then launch the two-process preflight and conditional remainder | numerical validity, exact replication, GMM/data replication, paper correctness, product readiness |

## Three Evidence Ledgers

- Engineering correctness: corpus JSONL parses with 16 unique source IDs;
  critical hashes match; target, allowlist, process graph, command, and fresh
  output path are frozen. No harness implementation exists yet.
- Numerical validity: not assessed. No Dynare preprocessing, steady state,
  residual, determinacy, simulated moment, seed, or Monte Carlo result exists.
- Scientific interpretation: the selected target, fitted/diagnostic split,
  debt-closure provenance, beta difference, and theoretical-versus-simulated
  distinction are source-supported. The paper's numerical and causal findings
  remain unreplicated claims.

## Post-Run Red Team

The strongest alternative explanation is that any eventual discrepancy will
come from substituting finite simulated HP-filtered moments for the paper's
theoretical moments, rather than from the paper's economics. The paired-seed
design identifies Monte Carlo and beta sensitivity but cannot by itself
identify all implementation/filter differences. A source-faithful analytical
moment implementation could overturn conclusions drawn from the simulation
while leaving this source-closure result intact.

The weakest current evidence is the unresolved `agmodel.mod` name and the lack
of an analytical-moment comparator. Neither is hidden or treated as a veto for
the narrower diagnostic. A runtime failure must be classified as
implementation, compatibility, numerical, target-definition, or scientific
evidence; it must not be collapsed into a claim that the trend-shock mechanism
is false.

## Exact Authorization Request

To unlock R10 without broadening it, the required human authorization is:

```text
I authorize implementation of the generated Aguiar-Gopinath Table 5 runtime
harness and generated model copies under source-closure plan SHA-256
2c08c41751b0abed8462c588630d7090f021a0c5cc7258d41b5428f97fa7fa92 and
runtime-contract SHA-256
f8c471a8c15ac10e7f3779bb8c3311f054492068bfbd9f48bd32a7c94481b4cf,
followed by the frozen CPU-only graph of exactly 20 possible model processes:
two first-seed preflight processes and the remaining 18 only if both preflight
cases clear every veto. Run one process at a time with a 180-second timeout,
paired seeds 2026071401 through 2026071410, and a fresh full_v1 output
directory. Stop on the first veto. No install, network, GPU, mutation of
retrieved originals, empirical-data authoring, extra branch/seed/retry,
publication, commit/push, destructive action, or claim/default/product
promotion is authorized.
```

Until that authority is received, generated model authoring and model
execution remain locked.
