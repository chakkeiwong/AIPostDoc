# BGS Extension Derivation Closure Plan

Date: 2026-05-25

## Objective-Output Contract

Objective:

```text
targeted_bgs_extension_derivation_closure
```

Concrete output:

Close only those BGS extension derivation obligations that can be resolved from inspected source
and YAML witnesses without running pydsge, Dynare, MCMC/HMC, posterior, or likelihood jobs.

Target rows:

```text
DER-020 BGS policy/OBC mapping
DER-022 BGS exogenous QE AR(2) mapping
DER-023 BGS endogenous QE mapping
```

Rows expected to remain blocked unless new primitive derivation evidence appears:

```text
DER-016/DER-019 habit/growth-normalization
DER-024 banking primitive derivation
```

## Skeptical Plan Audit

| risk | mitigation |
| --- | --- |
| Overclaiming source transcription as primitive derivation | Use `complete_for_source_to_foundation_mapping`, not `complete_model_derivation`, where appropriate. |
| Treating YAML as runtime proof | Record YAML as cited-not-run project witness only. |
| Closing banking/habit because equations are visible | Preserve blocked status unless primitive/growth-normalized derivation is actually shown. |
| Drifting into thesis prose | Produce derivation notes and ledger updates only. |

Audit verdict:

```text
passed_for_targeted_derivation_closure
```

## Source Witnesses Inspected

- BGS PDF pages 52-54 for C.39-C.43 and C.52.
- BGS PDF pages 56-57 for C.69-C.80 banking equations.
- BGS PDF pages 71-72 for Appendix I endogenous QE rules I.1-I.2.
- `docs/FullRealLifeCaseStudy/00_sources/projectlib_yamls/bgs_rnk_exo.yaml` lines 130-144 for
  YAML policy/QE/constraint witnesses.
- `bgs_rnk_exo.yaml` lines 48-66 for banking witness equations.

## Stop Condition

Stop after writing notes, updating the ledger, and obtaining review. Do not rewrite Snapshot 07 v2
again unless a later review explicitly requires it.

