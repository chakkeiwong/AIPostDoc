# P5 Result: HP Unseen-Paper Vertical Slice

Date: 2026-07-16  
Status: `PASS_CONTROLLER_GAPS_01_TO_06_AND_09_CLOSED`

## Decision

The reusable controller mission is behaviorally proved on the previously
unsupported Hodrick-Prescott 1981 paper. The generic paper/corpus/output
command traversed all nine stages, ran one locally authored CPU process,
applied 17 frozen checks, ranked two source-grounded candidates, survived a
real post-runtime pause/resume without duplicate execution, and generated a
readable Markdown/PDF report plus code-package manifest. The scientific
outcome is correctly bounded as `partial_replication`.

## Repair Loop

Three focused defects were found and repaired without changing the recipe,
target, comparator, veto thresholds, or claim boundary:

1. An output path nested under the corpus recursively copied its own bootstrap
   staging directory. The service now fails fast with
   `manifest_output_must_be_outside_corpus`, and the durable run lives in a
   sibling root.
2. The aggregate close report retained the transient
   `candidate_ranking_not_yet_evaluated` uncertainty after ranking. Final
   uncertainty is now stage-aware.
3. Byte-valid PDF output truncated long lines and printed raw Markdown syntax.
   The dependency-free renderer now normalizes, wraps, and paginates text, and
   its validator identity is `wrapped_text_pdf_v1`.

Historical v1/v2 runs remain visible repair evidence. The accepted run is v3.

## Accepted Run

Run root:
`docs/AIpostdoc/audit_replicate_controller/unseen_paper_pilot_runs/hodrick_prescott_1981/hp_vertical_slice_v3`

- run id: `hp81-unseen-v3`;
- recipe canonical SHA-256:
  `3971d56b6b2a06de36cb0815527934fbd8a7da618f2c18fec7f12d025f642c89`;
- stages: 9 of 9 accepted;
- artifacts: 22;
- runtime processes: exactly 1 before and after resume;
- numerical vetoes: 0 failed across 17 recipe checks;
- scientific outcome: `partial_replication`;
- selected candidate: `source-hp`;
- source objective: `0.14027133963728605`;
- linear-trend objective: `0.14226340272437132`;
- reader Markdown SHA-256:
  `3b4cf94837972cb31b087cd00785ea19666592f0d6abf575a3c246748df0ced5`;
- reader PDF SHA-256:
  `6a8bc505f925c05ef5b1e8dd2fd5a9852323edd31db6eb87b93246f52a03a201`;
- code-package manifest SHA-256:
  `114716f23208d530523ed3be96ea86459f01eb1b24a477175ba7ac35a307a70b`;
- run-report SHA-256:
  `4752cdff536bf28dff5b49e09c9c22e409322ad075fc47ec650d3027f0339cdb`.

Rendered-PDF and extracted-text inspection confirmed that the full question,
outcome, ranking, limitations, and seven nonclaims are visible and untruncated.

## Package Surface

The local no-network wheel build succeeded:

- wheel: `dynaremcp-0.2.0-py3-none-any.whl`;
- SHA-256:
  `c1b6b5260194be413a8fe33dc874c6251ba0d69696264c1f4ca8845439128d76`;
- 112 archive entries;
- all manifest recipe, service, adapter, case, and reporting modules present;
- extracted-wheel CLI exposed the paper/corpus/output command;
- extracted-wheel execution completed the HP run through all nine stages.

The wheel was inspected and extracted, not installed.

## Controller Gap Decisions

| Gap | Decision | Direct evidence |
| --- | --- | --- |
| `arc_gap_01` | closed | public paper/corpus/output command created and closed v3 |
| `arc_gap_02` | closed | substantive source, foundation, candidates, runtime, validation, ranking, report, and close artifacts |
| `arc_gap_03` | closed | HP used manifest adapters with no HP/BGS branch or case registration |
| `arc_gap_04` | closed | controller event/state/artifact transitions owned runtime through package; no manual state authoring |
| `arc_gap_05` | closed | production typed adapters, provenance, veto, ranking, report, and focused tests |
| `arc_gap_06` | closed | paused after non-idempotent runtime commit; resume retained one invocation and closed remaining stages |
| `arc_gap_09` | closed | new paper added by data recipe and bounded modules, not central case/writer/validator expansion |

## Decision Table

| Field | Result |
| --- | --- |
| Decision | controller vertical slice accepted; HP scientific result is `partial_replication` |
| Primary criterion | passed |
| Veto diagnostics | passed |
| Main uncertainty | ranking is conditional on declared candidates and metric |
| Next justified action | investigate six Aguiar source-contingent gaps |
| Not concluded | historical empirical HP replication, universal paper replication, product readiness, publication readiness |

## Run Manifest

| Field | Value |
| --- | --- |
| Git commit | `9e26921acb621f5edda190412b7b90fb360a8169` plus dirty program changes |
| Command | `dynaremcp audit-replicate run --paper ... --corpus ... --out ... --stop-after execution_ready`, then `resume` |
| Environment | Python 3.11.15; source tree and extracted wheel |
| CPU/GPU | CPU-only; `CUDA_VISIBLE_DEVICES=-1` |
| Data version | deterministic analytical fixture v1 |
| Seeds | N/A; no stochastic draws |
| Wall time | recorded in v3 run report |
| Plan | `subplans/P5_hp_vertical_slice_execution.md` |
| Result | this file |

## Post-Run Red Team

The strongest alternative explanation is that HP is a small deterministic
operator and therefore does not demonstrate automatic invention of a complex
paper's scientific recipe. That limitation is real and deliberate: the product
claim is reusable execution of a source-grounded typed recipe, not autonomous
invention of paper mathematics. A new paper that requires unsupported runtime,
data, or transformation semantics would falsify broader coverage and require a
new adapter or honest no-run route.

## Review Status

Bounded external Codex review was denied because it would disclose workspace
content to an external service without exact user authorization. No verdict was
inferred. Local skeptical audit, focused tests, direct scientific checks,
rendered-artifact inspection, and extracted-wheel execution passed; independent
review remains `review_pending_nonblocking`.

## Handoff

P6 may begin. All nine reusable-controller rows are now closed, while the six
Aguiar scientific rows remain open until individually investigated.
