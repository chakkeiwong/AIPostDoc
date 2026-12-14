# Born-Pfeifer Two-Definition Table 4 Runtime Result

Date: 2026-07-14

Status: `LOCAL_RESULT_COMPLETE_PENDING_INDEPENDENT_MATERIAL_REVIEW`

Lane: `audit_replicate_controller`

## Scientific Verdict

The corrected same-slope branch reconstructs all 32 corrected Born-Pfeifer
Table 4 cells at the published three-decimal precision under the pinned
generated-copy Dynare 5/Octave 6.4 runtime. All 16 composite cases pass the
declared process, solver, root, finiteness, mapping, and source-binding vetoes.

The strongest defensible label before independent review is:

```text
CORRECTED_TABLE4_PRINTED_PRECISION_RECONSTRUCTION_WITH_SAME_SOURCE_OBJECT_SUPPORT
```

This is stronger than the earlier preflight compatibility result and weaker
than exact author-runtime replication or independent welfare validation. The
same-slope targets and current source code are part of the same correction
object, so agreement establishes source/result alignment rather than an
independent proof that the welfare criterion or corrected definition is
normatively right.

The Gali cross-weight branch is numerically valid and materially different.
Its distance from corrected Table 4 is not a correctness test because the
corrected table was produced for the same-slope definition. The runtime result
therefore preserves the source-definition conflict instead of collapsing it:
Gali's cross-weights cancel the linear real-wage-gap term, while the
corrigendum/current same-slope weights reproduce the corrected table under the
tested nonlinear code object.

## Evidence Contract Disposition

| Field | Result |
| --- | --- |
| Question | pass: the two-definition generated-copy ladder ran to completion and discriminated the source-defined branches |
| Baseline/comparator | pinned corrected same-slope Table 4 targets plus the historical/Gali cross-weight branch |
| Primary criterion | pass: all 32 corrected same-slope printed cells match |
| Veto diagnostics | clear: 16/16 composite cases and all preflight controls pass; maximum absolute root residual `7.0516105177276245e-09 <= 1e-7` |
| Explanatory diagnostics | 80 cross-minus-same rows, runtime speed, and zero fallback uses |
| Not concluded | independent welfare correctness, either definition unqualifiedly correct or erroneous, exact author-runtime replication, global Calvo/Rotemberg equivalence, final scientific truth, or product readiness |

## Commands And Scope

The accepted paired preflight contributed the two `ehl_calvo/strict`
composite payloads and repeated attribution controls. The separately authorized
expansion executed exactly the remaining 14 composite cases:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/born_pfeifer_table4_runtime.py \
  --mode full \
  --execute-models \
  --preflight-certificate docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight_v2/preflight_certificate.json \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full_v1
```

The expansion completed in `56.500827385` seconds. GPU devices were
intentionally hidden before Python and Octave startup. No install, network,
source mutation, publication, commit/push, destructive action, or
claim/default/product promotion occurred.

Run artifacts:

- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full_v1/run_manifest.json`;
- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full_v1/runtime_result.json`;
- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full_v1/same_slope_table4_comparison.csv`; and
- `docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/full_v1/two_definition_deltas.csv`.

## Direct Runtime Results

| Check | Observed | Status |
| --- | ---: | --- |
| fresh expansion processes | 14/14 return code zero | pass |
| merged composite inventory | 16/16 | pass |
| per-case runtime validations | 16/16 accepted | pass |
| solver/root codes | all zero | pass |
| maximum absolute root residual | `7.0516105177276245e-09` | pass against `1e-7` |
| dispatch fallback uses | 0 | explanatory |
| same-slope corrected cells | 32/32 printed matches | primary pass |
| largest same-slope display residual before rounding | `0.00049947155257595` | within three-decimal match |
| corrected zero targets | 8/8 have raw value exactly zero | pass |
| paired definition-delta rows | 80 | explanatory |

The largest pre-rounding same-slope discrepancy is the EHL Rotemberg flexible
technology-unconditional cell: computed `0.43550052844742404`, printed
`0.436`. This is a printed-precision match, not an exact unrounded-value claim.

## Definition-Branch Findings

The largest absolute cross-minus-same difference over all reported outputs is
`-2.1872703040973973` display units for the SGU Calvo strict technology-shock
output-gap statistic. The largest absolute welfare difference is
`-0.3618878715471877` display units for SGU Calvo strict
technology-unconditional welfare.

Across the 32 welfare-delta rows:

- all 16 technology-shock deltas are negative;
- all 8 strict-targeting demand-shock deltas are zero; and
- all 8 flexible-targeting demand-shock deltas are positive.

