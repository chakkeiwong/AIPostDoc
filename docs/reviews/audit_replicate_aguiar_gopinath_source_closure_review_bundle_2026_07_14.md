# Aguiar-Gopinath Source Closure Material Review Bundle

Date: 2026-07-14

Role: read-only scientific reviewer. Codex is supervisor and executor. You may
not edit files, run a model, authorize runtime/model-file actions, or promote a
scientific/product claim.

## Objective

Assess whether the completed source-closure result and frozen runtime contract
define a scientifically coherent first Aguiar-Gopinath diagnostic before human
runtime authority is requested.

## Exact Artifacts

1. `docs/plans/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md`
2. `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/07_derivation_notes/table5_spec1_runtime_evidence_contract.md`
3. `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/06_equation_inventory/table5_specification1_target_matrix.md`
4. `docs/AIpostdoc/results/audit_replicate_aguiar_gopinath_source_closure_and_runtime_contract_2026_07_14.md`
5. Supporting scope records only if needed:
   `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/02_citation_closure/method_source_access_and_scope_record.md`
   and
   `docs/AIpostdoc/literature/aguiar_gopinath_2007_foundation_corpus_2026_07_14/03_code_and_replication_sources/source_code_identity_audit.md`.

Do not inspect the whole repository.

## Evidence Contract

- Target: published Mexico Table 5 panel A, specification 1.
- Two fitted rows are calibration checks; eight rows are diagnostics.
- Paper theoretical moments and third-party finite simulated moments are
  explicitly different numerical objects.
- Future graph: paper-beta/code-beta branches, ten paired seeds, exactly 20
  possible CPU-only model processes, two-process preflight, conditional
  18-process remainder, one process at a time, 180-second timeout, first-veto
  stop.
- Numerical validity is unassessed and runtime is not authorized.

## Review Questions

1. Is Table 5 specification 1 a defensible smallest diagnostic given the
   explicit fitted-row and theoretical-versus-simulated boundaries?
2. Does the paired beta/seed design adequately expose Monte Carlo and beta
   sensitivity without overclaiming exact replication?
3. Are any material default, veto, target-definition, transformation,
   uncertainty, or nonclaim gaps missing before implementation/runtime?
4. Is any deferred source actually required for this fixed-parameter
   diagnostic, rather than only for later GMM/decomposition claims?
5. Does the exact authorization request materially exceed or underspecify the
   frozen scientific design?

## Verdict Format

Return exactly one of:

```text
VERDICT: AGREE
```

or

```text
VERDICT: REVISE
MATERIAL_FINDINGS:
- <specific defect, artifact, and required repair>
```

Use `REVISE` only for a concrete material scientific or execution-contract
defect. Administrative preferences and optional enhancements are not blockers.

## Forbidden Conclusions

Do not conclude numerical validity, runtime feasibility, exact replication,
paper correctness/error, GMM or data replication, universal capability,
product readiness, or authorization to create/run the generated model.
