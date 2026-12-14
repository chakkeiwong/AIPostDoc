# Born-Pfeifer Table 4 Fresh Paired Preflight Result

Date: 2026-07-14

Status: `ACCEPTED_PAIRED_PREFLIGHT_EXPANSION_NOT_AUTHORIZED`

Lane: `audit_replicate_controller`

## Question And Scope

Question: do two fresh six-case Born-Pfeifer Table 4 repetitions under the
reviewed `static_v6` harness pass process, numerical, attribution-control, and
deterministic-replay vetoes?

This result covers exactly 12 CPU-only Octave/Dynare processes: price, wage,
and composite targeting under both the corrected same-slope and historical
cross-weight definitions, repeated twice for `ehl_calvo/strict`. It does not
cover the remaining 14 composite cases.

## Command And Manifest

The executed command was:

```bash
CUDA_VISIBLE_DEVICES=-1 PYTHONDONTWRITEBYTECODE=1 python3 \
  docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/generated_dynare5/born_pfeifer_table4_runtime.py \
  --mode preflight \
  --execute-models \
  --output-dir docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight_v2
```

CPU use was deliberate: `CUDA_VISIBLE_DEVICES=-1` was set before Python and
Octave startup. No install, network, GPU, source mutation, publication,
commit/push, or destructive action occurred.

Run manifest:

`docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight_v2/run_manifest.json`

Certificate:

`docs/AIpostdoc/literature/born_pfeifer_2018_foundation_corpus_2026_07_13/08_foundation_model/runs/table4_two_definition_dynare5_2026_07_13/preflight_v2/preflight_certificate.json`

## Direct Results

- Process inventory: 12/12 attempted and accepted, six in each repetition.
- Process return codes: all zero.
- Solver and root codes: all zero.
- Runtime validations: 12/12 accepted.
- Dispatch fallback: not triggered in any process.
- Maximum absolute root residual: `2.767867268715918e-09` against the `1e-7`
  veto limit.
- Maximum difference between fresh repetitions: `0.0` across the serialized
  scientific payloads covered by the comparator.
- Maximum price/wage difference between definitions: `0.0`, as required by
  the attribution control.
- Same-slope selected corrected cells: `0.3718829172`, `0.3567354652`, `0.0`,
  and `0.0` in display units, matching printed targets `0.372`, `0.357`,
  `0.000`, and `0.000`.
- Cross-weight selected composite cells in the same case: `0.0346788215`,
  `0.0322784885`, `0.0`, and `0.0` in display units. These deltas are
  explanatory; corrected Table 4 is not the cross-weight branch's promotion
  target.
- Wall time: `42.085065286` seconds.

The certificate was independently rebuilt and revalidated against the current
harness and source hashes. Its SHA-256 is
`d8922bbade0e5937f73acef2835ac320ff2d2891c492a80bb3285523e13779f4`.

## Decision Table

| Decision | Primary criterion | Veto diagnostics | Main uncertainty | Next justified action | Not concluded |
| --- | --- | --- | --- | --- | --- |
| accept the paired preflight | passed: accepted two-repetition, six-case-per-repetition certificate | all process, solver, root, finiteness, mapping, attribution, and repeat vetoes passed | only one block/policy combination has run; Dynare 5 is not the author runtime | request separate authority for the remaining 14 composite cases | full Table 4 reproduction |
| retain `static_v6` for the conditional expansion | passed for this bounded compatibility and determinism question | source and harness bindings unchanged; fallback unused | fallback remains statically reviewed but runtime-unexercised | use the accepted certificate only with a fresh `full_v1` output directory | independent welfare correctness |
| treat definition deltas as scientific evidence to evaluate later | diagnostic difference is directly observed in the selected composite case | price/wage controls are exactly invariant, supporting attribution to the two changed expressions | generality across EHL/SGU, Calvo/Rotemberg, and strict/flexible cases is untested | run R3 only after authorization, then evaluate all paired deltas | either definition is unqualifiedly correct or erroneous |

## Evidence Ledgers

### Engineering Correctness

The generated copies used pinned sources and the reviewed two-expression
allowlist. All 12 processes produced the expected payloads and validations.
The earlier intermittent package-dispatch failure did not recur, and the
exact-error fallback was not used. This supports compatibility for this fresh
bounded run, not proof that the fallback itself works at runtime.

### Numerical Validity

Every solver/root code was zero, all values were finite and correctly shaped,
and the largest fresh objective residual was approximately 36 times below the
veto limit. Both repetitions were identical on all compared serialized fields.
There is no Monte Carlo uncertainty because this is a deterministic
theoretical-moment calculation; environment/version uncertainty remains.

### Scientific Interpretation

The exact price/wage invariants support the planned attribution control: the
two definitions differ only when composite targeting activates the changed
expressions. The selected same-slope case aligns with the corrected printed
cells. This is same-source-object result alignment, not an independent proof
of welfare validity or a normative correctness ranking. The selected
cross-weight composite differs materially, but the remaining case graph has
not run.

## Negative-Result Taxonomy

No R1 implementation, compatibility, numerical, target-definition, or
scientific veto failed. The prior intermittent dispatch failure is weakened
as an explanation of persistent incompatibility, but it is not disproved and
the fallback remains runtime-unexercised.

## Post-Run Red Team

Strongest alternative explanation: the same-slope branch matches because the
corrected table and current code are the same source object. That explanation
is consistent with the evidence and is why this result is labeled
source/result alignment rather than independent validation.

What would overturn the current decision: certificate revalidation failure,
source or harness hash drift, nonzero repeat or attribution differences on a
fresh accepted run, or a remaining composite case that fails a numerical veto.

Weakest evidence: only `ehl_calvo/strict` has runtime coverage. The remaining
EHL/SGU, Calvo/Rotemberg, and strict/flexible combinations are the next
discriminating evidence, not an assumed extrapolation.

## Handoff

R1 and R2 pass. The single-use preflight authority is consumed. The active
frontier is a separate Tier C decision for exactly 14 remaining CPU-only
composite processes using this accepted certificate and a fresh `full_v1`
directory. Expansion remains unauthorized until that decision is explicit.

No full Table 4 reproduction, exact author-runtime replication, final
scientific truth, universal controller capability, publication readiness, or
product readiness is claimed.
