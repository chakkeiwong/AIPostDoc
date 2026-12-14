# Audit-Replicate MathDevMCP Sidecar Feasibility Result

Date: 2026-07-24
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Plan: `docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24.md`
Decision: `sidecar_feasible_for_optional_candidate_generation`
Status: `complete_with_limits`

## Outcome

A narrow DynareMCP-owned MathDevMCP sidecar now produces deterministic,
source-bound, unadjudicated scientific questions without importing or
executing author code. It exposes three material paper-neutral relation
families that the generic engine v3 did not represent:

- batch-reduction termination semantics;
- loop-selected state versus shared-tensor source identity;
- clipping inside a returned gradient callback.

This passes the feasibility criterion. It does not establish that any question
is a defect, improve scientific recall, pass the Milestone 20 development
threshold, or authorize validation or held-out execution.

## Skeptical Execution Audit

Execution used the unchanged v3 development baseline: `0/17` exact, `1/17`
partial, `16/17` missed, with `1/8` projected candidates mapped. The clean
candidate artifact was generated and hashed before the frozen Corenflos
reference was opened by the scorer. No reference alias, BayesFilter artifact,
prior gap ledger, prior result, or paper-specific production rule entered
candidate generation.

The first implementation pass was repaired rather than accepted:

1. MathDevMCP identity was recorded but not enforced. The sidecar now fails
   closed unless the checkout commit, clean-worktree status, imported module
   origins, and module hashes match the pinned values.
2. Generic `.write()` calls were misclassified as filesystem writes, including
   TensorArray writes. The sidecar now requires a path-bearing filesystem API.
3. `to_latex()` without a destination was treated as a write. It is now
   excluded.
4. Any clipping inside a function named `grad` could be nominated. The sidecar
   now requires a nested gradient callback returned by its enclosing function
   and records whether the clipped value is an upstream adjoint or returned
   gradient.
5. Broad lexical equation/code pairing emitted 56 questions but mapped none.
   Those diagnostics are now preserved as
   `raw_diagnostic_unreviewed_no_authenticated_binding` and withheld from the
   candidate projection.
6. Nomination validation did not bind every material field. The nomination ID
   now hashes the complete question record, and validation rejects identity,
   authority, source, contract, or dependency tampering.

No wrong baseline, proxy promotion, missing stop condition, environment
mismatch, or command/artifact mismatch remains in this feasibility slice.
Audit verdict: `PASS_AFTER_REPAIR`.

## Implementation

The slice added:

- `src/dynaremcp/audit/mathdev_sidecar.py`;
- `dynaremcp audit-replicate mathdev-sidecar-build`;
- `dynaremcp audit-replicate mathdev-sidecar-validate`;
- `tests/test_audit_mathdev_sidecar.py`.

The sidecar calls only the pinned MathDevMCP AST graph, shape-semantic, and
equation/code structural primitives through an isolated subprocess. The worker
reports the actual imported module paths and hashes back to DynareMCP. The
artifact retains source inventories, source hashes, line anchors, raw
diagnostics, abstentions, coverage limits, smallest discriminating checks, and
nonclaim boundaries.

Every projected row remains:

```text
severity: not_adjudicated
evidence_class: mathdevmcp_static_diagnostic
verdict: unadjudicated_question
runtime_status: not_executed
```

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit at execution | `0ac6dc4b718a54aa8c6ba096e02bdbc15d3d006f` with uncommitted lane changes |
| Branch | `main` |
| Command environment | `/home/chakwong/miniconda3/envs/tfgpu/bin/python3`, Python 3.11.15 |
| Platform | Linux 6.6.87.2 WSL2 x86_64 |
| CPU/GPU status | CPU-only; `CUDA_VISIBLE_DEVICES=-1` |
| Random seeds | N/A; deterministic static analysis |
| Network/install | none |
| Author-code execution | none |
| MathDevMCP checkout | `/home/chakwong/python/MathDevMCP` |
| MathDevMCP commit | `655a9efeb338d56c11f287dbd8eb2a4bfe19c470` |
| Source corpus | `/tmp/audit_replicate_mathdevmcp_corenflos_corpus_v1` |
| Final run directory | `/tmp/audit_replicate_mathdevmcp_sidecar_corenflos_v3` |
| Per-build wall time | approximately 5.2 seconds |
| Plan file | `docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24.md` |
| Result file | `docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24_result.md` |

The clean corpus contains 96 files and 407,520 inventoried bytes. Its canonical
inventory digest is
`35126739fac990ceffeb764b4b29b9f5a8f47f4cbb8d99e54b905addf2639dec`.
It contains the retained paper/supplement text and sanitized author package,
but excludes prior audit results, reference/scoring files, BayesFilter
material, notebooks, caches, images, and Git metadata.

## Deterministic Artifacts

Two independent builds were byte-identical.

| Artifact | SHA-256 |
| --- | --- |
| final sidecar A | `225c5136f0fa4639ce9f6fbedd7f7544b0e409501a5a041fece66553dd19d80c` |
| final sidecar B | `225c5136f0fa4639ce9f6fbedd7f7544b0e409501a5a041fece66553dd19d80c` |
| frozen scorer projection | `ed863fecc39a783cdc9b1f6cbe3ddf1e25647f9cccc5ba68cc535f02d85521b8` |
| explanatory score | `17b77ea176b1c8b619f075cc5f833621f3c8b411001798ff2fe5c2d24c1ef9fd` |
| frozen development reference | `e2a8a8419b813baa03490b0d01a342b5f95c181c6921308f5caeb171e04ce0a4` |

