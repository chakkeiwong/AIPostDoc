# Source/Guard Disposition Triage

Date: 2026-06-12

## Triage Question

The repaired surface V1 is useful only if it tells a senior PI what remains uncertain and what
should be reduced next. This triage asks which unresolved source or guard issue should be handled
before any candidate model-file entry gate.

## Inputs

| input | role |
| --- | --- |
| `../bgs_comments_only_authoring_surface_v1_branch_guarded_2026_06_12/surface_bgs_comments_only_authoring_v1_branch_guarded.md` | repaired surface under review |
| `../bgs_historical_predecessor_baseline_2026_06_07/bgs_line64_external_source_erratum_retrieval_2026_06_10/close_record.md` | bounded public/source retrieval for L64 C.75 |
| `../bgs_l64a_sdf_dependency_propagation_2026_06_12/branch_promotion_table.md` | L64A first-expansion evidence with retained branches |
| `../bgs_branch_preserving_surface_portfolio_closeout_2026_06_12/guard_elevation_docket.md` | guard elevation source |
| `../bgs_comments_only_authoring_readiness_docket_2026_06_12/guard_vector_contract.md` | required guard vector |
| `../bgs_historical_predecessor_baseline_2026_06_07/liquidity_cbl_scaling_source_static_note.md` | CBL source-static note and executable convention flag |

## Disposition Matrix

| issue | existing evidence | current disposition | next useful action | forbidden claim |
| --- | --- | --- | --- | --- |
| `L64_C75_SOURCE_TRUTH_OR_ERRATUM` | prior external retrieval found official public YAML with negative `-rd(-1)*OM`, byte-identical to local YAML, and no bounded public erratum/source-generation note; dependency propagation supports L64A as planning-leading while retaining L64B/L64C | `UNRESOLVED_SOURCE_TRUTH`; `L64-A_PLANNING_LEADING_NOT_SOURCE_CERTIFIED`; `L64-B` printed stress and `L64-C` fallback remain live | a narrow `SOURCE_TRUTH_OR_ERRATUM_GATE_FOR_L64_C75` only if new source channels, author/source-generation evidence, or a formal erratum route are available; otherwise carry all three branches into any future entry gate | no singleton BGS model, no corrected-model claim, no branch truth |
| `CBL_EXECUTABLE_CONVENTION_FLAG` | CBL source-static note passes sign/role/process/observable mapping but leaves level-versus-GDP-ratio parser scaling as an executable/code convention flag | `SOURCE_STATIC_PLANNING_PASS_WITH_EXECUTABLE_CONVENTION_FLAG` | create a `CBL_EXECUTABLE_CONVENTION_NOTE_OR_ENTRY_PREREQ` before runtime/model-file work; keep CBL row-level guard visible in any surface | no claim that CBL scaling is executable-ready or empirically validated |
| `OBC_ZLB_NO_RUN_GUARD` | guard docket and surface preserve OBC/ZLB as method/runtime dependent | `METHOD_RUNTIME_GUARD_NOT_SOLVED` | write a separate `OBC_ZLB_METHOD_SEMANTICS_ENTRY_CONTRACT` before any runtime or solver semantics claim | no OBC/ZLB runtime validation, no solved model feature |
| `QE_OBSERVABLE_MEASUREMENT_FLAG` | guard docket and surface classify QE/observable rows as measurement-facing; CBL note also treats aggregate QE identity and observable rows as no-empirical-claim items | `MEASUREMENT_ONLY_NO_EMPIRICAL_CLAIM` | prepare a `QE_OBSERVABLE_MEASUREMENT_CONTRACT` only after model-file and data/observable entry conditions exist | no empirical replication, posterior, likelihood, or policy-counterfactual claim |
| `YAML_AS_TARGET_WITNESS_NOT_ORACLE` | surface and guard contract classify BGS YAML as target/code witness, not conceptual baseline; line-64 retrieval strengthens YAML as official-code witness but not as erratum or theory oracle | `WITNESS_NOT_ORACLE` | maintain YAML as evidence in branch tables; require source/derivation or runtime-entry checks before promoting any YAML row | no YAML bug/source-generation intent claim, no conceptual-baseline claim |
| `RUNTIME_NO_RUN_BOUNDARY` | current package is document-mode only; surface and plan forbid pydsge/Dynare/runtime diagnostics | `NO_RUN_BOUNDARY_ACTIVE` | a separate model-file/runtime entry gate is required after source/guard disposition, with branch preservation and explicit veto checks | no parser, solver, executable, or runtime readiness |

## Gate Ranking

| rank | gate | reason | boundary |
| --- | --- | --- | --- |
| 1 | `SOURCE_AND_GUARD_DISPOSITION_CONSOLIDATION_GATE` | combines L64 source-truth status, CBL convention status, OBC method guard, QE measurement guard, YAML witness boundary, and runtime boundary into a single entry-readiness decision without making a model file | no runtime/model file |
| 2 | `SOURCE_TRUTH_OR_ERRATUM_GATE_FOR_L64_C75` | useful only if new source/erratum channels are available; prior bounded retrieval already found no public adjudication | source search only |
| 3 | `CBL_OBC_QE_GUARD_DISPOSITION_PLAN` | useful if the PI wants to reduce guard ambiguity before any source-truth retry | document-mode guard planning only |
| 4 | `MODEL_FILE_RUNTIME_ENTRY_GATE` | not next, because it would be premature while L64 truth and guard semantics remain unresolved | forbidden in current block |

## Recommendation

The next best scientific gate is:

```text
SOURCE_AND_GUARD_DISPOSITION_CONSOLIDATION_GATE
```

This gate should produce one senior-PI decision table answering:

```text
which issues are source-static settled
which issues are planning-leading only
which issues require source/erratum work
which issues require runtime-entry prerequisites
which branch/guard metadata must survive any later model-file plan
```

It should not produce a `.mod`, edit YAML, run pydsge/Dynare, or collapse the branch portfolio.

## Decision Table

| field | verdict |
| --- | --- |
| primary criterion | `PASS`: all required issues triaged with evidence, disposition, next action, and forbidden claim |
| veto diagnostics | `PASS`: no branch deletion, guard hiding, model/runtime action, or forbidden progress claim |
| main uncertainty | L64 C.75 source truth remains unresolved; CBL executable convention and OBC/QE/runtime semantics remain entry-gate blockers |
| next justified action | `SOURCE_AND_GUARD_DISPOSITION_CONSOLIDATION_GATE` |
| what is not concluded | no BGS correctness, branch truth, candidate model file, executable readiness, runtime readiness, thesis progress, product capability, funding readiness, or unsupervised-autonomy certification |

## Triage Verdict

```text
PASS_GUARD_SOURCE_TRIAGE_WITH_NEXT_GATE_RECOMMENDATION
SOURCE_AND_GUARD_DISPOSITION_CONSOLIDATION_GATE_RECOMMENDED
NOT_READY_FOR_CANDIDATE_MODEL_FILE
NOT_READY_FOR_RUNTIME
```