These signs describe the outputs of the two source-defined target rules under
the pinned implementation. They do not establish a welfare ranking between
definitions because changing the composite target changes the policy object,
and the corrected table is not an external target for the cross-weight branch.

## Evidence Ledgers

### Engineering Correctness

| Check | Status | Boundary |
| --- | --- | --- |
| accepted `static_v6` implementation/test hashes | unchanged | code custody, not science |
| accepted preflight certificate | revalidated before R3 | only the six-case repeated preflight |
| fresh output directory | `full_v1` absent before launch | no stale-result reuse |
| generated-copy source hash | pinned source unchanged | retrieved original not edited |
| expansion process records | 14 distinct directories | one process per remaining case |
| final inventory | exactly 16 composite cases | no duplicate or missing graph key |

### Numerical Validity

| Check | Status | Boundary |
| --- | --- | --- |
| finite/shape/mapping checks | 16/16 pass | selected serialized outputs only |
| solver/root status | all zero | Dynare 5/Octave 6.4 runtime |
| maximum root residual | `7.0516105177276245e-09` | below predeclared `1e-7` veto |
| repeated preflight delta | `0.0` | deterministic repeat for one block/policy |
| price/wage definition invariants | `0.0` | attribution controls for one block/policy |
| corrected Table 4 | 32/32 at printed precision | not equality of unpublished raw targets |

This calculation is deterministic; Monte Carlo uncertainty does not apply.
Runtime-version and model-specification uncertainty do apply.

### Scientific Interpretation

| Proposition | Status | Boundary |
| --- | --- | --- |
| current same-slope code reproduces corrected Table 4 | supported at printed precision under the pinned generated-copy runtime | same-source-object support, not independent validation |
| cross-weight branch is numerically executable | supported for all eight block/policy cases | not endorsement of its policy criterion |
| the two definition branches are economically immaterial | rejected under this implementation | no universal calibration or welfare claim |
| Gali cross-weights cancel the linear wage-gap term | supported by the prior source-led derivation | linear identity, not full nonlinear optimality proof |
| same-slope definition is normatively correct | not established | corrected source alignment is not a proof |
| corrigendum is wrong | not established | nonlinear rationale and inaccessible final article remain unresolved |

## Decision Table

| Decision | Primary criterion | Veto status | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept corrected Table 4 printed reconstruction | 32/32 same-slope cells match | all runtime vetoes clear | current code and corrected table are the same correction object | preserve as same-source-object support | independent welfare validity or exact replication |
| retain cross-weight branch as a live scientific alternative | all eight cases execute and branch deltas are material | numerical vetoes clear | no external table target or complete nonlinear optimality argument for this branch | explain mechanism and falsifier in reader report | cross-weight superiority or inferiority |
| close runtime ladder | preflight and expansion complete | 26 authorized processes preserved; no fallback used | author runtime and unpublished raw table values unavailable | independent review, then reader-facing package | final scientific truth |

## Negative-Result Classification

There is no implementation, runtime-compatibility, numerical/root, or mapping
failure in R3. The earlier intermittent dispatch failure did not recur in any
of the 26 preflight-plus-expansion processes, so persistent incompatibility is
weakened as an explanation. The exact-error fallback remains runtime-unexercised
because normal dispatch succeeded throughout.

The cross-weight branch's mismatch with corrected Table 4 is a target-definition
mismatch, not evidence that the branch is numerically invalid or scientifically
false. The large branch deltas are evidence that the definition choice matters
under the pinned model.

## Post-Run Red Team

Strongest alternative explanation: 32/32 agreement is expected because the
same-slope generated copy and corrected table come from the same current code
lineage. This explanation is accepted, not dismissed; it is why the result is
classified as same-source-object reconstruction.

What would overturn the printed-reconstruction verdict: a rerun with the same
bound inputs that fails a numerical veto or changes a rounded cell, a source or
harness hash mismatch, or evidence that the captured corrected table cells were
transcribed incorrectly.

What would overturn the current definition-conflict interpretation: a
source-grounded nonlinear derivation showing that one weighting is the unique
relevant welfare target for this implementation, or a valid final-article
source that resolves the published equation and rationale.

Weakest evidence: the final published article PDF remains unavailable as a
durable technical source; the author runtime and unrounded corrected table
values are unavailable; and the generated-copy runtime uses Dynare 5 rather
than the authors' original environment.

## Handoff

R3 and the local R4 evaluation are complete. Before this material scientific
verdict is promoted to the reader-facing package or milestone close, obtain one
independent read-only review of the source/result boundary, numerical summary,
definition-branch interpretation, and nonclaims. Then create the R5 report and
reproduction package if the review finds no material defect.
