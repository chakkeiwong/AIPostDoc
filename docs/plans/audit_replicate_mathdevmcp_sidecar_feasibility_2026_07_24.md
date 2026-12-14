# Audit-Replicate MathDevMCP Sidecar Feasibility Plan

Date: 2026-07-24
Lane: `audit_replicate_controller` only
Milestone: `arc_milestone_20_generic_scientific_audit_engine`
Status: `complete_with_limits`
Result record: `docs/plans/audit_replicate_mathdevmcp_sidecar_feasibility_2026_07_24_result.md`

## Objective

Test whether a small, paper-neutral MathDevMCP sidecar can improve the generic
engine's candidate-discovery surface without becoming a parallel audit
authority or importing Corenflos-specific answers.

The intended bridge is:

```text
clean paper/code corpus
-> DynareMCP source identity and selection
-> version-bound MathDevMCP deterministic diagnostics
-> source-anchored unadjudicated questions
-> existing DynareMCP specialist review and adjudication
-> unchanged scientific scorer
```

This feasibility slice ends before specialist review. Its scientific output is
a nomination surface, not an accepted finding ledger.

## Research Intent Ledger

| Field | Contract |
| --- | --- |
| Main question | Can version-bound MathDevMCP AST, shape, and equation/code diagnostics nominate useful paper-neutral scientific questions that the v3 lexical graph missed? |
| Mechanism under test | Deterministic Python AST operation extraction, shape-policy diagnostics, and explicit equation-to-code structural matching. |
| Expected failure mode | The sidecar emits many generic operations without scientific relations, silently invents paper/code bindings, depends on a local path without identity evidence, or merely reproduces the existing fixed checklist. |
| Engineering pass criterion | Deterministic typed output, exact source hashes and line anchors, validated MathDevMCP contracts, graceful unavailable/incompatible behavior, no source mutation or code execution, and focused positive/negative tests. |
| Feasibility signal | At least one source-anchored candidate exposes a scientifically material mechanism that the prior v3 candidate set missed, with a clear route to existing specialist adjudication. |
| Promotion criterion | None in this slice. Corenflos is exposed development evidence only. |
| Promotion veto | Paper-specific production strings/rules; reference access during candidate generation; a MathDevMCP diagnostic described as a finding; invented temporal/equation binding; or author-code execution. |
| Continuation veto | Source corpus is contaminated by answer-key artifacts; MathDevMCP contracts cannot be validated; output is nondeterministic; source anchors cannot be reconstructed; or integration would require changing the frozen reference/scorer. |
| Repair trigger | Import/path mismatch, unsupported source syntax, unstable ordering, over-broad nomination, missing anchor, or schema drift that can be repaired without changing the question. |
| Explanatory diagnostics | Candidate counts, operation counts, file counts, scorer mappings, unmatched candidates, and per-family coverage. |
| Forbidden conclusion | Improved scientific recall, generic capability, semantic equivalence, mathematical correctness, runtime correctness, validation performance, held-out generalization, or product readiness. |

## Evidence Contract

| Field | Predeclared evidence |
| --- | --- |
| Engineering question | Can DynareMCP consume a narrow set of MathDevMCP diagnostics reproducibly and safely? |
| Exact baseline | Generic engine v3: 0/17 exact, 1/17 partial, 16/17 missed; 1/8 projected candidates mapped; 7/8 unmatched. |
| Comparator | Sidecar nominations generated from a fresh clean copy of the same development paper text and author-code package. |
| Primary pass/fail criterion | Sidecar schema and source identity validate; repeated output bytes match; focused tests pass; no leakage or source execution occurs. |
| Veto diagnostics | Any production occurrence of Corenflos/FilterFlow/Table-4 identifiers; any input from BayesFilter inventory, gap ledgers, prior reports, scores, reference files, or diagnostics; unsupported MathDevMCP contract accepted; missing source digest/line; or severity/verdict promotion. |
| Explanatory-only diagnostics | Frozen-reference score of raw sidecar questions. This is a nomination mapping ceiling, not scientific recall, because questions have not passed specialist adjudication. |
| Result artifact | This plan's result record plus the final disposable detailed run under `/tmp/audit_replicate_mathdevmcp_sidecar_corenflos_v3`. |
| Not concluded on pass | That any nominated issue is correct, important, exhaustive, or transferable to another paper. |

## Default And Assumption Audit