The final artifact contains 81 Python AST/shape diagnostics, 27 explicit AST
abstentions, and 24 candidate questions:

| Question family | Count | Interpretation |
| --- | ---: | --- |
| batch-reduction termination | 3 | one high-value Sinkhorn continuation question; two require specialist scope review |
| returned-gradient clipping | 4 | real returned-callback clips; whether each is an error remains unadjudicated |
| loop-variable state source | 1 | high-value source-identity question suitable for state/control-flow review |
| output-directory precondition | 13 | path-bearing writes; caller/path review is required and rows should be grouped before integration |
| shape policy | 3 | generic explanatory warnings; no frozen family mapped |

The artifact also retains 64 bounded equation/code diagnostics from 623
eligible lexical pairs. All 64 are withheld from projection because lexical
overlap does not authenticate an equation-to-function binding. The remaining
559 eligible pairs are deferred and remain unreviewed, not cleared.

## Explanatory Mapping

After the candidate artifact was frozen, the unchanged development scorer
reported:

```text
exact_or_substantively_equivalent: 2 / 17
partial:                           2 / 17
missed:                           13 / 17
critical_not_exact:                8
mapped_questions:                 21 / 24
unmatched_questions:               3 / 24
```

The family mapping was:

| Reference family | Mapping status | Candidate interpretation |
| --- | --- | --- |
| R06 batched termination | partial | useful question; batch consequence remains unmatched |
| R10 additional-state transport | partial | useful question; scorer did not map particle-source wording |
| R11 custom-gradient clipping | exact by alias mapping | useful nomination surface, not an adjudicated defect |
| R12 output-directory creation | exact by alias mapping | repeated path-write questions pool aliases; caller review still required |

The apparent two exact families are an alias-mapping ceiling, not scientific
recall. Repeated unadjudicated questions can jointly cover reference aliases,
and no specialist has yet authenticated their claimed targets or consequences.
The sidecar therefore did not pass the unchanged Milestone 20 promotion rule
of at least 15 exact families with every critical family exact.

## Precision Audit

The strongest useful rows are the Sinkhorn `reduce_all(continue_)` question,
the additional-state operation that consumes `state.particles`, and clipping
of the upstream adjoint in returned gradient callbacks. They provide concrete
inputs to the existing specialist packets without encoding a paper-specific
answer.

The main false-positive and ambiguity risks are:

- a whole-batch reduction can be intentional, so two of three termination rows
  need function-level semantic review;
- clipping can intentionally define a modified backward rule, so static
  detection cannot decide whether the paper claims the unmodified derivative;
- an output directory may be created by a bound caller or deployment wrapper,
  so the 13 rows should become one grouped obligation with caller evidence;
- shape warnings are policy prompts, not evidence of invalid shapes;
- equation/code matches are unusable as automatic questions until a paper
  equation is authenticated to a code function or bounded callable surface.

## Decision Table

| Decision field | Status |
| --- | --- |
| Primary criterion | passed: deterministic validated question surface with material paper-neutral nominations |
| Veto diagnostic status | no leakage, source execution, dependency drift, nondeterminism, authority promotion, or scorer/reference mutation |
| Candidate status | feasible optional diagnostic sidecar; not integrated into the engine |
| Main uncertainty | precision after specialist authentication and whether the same mechanisms transfer beyond the exposed development paper |
| Next justified action | add an optional sidecar-to-obligation adapter with grouping and specialist routing, then build a fresh versioned Corenflos development run |
| What is not concluded | defects, recall improvement, runtime correctness, validation, held-out generalization, default readiness, or product readiness |

## Inference Status

| Class | Status |
| --- | --- |
| Hard veto screen | engineering feasibility screen passed; Milestone 20 development promotion screen not tested by adjudicated sidecar findings and remains uncleared |
| Statistically supported ranking | none; deterministic one-paper development diagnostic |
| Descriptive-only differences | raw mapping ceiling changed from v3 `0 exact/1 partial` to sidecar `2 exact/2 partial`; the objects and authority differ and must not be ranked as recall |
| Default readiness | no; sidecar remains explicit and optional |
| Next evidence needed | specialist-adjudicated grouped obligations in a fresh development version, followed by the unchanged threshold |

## Post-Run Red Team

The strongest alternative explanation is that the sidecar appears useful only
because generic relation phrases happen to align with the exposed Corenflos
reference. A fresh specialist pass could reject most questions as intentional
implementation choices or caller-satisfied preconditions.

The conclusion would be overturned if grouped specialist review finds no
material source-supported question beyond the v3 surface, if a clean replay is
nondeterministic, or if the same generic adapter requires paper-specific rules
to produce useful obligations.

The weakest evidence is equation-to-code alignment: lexical pairing generated
many reproducible diagnostics but no useful mapping and no authenticated
binding. It is retained only as a negative feasibility result.

## Handoff And Stop State

Phase 10c is complete. The next phase may integrate only the useful question
classes into the existing obligation/specialist/adjudication path. It must:

- remain optional when MathDevMCP is unavailable;
- group repeated questions before specialist review;
- preserve raw diagnostic authority and source identities;
- require an authenticated binding before promoting equation/code diagnostics
  to questions;
- create a fresh versioned Corenflos development run;
- keep the reference, scorer, and promotion threshold unchanged.

Validation and held-out papers remain blocked. A weak next development result
is a candidate rejection and repair trigger, not evidence against the research
direction or authority to alter the reference.