| Choice | Provenance | Status | Failure mode | Earliest diagnostic |
| --- | --- | --- | --- | --- |
| MathDevMCP checkout | `/home/chakwong/python/MathDevMCP` supplied by the user | explicit local dependency hypothesis | untracked API/schema drift | record Git commit and hashes of imported modules; validate every returned contract |
| AST operation graph | MathDevMCP public deterministic primitive | feasibility baseline | lexical operation tags lack semantic context | retain exact call/expression/line and phrase outputs as questions only |
| Shape analysis | MathDevMCP `analyze_shape_semantics` | feasibility baseline | generic missing-policy warnings overfire | require an observed relevant operation and preserve diagnostic status |
| Equation/code matcher | MathDevMCP `code_implements_equation` | conditional hypothesis | arbitrary pairing creates meaningless mismatch | retain bounded diagnostics, but withhold them from candidate projection until a specialist authenticates the equation/function binding |
| Equation/code pair budget | deterministic top two code files per explicit equation, at most 64 pairs | convenience choice for feasibility | a material lower-ranked pair is deferred | record eligible, selected, and deferred pair counts; deferred means unreviewed, not cleared |
| Temporal contract | MathDevMCP `audit_temporal_contract` | deferred | requires a human/specialist supplied binding and would otherwise invent aliases | do not call it in automatic feasibility generation |
| Python files only for AST | MathDevMCP primitive contract | reviewed scope | misses Julia/Matlab/TensorFlow graph semantics beyond Python AST | record unsupported files; do not call coverage complete |
| Corenflos reference | tracked frozen 17-family development reference | scoring comparator only | answer-key leakage or paper overfit | candidate artifact must exist and hash before the scorer reads the reference |
| No author runtime | current source-only development boundary | reviewed default | static candidate does not establish behavior | mark every candidate `runtime_status=not_executed` |

## Skeptical Plan Audit

The initial idea was rejected and revised in three places:

1. Running MathDevMCP's broad `audit-applied-math-document` would reintroduce
   fixed obligation families and keyword nomination. The plan now consumes
   only narrow deterministic primitives.
2. Calling `audit-temporal-contract` automatically would require inventing a
   paper-to-code symbol binding. The automatic path now emits only a temporal
   question from observed AST evidence; the stronger checker is deferred until
   a specialist supplies the binding.
3. Scoring raw sidecar questions as scientific findings would confuse a proxy
   with promotion evidence. The frozen scorer is retained only as an
   explanatory nomination-mapping ceiling after the candidate is frozen.

Additional checks found no wrong baseline: v3 is the current exposed
development candidate and its frozen failure is recorded in mission control.
The clean input excludes all local answer-key and post-audit artifacts. Stop
conditions distinguish adapter invalidity from a candidate that simply adds
no useful nominations. Commands are static CPU-only diagnostics and directly
answer feasibility; no long run, network, install, GPU, or author-code runtime
is planned.

Audit verdict: `PASS_AFTER_REVISION`.

## Implementation Contract

Create one module, one CLI pair, and focused tests:

- `src/dynaremcp/audit/mathdev_sidecar.py`;
- `dynaremcp audit-replicate mathdev-sidecar-build`;
- `dynaremcp audit-replicate mathdev-sidecar-validate`;
- `tests/test_audit_mathdev_sidecar.py`.

The sidecar must:

- accept a corpus root, output path, and explicit MathDevMCP checkout;
- reject symlinked or out-of-root sources;
- inspect source files without importing or executing them;
- bind the MathDevMCP Git commit and imported module hashes;
- call only `build_ast_operation_graph`, `analyze_shape_semantics`, and
  `code_implements_equation`;
- validate exact returned contract names and minimum fields;
- preserve MathDevMCP diagnostics separately from normalized nominations;
- emit only `unadjudicated_question` authority with no severity or verdict;
- preserve source path, SHA-256, line, expression, diagnostic role, smallest
  discriminating check, repair trigger, and nonclaim boundary;
- sort and hash output deterministically;
- fail closed on dependency or contract mismatch;
- contain no paper, author, package, table, or expected-answer identifier.

Equation/code pairing must rank only by normalized lexical overlap, select no
more than two code files per explicit equation and no more than 64 pairs in
total, and record every resulting coverage count. The cap is not evidence of
completeness. Deferred pairs remain unreviewed and uncleared. A lexical pair is
not an authenticated paper/code binding and cannot enter candidate projection
without separate binding evidence.

Generic AST nominations may cover only observed operation relations such as:

- batch reductions near termination/continuation logic;
- clipping inside a custom-gradient source surface;
- output writes without an observed directory-creation operation;
- explicit state/index/subscript/update surfaces;
- objective/epsilon/ELBO operation surfaces;
- vectorized code without an observed batch-shape policy.

These are questions, not defects. No absence check may claim that behavior is
wrong; it can only ask for the smallest discriminating source or runtime check.

## Execution Phases

### Phase 1: Contract Tests

Implement fixtures that establish:

- deterministic output and validation;
- line/hash/source reconstruction;
- custom-gradient clipping nomination;
- batch-reduction termination nomination;
- output-write/directory question nomination;
- conditional equation/code matching;
- no temporal binding invention;
- syntax-error abstention;
- tamper rejection;
- unavailable/incompatible MathDevMCP rejection;
- CLI build/validate behavior;
- absence of premature severity/verdict fields.

Stop if the adapter cannot satisfy these without paper-specific logic.

### Phase 2: Clean Development Run

Build a fresh absent corpus at `/tmp/audit_replicate_mathdevmcp_corenflos_corpus_v1`
from only:

- `04_text_extracts/corenflos21a_layout.txt`;
- `04_text_extracts/corenflos21a_supplement_layout.txt`;
- the archived author package
  `03_code_and_replication_sources/filterflow_author_v0.9.0_beta_5d8300ba`.

Exclude notebooks, images, caches, Git metadata, existing audit notes,
BayesFilter material, gap/alignment ledgers, diagnostics, prior controller
drafts, reports, plans, scores, and the frozen reference. Record every copied
file and hash in the run result. Candidate generation must finish before the
reference path is supplied to any scorer command.

Run the sidecar twice into distinct paths and require byte identity. Validate
both artifacts. No imported author Python module or author script may execute.

### Phase 3: Diagnostic Mapping

After freezing the candidate artifact, project only its authenticated AST and
shape questions into the existing
scientific candidate schema with `severity=not_adjudicated`,
`evidence_class=mathdevmcp_static_diagnostic`, and
`verdict=unadjudicated_question`. This projection exists only for scorer
compatibility and does not change authority.

Score it against
`docs/plans/audit_replicate_corenflos_scientific_reference_v1.json`. Report:

- exact, partial, and missed families;
- mapped and unmatched nominations;
- whether a previously v3-missed material family has a mapped nomination;
- false-positive and ambiguity risks from manual inspection;
- which nominations are plausible inputs to specialist adjudication.

Do not combine raw sidecar questions with the old v3 adjudicated candidate and
do not describe the result as incremental recall.

### Phase 4: Decision And Regression

Run focused Audit-Replicate tests, affected CLI tests, compileall, mission
control validation, and `git diff --check`. Update the existing Milestone 20
result ledger and create the consolidated result record.

Decision classes:

- `sidecar_feasible_for_optional_candidate_generation`: engineering passes and
  at least one material source-anchored nomination is suitable for specialist
  review;
- `sidecar_engineering_valid_but_scientifically_unhelpful`: contracts pass but
  nominations add no material discovery value;
- `sidecar_invalid`: a continuation veto fires.

Only the first class justifies a later plan to insert the sidecar as an
optional engine stage. It does not authorize that integration, validation, or
held-out execution in this slice.

## Exact Checks

```bash
pytest -q tests/test_audit_mathdev_sidecar.py
pytest -q tests/test_audit_scientific_engine.py tests/test_audit_evidence_obligations.py tests/test_audit_scientific_scoring.py tests/test_audit_core_architecture.py
python3 -m compileall -q src/dynaremcp/audit
python3 docs/AIpostdoc/audit_replicate_controller/validate_audit_replicate_mission_control.py
git diff --check
```

The validator CLI used during execution requires the stricter complete form:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONPATH=src python3 -m dynaremcp.cli \
  audit-replicate mathdev-sidecar-validate \
  --artifact <sidecar.json> --corpus <corpus_dir> \
  --mathdev-root /home/chakwong/python/MathDevMCP
```

The broad repository `pytest -q` command is not used because it collects
archived third-party and repeated pilot tests outside the project test surface.

## Boundaries And Stop Conditions

No network, install, GPU, author-code execution, runtime model execution,
source mutation, BGS/readability-lane edit, publication, commit/push,
destructive action, default promotion, or product/scientific claim promotion
is authorized or required.

Stop only for a continuation veto, an unsafe overlapping edit in this lane, or
a decision requiring those authorities. A candidate that maps poorly is a
valid negative feasibility result, not an implementation blocker and not a
reason to change the reference, aliases, or scorer.
